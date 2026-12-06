#!/usr/bin/env python3
"""Cycle 19 strengthened graph geometry — the single metric source.

Implements the strengthened R13 (desktop) and R16 (narrow) checks
as pure functions over (model, positions, edge_pos), used by the
layout searches. test_prototype.py carries the same logic (ported,
not imported — the suite must verify the shipped HTML
independently).

Strengthening vs Cycle 18 (the v17 live test found edge labels
struck through by lines and stacked on node titles that the old
metric called clean):
  * label boxes at glyph extents (baseline -0.8em .. +0.3em)
    instead of the old centred approximations;
  * a 2-unit clearance margin on every overlap/crossing test
    (boxes inflated by MARGIN);
  * NEW: a non-incident edge line crossing a node label/sub box
    is a hard violation (the old R13/R16 never asserted it — the
    metric-vs-render gap behind the live defects). Lines incident
    to the box's own node are excluded (they necessarily pass its
    label zone; the node-text halo masks them by design).
Line-vs-circle crossings stay SOFT (accepted residual class:
lines draw before nodes, circles cover them) but are counted so
the search can minimise them.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARGIN = 2.0

EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses",
              "proves_using": "proved by"}


def load_model():
    return json.loads((ROOT / "model" / "mathnet-model-v1.json")
                      .read_text(encoding="utf-8"))


def short_labels(model):
    out = {}
    for t in model["theorems"]:
        if ", by " in t["title"]:
            out[t["legacy_id"]] = t["title"].split(", by ")[0]
    return out


def emitted_edges(model, narrow=False, narrow_overrides=None):
    """Edges in emitted (renderer) direction: (frm, to, label, dep_id).
    Theorem->concept flips to concept->theorem, as build_prototype."""
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    out = []
    for d in model["dependencies"]:
        frm = legacy.get(d["from_id"], d["from_id"])
        to = legacy.get(d["to_id"], d["to_id"])
        if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
            frm, to = to, frm
        label = EDGE_LABEL.get(d["relationship"], d["relationship"])
        if d["id"] == "MN-DEP-000005":
            label = "modern telling uses"
        if narrow and narrow_overrides and d["id"] in narrow_overrides:
            label = narrow_overrides[d["id"]]
        out.append((frm, to, label, d["id"]))
    return out


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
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


def box_circle(bx0, by0, bx1, by1, cx, cy, r):
    nx = max(bx0, min(cx, bx1))
    ny = max(by0, min(cy, by1))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def inflate(b, m=MARGIN):
    return (b[0] - m, b[1] - m, b[2] + m, b[3] + m)


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


# ------------------------------------------------------------- desktop (R13+)
D_W_LBL, D_W_SUB, D_W_EDGE = 7.0, 6.1, 6.7
D_THM_LABEL = (38, 52)   # baseline y+48, 12.5px: -0.8em..+0.3em
D_THM_SUB = (55, 66)     # baseline y+63, 10px
D_CPT_LABEL = (20, 34)   # baseline y+30, 12.5px
D_CPT_SUB = (36, 47)     # baseline y+44, 10px
D_EDGE_BOX = (-9, 4)     # baseline ly, 10.5px
D_VB_W, D_VB_H = 900, 520


def desktop_boxes(model, pos, short):
    boxes = []  # (kind, id, x0, y0, x1, y1, text)
    circs = []  # (id, x, y, r)
    for t in model["theorems"]:
        p = pos[t["legacy_id"]]
        lab = short.get(t["legacy_id"]) or t["title"].split(" — ")[0]
        lw = len(lab) * D_W_LBL
        boxes.append(("thm-label", t["legacy_id"], p["x"] - lw / 2,
                      p["y"] + D_THM_LABEL[0], p["x"] + lw / 2,
                      p["y"] + D_THM_LABEL[1], lab))
        sw = len(t["field"]) * D_W_SUB
        boxes.append(("thm-sub", t["legacy_id"], p["x"] - sw / 2,
                      p["y"] + D_THM_SUB[0], p["x"] + sw / 2,
                      p["y"] + D_THM_SUB[1], t["field"]))
        circs.append((t["legacy_id"], p["x"], p["y"], 30))
    for c in model["concepts"]:
        lw = len(c["label"]) * D_W_LBL
        boxes.append(("cpt-label", c["id"], c["x"] - lw / 2,
                      c["y"] + D_CPT_LABEL[0], c["x"] + lw / 2,
                      c["y"] + D_CPT_LABEL[1], c["label"]))
        sw = len(c["sub"]) * D_W_SUB
        boxes.append(("cpt-sub", c["id"], c["x"] - sw / 2,
                      c["y"] + D_CPT_SUB[0], c["x"] + sw / 2,
                      c["y"] + D_CPT_SUB[1], c["sub"]))
        circs.append((c["id"], c["x"], c["y"], 11))
    return boxes, circs


def desktop_node_xy(model, pos):
    xy = {t["legacy_id"]: (pos[t["legacy_id"]]["x"],
                           pos[t["legacy_id"]]["y"])
          for t in model["theorems"]}
    xy.update({c["id"]: (c["x"], c["y"]) for c in model["concepts"]})
    return xy


def desktop_violations(model, pos, edge_pos, short=None):
    """Hard violations under strengthened R13. edge_pos maps
    (frm, to) -> (frac, ox, oy). Returns (hard_list, soft_dict)."""
    short = short if short is not None else short_labels(model)
    boxes, circs = desktop_boxes(model, pos, short)
    xy = desktop_node_xy(model, pos)
    edges = emitted_edges(model)
    hard = []
    soft = {"line_circle_crossings": 0}
    for b in boxes:
        if b[2] < 0 or b[4] > D_VB_W or b[3] < 0 or b[5] > D_VB_H:
            hard.append(f"label out of viewBox: {b[0]} {b[1]} {b[6]!r}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[1] == b[1]:
                continue
            if overlap(inflate((a[2], a[3], a[4], a[5])),
                       (b[2], b[3], b[4], b[5])):
                hard.append(f"label overlap: {a[0]} {a[1]} {a[6]!r} vs "
                            f"{b[0]} {b[1]} {b[6]!r}")
    for b in boxes:
        ib = inflate((b[2], b[3], b[4], b[5]))
        for (cid, cx, cy, r) in circs:
            if cid == b[1]:
                continue
            if box_circle(ib[0], ib[1], ib[2], ib[3], cx, cy, r):
                hard.append(f"label on node: {b[0]} {b[1]} {b[6]!r} "
                            f"overlaps node {cid} r={r}")
    # edge labels
    eboxes = []
    for (frm, to, label, dep_id) in edges:
        ax, ay = xy[frm]
        bx, by = xy[to]
        frac, ox, oy = edge_pos.get((frm, to), (0.5, 0, -10))
        lx = ax + (bx - ax) * frac + ox
        ly = ay + (by - ay) * frac + oy
        lw = len(label) * D_W_EDGE
        eb = (lx - lw / 2, ly + D_EDGE_BOX[0], lx + lw / 2,
              ly + D_EDGE_BOX[1])
        eboxes.append(((frm, to, label, dep_id), eb))
        if eb[0] < 0 or eb[2] > D_VB_W or eb[1] < 0 or eb[3] > D_VB_H:
            hard.append(f"edge label out of viewBox: {label!r} "
                        f"({frm}->{to}) at ({lx:.0f},{ly:.0f})")
        ieb = inflate(eb)
        for b in boxes:
            if overlap(ieb, (b[2], b[3], b[4], b[5])):
                hard.append(f"edge label {label!r} ({frm}->{to}) "
                            f"overlaps {b[0]} {b[1]} {b[6]!r}")
        for (cid, cx, cy, r) in circs:
            if cid in (frm, to):
                continue
            if box_circle(ieb[0], ieb[1], ieb[2], ieb[3], cx, cy, r):
                hard.append(f"edge label {label!r} ({frm}->{to}) "
                            f"on node {cid} r={r}")
    for i in range(len(eboxes)):
        for j in range(i + 1, len(eboxes)):
            ei, bi = eboxes[i]
            ej, bj = eboxes[j]
            if overlap(inflate(bi), bj):
                hard.append(f"edge labels overlap: {ei[2]!r} "
                            f"({ei[0]}->{ei[1]}) vs {ej[2]!r} "
                            f"({ej[0]}->{ej[1]})")
    # line crossings
    for (e, eb) in eboxes:
        ieb = inflate(eb)
        for o in edges:
            if o[3] == e[3]:
                continue
            oa, ob = xy[o[0]], xy[o[1]]
            if seg_hits_box(oa[0], oa[1], ob[0], ob[1],
                            ieb[0], ieb[1], ieb[2], ieb[3]):
                hard.append(f"edge label {e[2]!r} ({e[0]}->{e[1]}) "
                            f"crossed by line {o[0]}->{o[1]}")
    # NEW: non-incident line vs node label box
    for b in boxes:
        ib = inflate((b[2], b[3], b[4], b[5]))
        for o in edges:
            if b[1] in (o[0], o[1]):
                continue
            oa, ob = xy[o[0]], xy[o[1]]
            if seg_hits_box(oa[0], oa[1], ob[0], ob[1],
                            ib[0], ib[1], ib[2], ib[3]):
                hard.append(f"line {o[0]}->{o[1]} crosses {b[0]} "
                            f"{b[1]} {b[6]!r}")
    # soft: line-vs-circle (non-incident)
    for o in edges:
        oa, ob = xy[o[0]], xy[o[1]]
        for (cid, cx, cy, r) in circs:
            if cid in (o[0], o[1]):
                continue
            if seg_hits_box(oa[0], oa[1], ob[0], ob[1],
                            cx - r, cy - r, cx + r, cy + r) and \
                    _seg_circle_dist(oa, ob, cx, cy) < r:
                soft["line_circle_crossings"] += 1
    return hard, soft


def _seg_circle_dist(a, b, cx, cy):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return ((cx - ax) ** 2 + (cy - ay) ** 2) ** 0.5
    t = max(0.0, min(1.0, ((cx - ax) * dx + (cy - ay) * dy)
                     / (dx * dx + dy * dy)))
    px, py = ax + t * dx, ay + t * dy
    return ((cx - px) ** 2 + (cy - py) ** 2) ** 0.5


# -------------------------------------------------------------- narrow (R16+)
N_W_LBL, N_W_SUB, N_W_EDGE = 10.1, 10.1, 10.6
# Glyph extents (baseline -0.8em .. +0.3em, rounded outward),
# matching the narrow media-query font sizes (titles 18px,
# subs 16.5px, edge labels 16.5px). The Cycle 18b centred
# boxes (baseline +/-10) under-measured glyph tops by ~4 units.
N_THM_LABEL = (33, 54)   # baseline y+48, 18px
N_THM_SUB = (49, 68)     # baseline y+63, 16.5px
N_CPT_LABEL = (15, 36)   # baseline y+30, 18px
N_CPT_SUB = (30, 49)     # baseline y+44, 16.5px
N_EDGE_BOX = (-13, 5)    # baseline ly, 16.5px


def narrow_violations(model, layout, edge_pos, short=None,
                      narrow_overrides=None):
    """Hard violations under strengthened R16. layout is the
    narrow_layout.compute_narrow_layout result; edge_pos maps
    (frm, to) -> (frac, ox, oy)."""
    short = short if short is not None else short_labels(model)
    pos = layout["pos"]
    vb_w, vb_h = layout["vb_w"], layout["vb_h"]
    boxes = []
    circs = []  # (id, x, y, hit_r, core_r)
    for t in model["theorems"]:
        p = pos[t["legacy_id"]]
        lab = short.get(t["legacy_id"]) or t["title"].split(" — ")[0]
        lw = len(lab) * N_W_LBL
        boxes.append(("thm-label", t["legacy_id"], p["x"] - lw / 2,
                      p["y"] + N_THM_LABEL[0], p["x"] + lw / 2,
                      p["y"] + N_THM_LABEL[1], lab))
        sw = len(t["field"]) * N_W_SUB
        boxes.append(("thm-sub", t["legacy_id"], p["x"] - sw / 2,
                      p["y"] + N_THM_SUB[0], p["x"] + sw / 2,
                      p["y"] + N_THM_SUB[1], t["field"]))
        circs.append((t["legacy_id"], p["x"], p["y"], 34, 19))
    for c in model["concepts"]:
        p = pos[c["id"]]
        lw = len(c["label"]) * N_W_LBL
        boxes.append(("cpt-label", c["id"], p["x"] - lw / 2,
                      p["y"] + N_CPT_LABEL[0], p["x"] + lw / 2,
                      p["y"] + N_CPT_LABEL[1], c["label"]))
        sw = len(c["sub"]) * N_W_SUB
        boxes.append(("cpt-sub", c["id"], p["x"] - sw / 2,
                      p["y"] + N_CPT_SUB[0], p["x"] + sw / 2,
                      p["y"] + N_CPT_SUB[1], c["sub"]))
        circs.append((c["id"], p["x"], p["y"], 26, 11))
    hard = []
    soft = {"line_circle_crossings": 0}
    for (cid, cx, cy, hr, _cr) in circs:
        if cx - hr < 0 or cx + hr > vb_w or cy - hr < 0 or cy + hr > vb_h:
            hard.append(f"narrow node circle out of viewBox: {cid}")
    for b in boxes:
        if b[2] < 0 or b[4] > vb_w or b[3] < 0 or b[5] > vb_h:
            hard.append(f"narrow label out of viewBox: {b[0]} {b[1]} "
                        f"{b[6]!r}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[1] == b[1]:
                continue
            if overlap(inflate((a[2], a[3], a[4], a[5])),
                       (b[2], b[3], b[4], b[5])):
                hard.append(f"narrow label overlap: {a[0]} {a[1]} "
                            f"{a[6]!r} vs {b[0]} {b[1]} {b[6]!r}")
    for b in boxes:
        ib = inflate((b[2], b[3], b[4], b[5]))
        for (cid, cx, cy, hr, _cr) in circs:
            if cid == b[1]:
                continue
            if box_circle(ib[0], ib[1], ib[2], ib[3], cx, cy, hr):
                hard.append(f"narrow label on node: {b[0]} {b[1]} "
                            f"{b[6]!r} overlaps node {cid} hit r={hr}")
    xy = {nid: (p["x"], p["y"]) for nid, p in pos.items()}
    edges = emitted_edges(model, narrow=True,
                          narrow_overrides=narrow_overrides)
    eboxes = []
    for (frm, to, label, dep_id) in edges:
        ax, ay = xy[frm]
        bx, by = xy[to]
        frac, ox, oy = edge_pos.get((frm, to), (0.5, 0, -10))
        lx = ax + (bx - ax) * frac + ox
        ly = ay + (by - ay) * frac + oy
        lw = len(label) * N_W_EDGE
        eb = (lx - lw / 2, ly + N_EDGE_BOX[0], lx + lw / 2,
              ly + N_EDGE_BOX[1])
        eboxes.append(((frm, to, label, dep_id), eb))
        if eb[0] < 0 or eb[2] > vb_w or eb[1] < 0 or eb[3] > vb_h:
            hard.append(f"narrow edge label out of viewBox: {label!r} "
                        f"({frm}->{to}) at ({lx:.0f},{ly:.0f})")
        ieb = inflate(eb)
        for b in boxes:
            if overlap(ieb, (b[2], b[3], b[4], b[5])):
                hard.append(f"narrow edge label {label!r} ({frm}->{to}) "
                            f"overlaps {b[0]} {b[1]} {b[6]!r}")
        for (cid, cx, cy, hr, cr) in circs:
            r = cr if cid in (frm, to) else hr
            if box_circle(ieb[0], ieb[1], ieb[2], ieb[3], cx, cy, r):
                hard.append(f"narrow edge label {label!r} ({frm}->{to}) "
                            f"on node {cid} r={r}")
    for i in range(len(eboxes)):
        for j in range(i + 1, len(eboxes)):
            ei, bi = eboxes[i]
            ej, bj = eboxes[j]
            if overlap(inflate(bi), bj):
                hard.append(f"narrow edge labels overlap: {ei[2]!r} "
                            f"({ei[0]}->{ei[1]}) vs {ej[2]!r} "
                            f"({ej[0]}->{ej[1]})")
    for (e, eb) in eboxes:
        ieb = inflate(eb)
        for o in edges:
            if o[3] == e[3]:
                continue
            oa, ob = xy[o[0]], xy[o[1]]
            if seg_hits_box(oa[0], oa[1], ob[0], ob[1],
                            ieb[0], ieb[1], ieb[2], ieb[3]):
                hard.append(f"narrow edge label {e[2]!r} ({e[0]}->{e[1]}) "
                            f"crossed by line {o[0]}->{o[1]}")
    # Non-incident line vs node label box: SOFT in narrow (the
    # two-column layout cannot route straight edges around every
    # label zone; R16 bounds the count). Hard on desktop.
    soft["line_label_crossings"] = 0
    for b in boxes:
        ib = inflate((b[2], b[3], b[4], b[5]))
        for o in edges:
            if b[1] in (o[0], o[1]):
                continue
            oa, ob = xy[o[0]], xy[o[1]]
            if seg_hits_box(oa[0], oa[1], ob[0], ob[1],
                            ib[0], ib[1], ib[2], ib[3]):
                soft["line_label_crossings"] += 1
    for o in edges:
        oa, ob = xy[o[0]], xy[o[1]]
        for (cid, cx, cy, hr, cr) in circs:
            if cid in (o[0], o[1]):
                continue
            if _seg_circle_dist(oa, ob, cx, cy) < cr:
                soft["line_circle_crossings"] += 1
    return hard, soft

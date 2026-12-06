#!/usr/bin/env python3
"""MATHNET Cycle 18 — EDGE_POS retune search (STEP 4), v2.

Coordinate descent over (frac, ox, oy) per edge with delta scoring
(only terms involving the moved edge are recomputed). Hard
constraints (must reach 0), under BOTH metric sets:
  desktop (R13 char widths 7.0/6.1/6.7): edge-label in viewBox,
    clear of node label/sub boxes, clear of non-endpoint circles
    (r=30/11) and endpoint cores (r=19/11), no edge-label vs
    edge-label overlap, no edge-label crossed by another line;
  mobile (PIL DejaVu rounded UP from the Cycle 18 CSS sizes
    15/12/13px -> PIL 16/13/14): edge-label clear of node boxes
    (mobile sizes), no edge-label vs edge-label overlap, no
    edge-label crossed by another line. (Mobile viewBox overflow
    is NOT a hard constraint: at the mobile initial zoom the graph
    edges are off-screen by design and pannable into view.)
Soft: crowding (edge-label boxes within 6px, desktop metrics, +5);
perpendicular distance from own line beyond 18 (+0.2/unit); drift
from current EDGE_POS (tie-break, +0.02/unit).
Deterministic: starts from the current EDGE_POS, fixed grid,
first-improvement moves.
"""
import ast
import json
import math
import re
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FL = ImageFont.truetype(SANS, 16)
FS = ImageFont.truetype(MONO, 13)
FE = ImageFont.truetype(MONO, 14)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_POS0 = ast.literal_eval(
    re.search(r"EDGE_POS = (\{.*?\n\})", bp, re.S).group(1))
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
pos = {t["legacy_id"]: dict(m["graph_positions"][t["id"]])
       for t in m["theorems"]}
for c in m["concepts"]:
    pos[c["id"]] = {"x": c["x"], "y": c["y"]}

edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label})
EID = {e["id"]: e for e in edges}


def node_boxes(w_lbl, w_sub):
    out = []
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = t["title"].split(", by ")[0]
        lw = w_lbl(lab)
        out.append((t["legacy_id"], p["x"] - lw / 2, p["y"] + 41,
                    p["x"] + lw / 2, p["y"] + 55))
        sw = w_sub(t["field"])
        out.append((t["legacy_id"], p["x"] - sw / 2, p["y"] + 57,
                    p["x"] + sw / 2, p["y"] + 69))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        out.append((c["id"], p["x"] - lw / 2, p["y"] + 23,
                    p["x"] + lw / 2, p["y"] + 37))
        sw = w_sub(c["sub"])
        out.append((c["id"], p["x"] - sw / 2, p["y"] + 38,
                    p["x"] + sw / 2, p["y"] + 50))
    return out


NB_D = node_boxes(lambda s: len(s) * 7.0, lambda s: len(s) * 6.1)
NB_M = node_boxes(lambda s: FL.getlength(s), lambda s: FS.getlength(s))
circles = [(t["legacy_id"], pos[t["legacy_id"]]["x"],
            pos[t["legacy_id"]]["y"], 30, 19) for t in m["theorems"]]
circles += [(c["id"], c["x"], c["y"], 11, 11) for c in m["concepts"]]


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


def edge_box(e, frac, ox, oy, w_edge):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    lw = w_edge(e["label"])
    return (lx - lw / 2, ly - 6, lx + lw / 2, ly + 6)


def perp_dist(e, frac, ox, oy):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    dx, dy = b["x"] - a["x"], b["y"] - a["y"]
    L = math.hypot(dx, dy)
    return abs((lx - a["x"]) * dy - (ly - a["y"]) * dx) / L if L else 0.0


W_D = lambda s: len(s) * 6.7
W_M = lambda s: FE.getlength(s)


def static_hard(e, cand):
    """Hard violations of edge e's label alone (both metric sets):
    viewBox (desktop), node boxes, circles, other lines."""
    frac, ox, oy = cand
    hard = 0
    for (w_edge, nbs, check_vb) in ((W_D, NB_D, True), (W_M, NB_M, False)):
        bx0, by0, bx1, by1 = edge_box(e, frac, ox, oy, w_edge)
        if check_vb and (bx0 < 0 or bx1 > 900 or by0 < 0 or by1 > 520):
            hard += 1
        for nb in nbs:
            if bx0 < nb[3] and nb[1] < bx1 and by0 < nb[4] and nb[2] < by1:
                hard += 1
        for (cid, cx, cy, r_halo, r_core) in circles:
            if cid in (e["frm"], e["to"]):
                if box_circle(bx0, by0, bx1, by1, cx, cy, r_core):
                    hard += 1
            elif box_circle(bx0, by0, bx1, by1, cx, cy, r_halo):
                hard += 1
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            bx0, by0, bx1, by1):
                hard += 1
    return hard


def pair_terms(e, cand, state):
    """(hard, soft) from pairs involving e (both metric sets for
    overlap; crowding on desktop metrics)."""
    hard = 0
    soft = 0.0
    bd = edge_box(e, *cand, W_D)
    bm = edge_box(e, *cand, W_M)
    for o in edges:
        if o["id"] == e["id"]:
            continue
        od = edge_box(o, *state[(o["frm"], o["to"])], W_D)
        om = edge_box(o, *state[(o["frm"], o["to"])], W_M)
        for (bi, bj) in ((bd, od), (bm, om)):
            if bi[0] < bj[2] and bj[0] < bi[2] and bi[1] < bj[3] and bj[1] < bi[3]:
                hard += 1
        if (bd[0] - 6 < od[2] and od[0] < bd[2] + 6
                and bd[1] - 6 < od[3] and od[1] < bd[3] + 6):
            soft += 5
    return hard, soft


def edge_soft(e, cand):
    soft = 0.2 * max(0.0, perp_dist(e, *cand) - 18)
    f0, x0, y0 = EDGE_POS0.get((e["frm"], e["to"]), (0.5, 0, -10))
    soft += 0.02 * (abs(cand[0] - f0) * 100 + abs(cand[1] - x0)
                    + abs(cand[2] - y0))
    return soft


def total(state):
    hard = 0
    soft = 0.0
    for e in edges:
        hard += static_hard(e, state[(e["frm"], e["to"])])
        soft += edge_soft(e, state[(e["frm"], e["to"])])
    seen = set()
    for e in edges:
        ph, ps = pair_terms(e, state[(e["frm"], e["to"])], state)
        hard += ph  # each pair counted twice; consistent for descent
        soft += ps
    return hard, soft


state = {(e["frm"], e["to"]): EDGE_POS0.get((e["frm"], e["to"]),
                                            (0.5, 0, -10)) for e in edges}
FRACS = [round(0.15 + 0.05 * i, 2) for i in range(16)]
OXS = list(range(-70, 71, 5))
OYS = list(range(-35, 36, 5))
CANDS = [(f, x, y) for f in FRACS for x in OXS for y in OYS]

cur = total(state)
print(f"start: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
for it in range(15):
    improved = False
    for e in edges:
        key = (e["frm"], e["to"])
        cur_e = state[key]
        # delta baseline: terms involving e at its current position
        base_h = static_hard(e, cur_e) + pair_terms(e, cur_e, state)[0]
        base_s = edge_soft(e, cur_e) + pair_terms(e, cur_e, state)[1]
        best, best_key = cur_e, (base_h, base_s)
        for cand in CANDS:
            if cand == cur_e:
                continue
            h = static_hard(e, cand) + pair_terms(e, cand, state)[0]
            s = edge_soft(e, cand) + pair_terms(e, cand, state)[1]
            if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                best, best_key = cand, (h, s)
        if best != cur_e:
            state[key] = best
            improved = True
    cur = total(state)
    print(f"iter {it}: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
    if cur[0] == 0 and not improved:
        break

print(f"final: hard={cur[0]} soft={cur[1]:.2f}")
print("changed EDGE_POS entries:")
for e in edges:
    key = (e["frm"], e["to"])
    old = EDGE_POS0.get(key, (0.5, 0, -10))
    if state[key] != old:
        print(f'    {key!r}: {state[key]!r},  # was {old!r} '
              f'({e["id"]} {e["label"]!r})')
print("full EDGE_POS:")
for e in edges:
    key = (e["frm"], e["to"])
    print(f'    {key!r}: {state[key]!r},')

#!/usr/bin/env python3
"""MATHNET Cycle 18b — NARROW_EDGE_POS search (v2, precomputed).

Coordinate descent over (frac, ox, oy) per edge for the narrow
portrait layout (model/narrow_layout.py). Hard constraints (must
reach 0), under BOTH metric sets:
  R16 char widths (title 10.1 / sub 10.1 / edge 10.6 per char):
    edge-label in viewBox, clear of node label/sub boxes, clear
    of non-endpoint hit circles (r=34/26) and endpoint cores
    (r=19/11), no edge-label vs edge-label overlap, no
    edge-label crossed by another line;
  PIL DejaVu at rounded-up narrow sizes (sans 19 / mono 17 /
    mono 17; CSS is 18/16.5/16.5): same classes, real widths.
Soft: crowding (edge-label boxes within 6 units, R16 metrics,
+5); perpendicular distance from own line beyond 20 (+0.2/unit);
drift from the (0.5, 0, -10) default (tie-break, +0.02/unit).

v2 speed: static_hard(e, cand) is state-independent, so it is
precomputed once per (edge, candidate); the descent then only
recomputes pair terms. Phase 1: coarse grid (frac step .05,
ox/oy step 5). Phase 2: fine local grid around each edge's
current position (frac step .005, ox/oy step 2) until hard=0
and no improvement. Deterministic throughout. Prints the tuned
NARROW_EDGE_POS table, any residual hard violations by name,
and a through-core line report (accepted residual class;
record only).
"""
import ast
import json
import math
import re
import sys
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "model"))
import narrow_layout as NL

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FL = ImageFont.truetype(SANS, 19)
FS = ImageFont.truetype(MONO, 17)
FE = ImageFont.truetype(MONO, 17)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
lay = NL.compute_narrow_layout(m, short)
pos = lay["pos"]
VB_W, VB_H = lay["vb_w"], lay["vb_h"]
bad = NL.verify_node_geometry(m, lay, short)
assert not bad, f"node geometry violations before search: {bad}"

LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    label = NL.narrow_edge_label(d["id"], label)
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label})


def node_boxes(w_lbl, w_sub):
    out = []
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = NL.theorem_label(t, short)
        lw = w_lbl(lab)
        out.append((t["legacy_id"], p["x"] - lw / 2,
                    p["y"] + NL.THM_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + NL.THM_TITLE_BOX[1]))
        sw = w_sub(t["field"])
        out.append((t["legacy_id"], p["x"] - sw / 2,
                    p["y"] + NL.THM_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + NL.THM_SUB_BOX[1]))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        out.append((c["id"], p["x"] - lw / 2,
                    p["y"] + NL.CPT_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + NL.CPT_TITLE_BOX[1]))
        sw = w_sub(c["sub"])
        out.append((c["id"], p["x"] - sw / 2,
                    p["y"] + NL.CPT_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + NL.CPT_SUB_BOX[1]))
    return out


NB_R = node_boxes(lambda s: len(s) * NL.W_TITLE,
                  lambda s: len(s) * NL.W_SUB)
NB_P = node_boxes(lambda s: FL.getlength(s), lambda s: FS.getlength(s))
circles = NL.circles(m, lay)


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
    return (lx - lw / 2, ly - NL.EDGE_BOX_HALF,
            lx + lw / 2, ly + NL.EDGE_BOX_HALF)


def perp_dist(e, frac, ox, oy):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    dx, dy = b["x"] - a["x"], b["y"] - a["y"]
    L = math.hypot(dx, dy)
    return abs((lx - a["x"]) * dy - (ly - a["y"]) * dx) / L if L else 0.0


W_R = lambda s: len(s) * NL.W_EDGE
W_P = lambda s: FE.getlength(s)


def static_hard(e, cand, detail=None):
    """State-independent hard violations of e's label alone."""
    frac, ox, oy = cand
    hard = 0
    for (w_edge, nbs, mname) in ((W_R, NB_R, "R16"), (W_P, NB_P, "PIL")):
        bx0, by0, bx1, by1 = edge_box(e, frac, ox, oy, w_edge)
        if bx0 < 0 or bx1 > VB_W or by0 < 0 or by1 > VB_H:
            hard += 1
            if detail is not None:
                detail.append(f"{e['id']} {e['label']!r} out of viewBox [{mname}]")
        for nb in nbs:
            if bx0 < nb[3] and nb[1] < bx1 and by0 < nb[4] and nb[2] < by1:
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} overlaps node box {nb[0]} [{mname}]")
        for (cid, cx, cy, r_hit, r_core) in circles:
            if cid in (e["frm"], e["to"]):
                if box_circle(bx0, by0, bx1, by1, cx, cy, r_core):
                    hard += 1
                    if detail is not None:
                        detail.append(f"{e['id']} {e['label']!r} on endpoint core {cid} [{mname}]")
            elif box_circle(bx0, by0, bx1, by1, cx, cy, r_hit):
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} on node {cid} hit r={r_hit} [{mname}]")
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            bx0, by0, bx1, by1):
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} crossed by line {o['id']} [{mname}]")
    return hard


def pair_terms(e, cand, boxes_r, boxes_p, state):
    """(hard, soft) from edge-label pairs involving e. boxes_r/p
    map edge id -> current box under each metric set."""
    hard = 0
    soft = 0.0
    br = edge_box(e, *cand, W_R)
    bpi = edge_box(e, *cand, W_P)
    for o in edges:
        if o["id"] == e["id"]:
            continue
        orr, opi = boxes_r[o["id"]], boxes_p[o["id"]]
        for (bi, bj) in ((br, orr), (bpi, opi)):
            if bi[0] < bj[2] and bj[0] < bi[2] and bi[1] < bj[3] and bj[1] < bi[3]:
                hard += 1
        if (br[0] - 6 < orr[2] and orr[0] < br[2] + 6
                and br[1] - 6 < orr[3] and orr[1] < br[3] + 6):
            soft += 5
    return hard, soft


def edge_soft(e, cand):
    soft = 0.2 * max(0.0, perp_dist(e, *cand) - 20)
    soft += 0.02 * (abs(cand[0] - 0.5) * 100 + abs(cand[1])
                    + abs(cand[2] + 10))
    return soft


def boxes_for(state):
    br = {e["id"]: edge_box(e, *state[(e["frm"], e["to"])], W_R)
          for e in edges}
    bp_ = {e["id"]: edge_box(e, *state[(e["frm"], e["to"])], W_P)
           for e in edges}
    return br, bp_


def total(state, static_cache):
    br, bp_ = boxes_for(state)
    hard = 0
    soft = 0.0
    for e in edges:
        cand = state[(e["frm"], e["to"])]
        hard += static_cache[(e["id"], cand)]
        soft += edge_soft(e, cand)
        ph, ps = pair_terms(e, cand, br, bp_, state)
        hard += ph
        soft += ps
    return hard, soft


def descend(state, cands_by_edge, static_cache, label, max_iter=30):
    cur = total(state, static_cache)
    print(f"{label} start: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
    for it in range(max_iter):
        improved = False
        br, bp_ = boxes_for(state)
        for e in edges:
            key = (e["frm"], e["to"])
            cur_e = state[key]
            base_h = static_cache[(e["id"], cur_e)] + \
                pair_terms(e, cur_e, br, bp_, state)[0]
            base_s = edge_soft(e, cur_e) + \
                pair_terms(e, cur_e, br, bp_, state)[1]
            best, best_key = cur_e, (base_h, base_s)
            for cand in cands_by_edge[e["id"]]:
                if cand == cur_e:
                    continue
                sh = static_cache[(e["id"], cand)]
                if sh > best_key[0]:
                    continue  # cannot win on hard
                h = sh + pair_terms(e, cand, br, bp_, state)[0]
                s = edge_soft(e, cand) + \
                    pair_terms(e, cand, br, bp_, state)[1]
                if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                    best, best_key = cand, (h, s)
            if best != cur_e:
                state[key] = best
                br[e["id"]] = edge_box(e, *best, W_R)
                bp_[e["id"]] = edge_box(e, *best, W_P)
                improved = True
        cur = total(state, static_cache)
        print(f"{label} iter {it}: hard={cur[0]} soft={cur[1]:.2f}",
              flush=True)
        if not improved:
            break
    return cur


DEFAULT = (0.5, 0, -10)
state = {(e["frm"], e["to"]): DEFAULT for e in edges}

# Phase 1: coarse grid, static scores precomputed.
FRACS = [round(0.05 + 0.05 * i, 2) for i in range(19)]
OXS = list(range(-160, 161, 5))
OYS = list(range(-50, 51, 5))
COARSE = [(f, x, y) for f in FRACS for x in OXS for y in OYS]
print(f"precomputing static scores: {len(COARSE)} candidates x "
      f"{len(edges)} edges", flush=True)
static_cache = {}
for e in edges:
    for cand in COARSE:
        static_cache[(e["id"], cand)] = static_hard(e, cand)
    static_cache[(e["id"], DEFAULT)] = static_hard(e, DEFAULT)
cands1 = {e["id"]: COARSE for e in edges}
cur = descend(state, cands1, static_cache, "phase1")

# Phase 2: fine local grid around each current position.
for round_ in range(6):
    if cur[0] == 0:
        # one fine polish pass for soft, then stop
        pass
    cands2 = {}
    for e in edges:
        f0, x0, y0 = state[(e["frm"], e["to"])]
        cset = set()
        for df in [round(-0.05 + 0.005 * i, 3) for i in range(21)]:
            f = round(f0 + df, 3)
            if not (0.02 <= f <= 0.98):
                continue
            for dx in range(-20, 21, 2):
                for dy in range(-20, 21, 2):
                    cset.add((f, x0 + dx, y0 + dy))
        cands2[e["id"]] = sorted(cset)
        for cand in cands2[e["id"]]:
            if (e["id"], cand) not in static_cache:
                static_cache[(e["id"], cand)] = static_hard(e, cand)
    cur = descend(state, cands2, static_cache, f"phase2.{round_}")
    if cur[0] == 0:
        break

print(f"final: hard={cur[0]} soft={cur[1]:.2f}")
if cur[0]:
    print("RESIDUAL HARD VIOLATIONS:")
    br, bp_ = boxes_for(state)
    for e in edges:
        det = []
        static_hard(e, state[(e["frm"], e["to"])], det)
        for d in det:
            print("  " + d)
        ph, _ = pair_terms(e, state[(e["frm"], e["to"])], br, bp_, state)
        if ph:
            print(f"  {e['id']} {e['label']!r}: {ph} pair overlap(s)")
print("NARROW_EDGE_POS = {")
for e in edges:
    key = (e["frm"], e["to"])
    print(f'    {key!r}: {state[key]!r},  # {e["id"]} {e["label"]!r}')
print("}")


def seg_point_dist(x1, y1, x2, y2, px, py):
    dx, dy = x2 - x1, y2 - y1
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0,
                                         ((px - x1) * dx + (py - y1) * dy) / L2))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


print("\nthrough-core lines (record only):")
n_through = 0
for e in edges:
    a, b = pos[e["frm"]], pos[e["to"]]
    for (cid, cx, cy, r_hit, r_core) in circles:
        if cid in (e["frm"], e["to"]):
            continue
        d = seg_point_dist(a["x"], a["y"], b["x"], b["y"], cx, cy)
        if d < r_core:
            n_through += 1
            print(f"  {e['id']} {e['frm']}->{e['to']} passes {d:.1f} "
                  f"from {cid} centre (core r={r_core})")
print(f"  total: {n_through}")

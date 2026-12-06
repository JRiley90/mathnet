#!/usr/bin/env python3
"""Cycle 18b independent narrow-label analysis (mirror of Cycle 18's
analyze_labels.py discipline, for the portrait layout).

Reads the SHIPPED model/generated-prototype-v17.html narrow data
blocks (NARROW_VIEWBOX / NARROW_POS / NARROW_EDGE_POS /
NARROW_EDGE_LABEL) plus PROOFS/CONCEPTS/EDGES, and verifies the
narrow geometry under TWO metric sets:

  - R16 metrics: char widths 10.1 (titles/subs) / 10.6 (edge),
    label box extents thm 38..58 / 53..73, cpt 20..40 / 34..54,
    edge box +-10, hit circles 34/26, endpoint cores 19/11.
  - PIL metrics: real DejaVu Sans 18px / DejaVu Sans Mono 16.5px
    text widths measured with PIL (the generator's label fonts
    are system sans/mono stacks; DejaVu is the conservative
    stand-in used since Cycle 18).

Classes (same as Cycle 18):
  (i)   edge-label vs edge-label overlap      -- must be empty
  (ii)  edge-label crossed by another line    -- must be empty
  (iii) node-label line crossings             -- reported only
        (incident lines start at the node by construction; the
        paint-order halo masks them; accepted residual class)
Plus: node geometry (circles + label boxes in viewBox, no
label-label overlap, no label on another node's hit circle),
edge labels in viewBox / clear of node boxes / clear of circles,
and the through-core line report (record only).

Exit 0 iff (i) and (ii) are empty under BOTH metric sets and
node geometry is clean under both.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = HERE.parent / "model" / "generated-prototype-v17.html"

from PIL import ImageFont

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
f_title = ImageFont.truetype(SANS, 18)
f_sub = ImageFont.truetype(MONO, 17)   # 16.5px -> 17 (ceil)
f_edge = ImageFont.truetype(MONO, 17)


def pil_w(font, text):
    return font.getlength(text)


def extract(html, name):
    m = re.search(r"var " + re.escape(name) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    return json.loads(m.group(1)) if m else None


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


def box_circle(b, cx, cy, r):
    nx = max(b[0], min(cx, b[2]))
    ny = max(b[1], min(cy, b[3]))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def main():
    html = HTML.read_text(encoding="utf-8")
    proofs = extract(html, "PROOFS")
    concepts = extract(html, "CONCEPTS")
    edges = extract(html, "EDGES")
    pos = extract(html, "NARROW_POS")
    vb = extract(html, "NARROW_VIEWBOX")
    nep = extract(html, "NARROW_EDGE_POS") or {}
    nlab = extract(html, "NARROW_EDGE_LABEL") or {}
    short = extract(html, "SHORT_LABEL") or {}
    NW, NH = vb["w"], vb["h"]
    print(f"narrow viewBox {NW}x{NH}; {len(pos)} positions; "
          f"{len(edges)} edges")

    metric_sets = {
        "R16": (lambda t: len(t) * 10.1, lambda t: len(t) * 10.1,
                lambda t: len(t) * 10.6),
        "PIL": (lambda t: pil_w(f_title, t),
                lambda t: pil_w(f_sub, t),
                lambda t: pil_w(f_edge, t)),
    }
    all_clean = True
    for name, (wt, ws, we) in metric_sets.items():
        boxes = []   # (kind, id, x0,y0,x1,y1, text)
        circs = []   # (id, x, y, hit, core)
        for p in proofs:
            pt = pos[p["id"]]
            lab = short.get(p["id"]) or p["title"].split(" — ")[0]
            lw = wt(lab)
            boxes.append(("thm-label", p["id"], pt["x"] - lw / 2,
                          pt["y"] + 38, pt["x"] + lw / 2,
                          pt["y"] + 58, lab))
            sw = ws(p.get("field", ""))
            boxes.append(("thm-sub", p["id"], pt["x"] - sw / 2,
                          pt["y"] + 53, pt["x"] + sw / 2,
                          pt["y"] + 73, p.get("field", "")))
            circs.append((p["id"], pt["x"], pt["y"], 34, 19))
        for c in concepts:
            pt = pos[c["id"]]
            lw = wt(c.get("label", ""))
            boxes.append(("cpt-label", c["id"], pt["x"] - lw / 2,
                          pt["y"] + 20, pt["x"] + lw / 2,
                          pt["y"] + 40, c.get("label", "")))
            sw = ws(c.get("sub", ""))
            boxes.append(("cpt-sub", c["id"], pt["x"] - sw / 2,
                          pt["y"] + 34, pt["x"] + sw / 2,
                          pt["y"] + 54, c.get("sub", "")))
            circs.append((c["id"], pt["x"], pt["y"], 26, 11))
        node_viol = []
        for (cid, cx, cy, hr, cr) in circs:
            if cx - hr < 0 or cx + hr > NW or cy - hr < 0 or cy + hr > NH:
                node_viol.append(f"circle out of viewBox {cid}")
        for b in boxes:
            if b[2] < 0 or b[4] > NW or b[3] < 0 or b[5] > NH:
                node_viol.append(f"label out of viewBox {b[0]} {b[1]}")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[1] != b[1] and overlap(a[2:6], b[2:6]):
                    node_viol.append(f"label overlap {a[1]} vs {b[1]}")
        for b in boxes:
            for (cid, cx, cy, hr, cr) in circs:
                if cid != b[1] and box_circle(b[2:6], cx, cy, hr):
                    node_viol.append(f"label {b[1]} on node {cid}")
        eboxes = []
        edge_viol = []
        for e in edges:
            a, b = pos[e[0]], pos[e[1]]
            ep = nep.get(f"{e[0]}->{e[1]}") or [0.5, 0, -10]
            lx = a["x"] + (b["x"] - a["x"]) * ep[0] + ep[1]
            ly = a["y"] + (b["y"] - a["y"]) * ep[0] + ep[2]
            txt = nlab.get(f"{e[0]}->{e[1]}") or str(e[2])
            lw = we(txt)
            eb = (lx - lw / 2, ly - 10, lx + lw / 2, ly + 10)
            eboxes.append((e, eb))
            if eb[0] < 0 or eb[2] > NW or eb[1] < 0 or eb[3] > NH:
                edge_viol.append(f"edge label out of viewBox {e[0]}->{e[1]}")
            for bx in boxes:
                if overlap(eb, bx[2:6]):
                    edge_viol.append(
                        f"edge label {e[0]}->{e[1]} on {bx[0]} {bx[1]}")
            for (cid, cx, cy, hr, cr) in circs:
                r = cr if cid in (e[0], e[1]) else hr
                if box_circle(eb, cx, cy, r):
                    edge_viol.append(
                        f"edge label {e[0]}->{e[1]} on node {cid}")
        cls_i, cls_ii, cls_iii = [], [], []
        for i in range(len(eboxes)):
            for j in range(i + 1, len(eboxes)):
                ei, bi = eboxes[i]
                ej, bj = eboxes[j]
                if overlap(bi, bj):
                    cls_i.append(f"{ei[0]}->{ei[1]} vs {ej[0]}->{ej[1]}")
        for e, eb in eboxes:
            for o in edges:
                if o is e:
                    continue
                oa, ob = pos[o[0]], pos[o[1]]
                if seg_hits_box(oa["x"], oa["y"], ob["x"], ob["y"],
                                eb[0], eb[1], eb[2], eb[3]):
                    cls_ii.append(
                        f"label {e[0]}->{e[1]} crossed by {o[0]}->{o[1]}")
        for b in boxes:
            for o in edges:
                oa, ob = pos[o[0]], pos[o[1]]
                if seg_hits_box(oa["x"], oa["y"], ob["x"], ob["y"],
                                b[2], b[3], b[4], b[5]):
                    cls_iii.append(
                        f"{b[0]} {b[1]} crossed by {o[0]}->{o[1]}")
        clean = not node_viol and not edge_viol and not cls_i and not cls_ii
        all_clean = all_clean and clean
        print(f"[{name}] node violations: {len(node_viol)}; "
              f"edge-label violations: {len(edge_viol)}; "
              f"(i) overlaps: {len(cls_i)}; (ii) crossings: "
              f"{len(cls_ii)}; (iii) node-label crossings "
              f"(record only): {len(cls_iii)}")
        for v in node_viol + edge_viol + cls_i + cls_ii:
            print(f"  VIOLATION [{name}] {v}")
    # through-core report (record only, accepted residual class)
    print("through-core lines (record only):")
    n = 0
    for e in edges:
        a, b = pos[e[0]], pos[e[1]]
        for p in proofs:
            if p["id"] in (e[0], e[1]):
                continue
            pt = pos[p["id"]]
            dx, dy = b["x"] - a["x"], b["y"] - a["y"]
            L2 = dx * dx + dy * dy
            t = max(0.0, min(1.0, ((pt["x"] - a["x"]) * dx +
                                   (pt["y"] - a["y"]) * dy) / L2))
            d = math.hypot(pt["x"] - (a["x"] + t * dx),
                           pt["y"] - (a["y"] + t * dy))
            if d < 19:
                n += 1
                print(f"  {e[0]}->{e[1]} passes {d:.1f} from "
                      f"{p['id']} centre (core r=19)")
    print(f"  total: {n}")
    print("RESULT:", "CLEAN" if all_clean else "VIOLATIONS PRESENT")
    return 0 if all_clean else 1


if __name__ == "__main__":
    sys.exit(main())

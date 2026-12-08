#!/usr/bin/env python3
"""MATHNET narrow (<=860px) portrait graph layout — Cycle 18b.

The Cycle 18 MN-BL-17 fix started the narrow view zoomed (k=1.95
centred on the desktop 900x520 layout): labels became readable
(~11px at 390px) but 11 of 15 nodes started off-screen, including
both Cycle 17 theorems, and the ~201px graph band letterboxed
inside the fixed 520px stage. Cycle 18b replaces that with a true
portrait re-layout: under the 860px breakpoint the graph uses its
own narrow viewBox and node positions, so at 390px ALL nodes are
visible at load with readable labels and no letterbox.

This module is the single source of the narrow layout rule. It is
imported by build_prototype.py (which emits NARROW_POS /
NARROW_VIEWBOX / NARROW_EDGE_POS and the matching CSS
aspect-ratio) and by the cycle18b-work search/analysis scripts.
test_prototype.py R16 re-verifies the emitted artifact
independently (it does not import this module).

THE RULE (data-driven from the model; Wave 2 theorems land by the
same rule, no hand-maintained second copy of the data):

  * Columns: a theorem's column comes from its field —
    "Number theory" -> column 0 (left); "Geometry" and
    "Algebra & series" -> column 1 (right). A theorem whose field
    is not in the map (e.g. a future "Combinatorics") goes to the
    currently shorter column (ties -> column 1), so the layout
    stays balanced as the collection grows.
  * Row order within a column: (level, model order) — pathway
    level first, then admission order, which followed the
    dependency chain (FTA -> Euclid's lemma -> Bezout -> Fermat),
    so chain neighbours sit in adjacent rows.
  * Column x: 175 / 385 in a 560-wide viewBox. Row pitch 115;
    the right column is staggered +58 so cross-column label zones
    never share a y band.
  * Concepts: packed first-fit into band rows at the top in
    ascending neighbour-degree order (ties -> model order), so
    the concepts with the most theorem neighbours land in the
    LAST band row, closest to the theorems — the most-used
    concept edges stay shortest (Cycle 19: this ordering cuts
    line-vs-label crossings from 97 to 87 at 13 theorems vs the
    Cycle 18b affinity order). A concept joins the first row
    whose packed width (the wider of its label/sub widths,
    narrow metrics) plus its own still fits the viewBox minus
    margins, else a new row. Each row is packed by that width
    with 8-unit gaps and centred. Rows are 90 units apart
    starting at y=60. A new concept re-packs the band; the
    theorem area starts below it.
  * viewBox height is computed: last theorem row + label zone +
    30 units of bottom margin. The generator emits the CSS
    aspect-ratio from the same numbers, so the stage always
    matches the viewBox (no letterbox at any narrow width).

Geometry is verified with conservative char widths scaled from
R13's (title 7.0px/char at 12.5px -> 10.1 at 18px; sub 6.1 at
10px -> 10.1 at 16.5px; edge 6.7 at 10.5px -> 10.6 at 16.5px).
verify_node_geometry() must return no violations or the build
fails loudly — a future theorem whose title cannot fit its
column stops the build instead of shipping a clipped graph
(the same fail-loud contract as the LEVELS template-copy check).

Rendered sizes at a 390px viewport: the stage is 348px wide
(390 - 40 wrap padding - 2 graph-box border), so the scale is
348/560 = 0.6214 and the narrow CSS fonts render at title
18 x 0.6214 = 11.19px, sub 16.5 x 0.6214 = 10.25px, edge label
16.5 x 0.6214 = 10.25px — all at or above the MN-BL-17 targets
(>=11px titles, >=10px subs/edge labels) with every node visible.
"""

FIELD_COLUMN = {"Number theory": 0, "Geometry": 1,
                "Algebra & series": 1,
                # Cycle 19 (Wave 2 Batch 1): explicit homes for the
                # two new fields so the columns stay balanced
                # (7 left / 6 right at 13 theorems) instead of the
                # unmapped-field rule stacking both new theorems on
                # the right. "Combinatorics" sits with the other
                # counting/algebra material on the right;
                # "Set theory & logic" with the foundations column
                # on the left.
                "Combinatorics": 1, "Set theory & logic": 0}
# Narrow-only edge-label abbreviations, by dependency id. The
# portrait layout cannot place the 201-unit "modern telling uses"
# label (MN-DEP-000005) anywhere near its short c-contra->primes
# line: the c-div fan, c-right's near-vertical lines and the
# neighbouring label zones fence every 201-wide slot (search-
# proven — every candidate violates >=2 hard constraints; see
# cycle-18-log.md §14). Narrow shows the accurate shorthand
# "modern uses" (117 units); desktop keeps the full label, and
# the edge-info panel carries the relationship + source either
# way. Add an entry here only with the same search evidence.
NARROW_LABEL_OVERRIDES = {"MN-DEP-000005": "modern uses"}


def narrow_edge_label(dep_id, label):
    """The edge label text the narrow layout draws."""
    return NARROW_LABEL_OVERRIDES.get(dep_id, label)
VB_W = 560
COL_X = [175, 385]
ROW_PITCH = 115
STAGGER = 58
CONCEPT_ROW_Y0 = 60
CONCEPT_ROW_PITCH = 90
CONCEPT_GAP = 8
CONCEPT_MARGIN = 8
# Clearance from the concept band's label-zone bottom to the first
# theorem row centre: label zone ends at row_y+49 (glyph extents,
# Cycle 19); the first theorem hit circle (r=34) must clear it:
# 49 + 34 + 12 margin = 95; 100 kept for breathing room.
THEOREM_Y_CLEARANCE = 100
BOTTOM_MARGIN = 30

# Narrow CSS font sizes (SVG units) and the conservative per-char
# widths R16 asserts with (scaled from R13's, rounded up).
FONT_TITLE, FONT_SUB, FONT_EDGE = 18, 16.5, 16.5
W_TITLE, W_SUB, W_EDGE = 10.1, 10.1, 10.6
# Label box extents relative to the node centre (the renderer puts
# theorem titles at y+48, subs at y+63, concept titles at y+30,
# concept subs at y+44). Cycle 19: boxes at glyph extents
# (baseline -0.8em .. +0.3em, rounded outward) — the Cycle 18b
# centred boxes (baseline +/- ~0.56em) under-measured glyph tops
# by ~4 units, part of the metric-vs-render gap the v17 live test
# exposed. R16 asserts with these same numbers.
THM_TITLE_BOX = (33, 54)
THM_SUB_BOX = (49, 68)
CPT_TITLE_BOX = (15, 36)
CPT_SUB_BOX = (30, 49)
EDGE_BOX = (-13, 5)
HIT_R = {"theorem": 34, "concept": 26}
CORE_R = {"theorem": 19, "concept": 11}
# Stage width at a 390px viewport (390 - 40 wrap padding - 2
# graph-box border); the rendered-size acceptance maths uses it.
STAGE_W_390 = 348


def theorem_label(t, short):
    """The graph title the renderer draws for a theorem:
    SHORT_LABEL override, else the title before ' — '."""
    return short.get(t["legacy_id"]) or t["title"].split(" — ")[0]


def assign_columns(model):
    """legacy_id -> column (0/1), by the field rule above."""
    cols = {}
    counts = [0, 0]
    for t in model["theorems"]:
        c = FIELD_COLUMN.get(t["field"])
        if c is None:
            c = 0 if counts[0] < counts[1] else 1
        cols[t["legacy_id"]] = c
        counts[c] += 1
    return cols


def concept_affinity(model, cols):
    """concept id -> majority column of its theorem neighbours."""
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    out = {}
    for c in model["concepts"]:
        votes = [0, 0]
        for d in model["dependencies"]:
            if d["to_id"] == c["id"] and d["from_kind"] == "theorem":
                votes[cols[legacy[d["from_id"]]]] += 1
        out[c["id"]] = 0 if votes[0] >= votes[1] else 1
    return out


def compute_narrow_layout(model, short):
    """Return {vb_w, vb_h, pos, columns, concept_rows}.

    pos maps every node id (theorem legacy ids + concept ids) to
    {"x": int, "y": int} in narrow viewBox coordinates."""
    cols = assign_columns(model)
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    by_col = {0: [], 1: []}
    for t in model["theorems"]:
        by_col[cols[t["legacy_id"]]].append(t)
    for c in (0, 1):
        by_col[c].sort(key=lambda t: (t["level"], order[t["legacy_id"]]))

    # --- concepts: first-fit band rows, packed by the wider of
    #     label/sub (Cycle 19: a concept whose sub is wider than
    #     its label would otherwise be packed too tight and its
    #     sub box would spill into its neighbour's). Packing
    #     order is ascending neighbour degree so the most-used
    #     concepts land in the last band row, nearest the
    #     theorems (Cycle 19 tuning: 97 -> 87 line-vs-label
    #     crossings at 13 theorems). ---
    _deg = {c["id"]: 0 for c in model["concepts"]}
    for _d in model["dependencies"]:
        if _d["to_kind"] == "concept":
            _deg[_d["to_id"]] += 1
    _mid = {c["id"]: i for i, c in enumerate(model["concepts"])}
    concepts = sorted(model["concepts"],
                      key=lambda c: (_deg[c["id"]], _mid[c["id"]]))
    half_w = {c["id"]: max(len(c["label"]) * W_TITLE,
                           len(c["sub"]) * W_SUB) / 2 for c in concepts}
    rows = []  # list of concept lists
    row_w = []  # packed width (labels + gaps) per row
    for c in concepts:
        w = 2 * half_w[c["id"]]
        placed = False
        for i in range(len(rows)):
            if row_w[i] + CONCEPT_GAP + w <= VB_W - 2 * CONCEPT_MARGIN:
                rows[i].append(c)
                row_w[i] += CONCEPT_GAP + w
                placed = True
                break
        if not placed:
            rows.append([c])
            row_w.append(w)
    pos = {}
    for i, row in enumerate(rows):
        y = CONCEPT_ROW_Y0 + i * CONCEPT_ROW_PITCH
        cursor = CONCEPT_MARGIN
        xs = {}
        for c in row:
            xs[c["id"]] = cursor + half_w[c["id"]]
            cursor += 2 * half_w[c["id"]] + CONCEPT_GAP
        right_edge = cursor - CONCEPT_GAP
        shift = (VB_W - right_edge - CONCEPT_MARGIN) / 2
        for c in row:
            pos[c["id"]] = {"x": int(round(xs[c["id"]] + shift)), "y": y}

    # --- theorems: two columns below the concept band ---
    band_last_y = CONCEPT_ROW_Y0 + (len(rows) - 1) * CONCEPT_ROW_PITCH
    y0 = band_last_y + THEOREM_Y_CLEARANCE
    max_y = y0
    for c in (0, 1):
        for i, t in enumerate(by_col[c]):
            y = y0 + i * ROW_PITCH + (STAGGER if c == 1 else 0)
            pos[t["legacy_id"]] = {"x": COL_X[c], "y": y}
            max_y = max(max_y, y)
    vb_h = max_y + THM_SUB_BOX[1] + BOTTOM_MARGIN
    return {"vb_w": VB_W, "vb_h": vb_h, "pos": pos, "columns": cols,
            "concept_rows": [[c["id"] for c in r] for r in rows],
            "theorem_rows": {c: [t["legacy_id"] for t in by_col[c]]
                             for c in (0, 1)}}


def node_boxes(model, layout, short):
    """(kind, id, x0, y0, x1, y1, text) label boxes, narrow metrics."""
    pos = layout["pos"]
    out = []
    for t in model["theorems"]:
        p = pos[t["legacy_id"]]
        lab = theorem_label(t, short)
        lw = len(lab) * W_TITLE
        out.append(("thm-label", t["legacy_id"], p["x"] - lw / 2,
                    p["y"] + THM_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + THM_TITLE_BOX[1], lab))
        sw = len(t["field"]) * W_SUB
        out.append(("thm-sub", t["legacy_id"], p["x"] - sw / 2,
                    p["y"] + THM_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + THM_SUB_BOX[1], t["field"]))
    for c in model["concepts"]:
        p = pos[c["id"]]
        lw = len(c["label"]) * W_TITLE
        out.append(("cpt-label", c["id"], p["x"] - lw / 2,
                    p["y"] + CPT_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + CPT_TITLE_BOX[1], c["label"]))
        sw = len(c["sub"]) * W_SUB
        out.append(("cpt-sub", c["id"], p["x"] - sw / 2,
                    p["y"] + CPT_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + CPT_SUB_BOX[1], c["sub"]))
    return out


def circles(model, layout):
    """(id, x, y, hit_r, core_r) per node."""
    pos = layout["pos"]
    out = [(t["legacy_id"], pos[t["legacy_id"]]["x"],
            pos[t["legacy_id"]]["y"], HIT_R["theorem"],
            CORE_R["theorem"]) for t in model["theorems"]]
    out += [(c["id"], pos[c["id"]]["x"], pos[c["id"]]["y"],
             HIT_R["concept"], CORE_R["concept"])
            for c in model["concepts"]]
    return out


def _box_circle(bx0, by0, bx1, by1, cx, cy, r):
    nx = max(bx0, min(cx, bx1))
    ny = max(by0, min(cy, by1))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def _seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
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


# Cycle 19 (strengthened R16): overlap/crossing tests inflate
# boxes by this clearance margin, and a non-incident edge line
# crossing a node label/sub box is a hard violation (the v17 live
# test found labels struck through by lines the old metric called
# clean). Lines incident to the box's own node are excluded.
MARGIN = 2.0


def _inflate(b):
    return (b[2] - MARGIN, b[3] - MARGIN, b[4] + MARGIN, b[5] + MARGIN)


def verify_node_geometry(model, layout, short):
    """Hard violations of the node-label geometry (edge labels are
    verified separately once NARROW_EDGE_POS is tuned). Empty list
    = the layout is sound. Mirrors R16's node checks exactly,
    including the Cycle 19 margin and the non-incident
    line-vs-node-label crossing check."""
    vb_w, vb_h = layout["vb_w"], layout["vb_h"]
    boxes = node_boxes(model, layout, short)
    circs = circles(model, layout)
    bad = []
    for (cid, cx, cy, hr, _cr) in circs:
        if cx - hr < 0 or cx + hr > vb_w or cy - hr < 0 or cy + hr > vb_h:
            bad.append(f"node circle out of viewBox: {cid} at ({cx},{cy}) r={hr}")
    for b in boxes:
        if b[2] < 0 or b[4] > vb_w or b[3] < 0 or b[5] > vb_h:
            bad.append(f"label out of viewBox: {b[0]} {b[1]} {b[6]!r} "
                       f"x[{b[2]:.0f},{b[4]:.0f}] y[{b[3]:.0f},{b[5]:.0f}]")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[1] == b[1]:
                continue
            ia = _inflate(a)
            if ia[0] < b[4] and b[2] < ia[2] and ia[1] < b[5] and b[3] < ia[3]:
                bad.append(f"label overlap: {a[0]} {a[1]} {a[6]!r} vs "
                           f"{b[0]} {b[1]} {b[6]!r}")
    for b in boxes:
        ib = _inflate(b)
        for (cid, cx, cy, hr, _cr) in circs:
            if cid == b[1]:
                continue
            if _box_circle(ib[0], ib[1], ib[2], ib[3], cx, cy, hr):
                bad.append(f"label on node: {b[0]} {b[1]} {b[6]!r} "
                           f"overlaps node {cid} hit r={hr}")
    return bad


def narrow_line_crossings(model, layout, short):
    """Count non-incident edge lines crossing node label/sub
    boxes (Cycle 19 metric). In the two-column portrait layout
    straight edges from lower theorem rows to the concept band
    must pass upper label zones, so zero is geometrically
    impossible; R16 bounds this count as a no-regression guard
    and the narrow node-text halo is strengthened to mask the
    glyphs. Returns (count, detail list)."""
    boxes = node_boxes(model, layout, short)
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    pos = layout["pos"]
    detail = []
    for b in boxes:
        ib = _inflate(b)
        for d in model["dependencies"]:
            frm = legacy.get(d["from_id"], d["from_id"])
            to = legacy.get(d["to_id"], d["to_id"])
            if b[1] in (frm, to):
                continue
            a, bb = pos[frm], pos[to]
            if _seg_hits_box(a["x"], a["y"], bb["x"], bb["y"],
                             ib[0], ib[1], ib[2], ib[3]):
                detail.append(f"line {frm}->{to} crosses {b[0]} "
                              f"{b[1]} {b[6]!r}")
    return len(detail), detail


def rendered_sizes(vb_w):
    """Rendered font sizes (px) at a 390px viewport."""
    s = STAGE_W_390 / vb_w
    return {"scale": s, "title": FONT_TITLE * s, "sub": FONT_SUB * s,
            "edge": FONT_EDGE * s,
            "stage_h": STAGE_W_390 * 1.0}  # stage_h filled by caller


if __name__ == "__main__":
    import json
    from pathlib import Path
    m = json.loads((Path(__file__).parent / "mathnet-model-v1.json")
                   .read_text())
    short = {}
    for t in m["theorems"]:
        if ", by " in t["title"]:
            short[t["legacy_id"]] = t["title"].split(", by ")[0]
    lay = compute_narrow_layout(m, short)
    print(f"viewBox: 0 0 {lay['vb_w']} {lay['vb_h']}")
    print(f"concept rows: {lay['concept_rows']}")
    print(f"theorem rows: {lay['theorem_rows']}")
    for nid in sorted(lay["pos"]):
        print(f"  {nid}: {lay['pos'][nid]}")
    bad = verify_node_geometry(m, lay, short)
    print(f"node geometry violations: {len(bad)}")
    for b in bad:
        print("  " + b)
    rs = rendered_sizes(lay["vb_w"])
    print(f"rendered at 390px (stage {STAGE_W_390}px): scale "
          f"{rs['scale']:.4f}, titles {rs['title']:.2f}px, subs "
          f"{rs['sub']:.2f}px, edge labels {rs['edge']:.2f}px, "
          f"stage height {STAGE_W_390 * lay['vb_h'] / lay['vb_w']:.0f}px")

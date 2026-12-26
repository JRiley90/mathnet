#!/usr/bin/env python3
"""MATHNET Graph v2 deterministic layout (Cycle 20, WS-D).

Replaces the Cycle 19 hand-searched SVG positions with a build-time
deterministic layout for the Canvas 2D graph (Gemini audit Part 2(b)):

  * v45 at scale (>= 40 nodes, repair enabled): a serpentine
    candidate runs first -- nodes ordered by dependency adjacency
    (spectral ordering + seeded span annealing), laid out
    row-major serpentine (desktop 3 columns at w=1150, narrow 2
    staggered columns at w=560), edges routed by the expanded
    control-point search -- and ships when it verifies hard == 0
    on both breakpoints (measured at 99 theorems; see the
    serpentine section below). The classic layout below is the
    fallback, re-routed with the same expanded search.
  * Classic desktop: field columns (canonical order), each stacking its
    theorems by foundational depth, concepts in a top band. Stage
    width is capped for legibility (title font 16 renders >= 11px
    at the real ~804px stage width while w <= 1150; content packs
    to ~900-960); height grows from content (see "Stage growth
    rule" below).
  * Narrow (<=860px): 560-wide portrait, two columns balanced by
    field, concept band packed exactly as model/narrow_layout.py
    (ascending neighbour degree, first-fit by max(label, sub) width).
  * Edges are quadratic Beziers. The control point sits at the chord
    midpoint plus a perpendicular offset of clamp(0.18*chord, 12, 90),
    bowed AWAY from the nearest non-incident node centre; a
    deterministic candidate search then re-routes the control point
    (offset magnitude/sign and along-chord shift) to minimise
    curve-vs-label crossings. Edge labels anchor on the curve
    (default t=0.5) and are placed by a deterministic candidate
    search over (t, perpendicular offset).

Determinism contract: same (model, labels) in -> byte-identical JSON
out. No unseeded randomness (the serpentine anneal uses fixed
seeds), no dict/set iteration order dependence: every
iteration that can affect output is over an explicitly sorted list.
All emitted coordinates are rounded to 2 decimals BEFORE
verification, so verify_geometry() checks exactly what ships (the
coordinator's R21 guard re-implements the same maths from the JSON).

Geometry model (R13 glyph-extent metrics, boxes = baseline
-0.8em..+0.3em rounded outward, 2-unit clearance margin on every
overlap/crossing test):

  Desktop fonts (logical units): title 16 @ 9.0/char,
  sub 12.5 @ 7.7/char, edge label 13 @ 8.4/char (Cycle 19 glyph
  ratios 0.56/0.61/0.64em scaled to these fonts, rounded up).
  Narrow fonts: title 18 @ 10.1/char, sub 16.5 @ 10.1/char,
  edge label 16.5 @ 10.6/char (Cycle 19 narrow sizes; titles render
  18*348/560 = 11.19px at a 390px viewport).
  Text baselines (both layouts): theorem title y+48, theorem sub
  y+63, concept title y+30, concept sub y+44; edge-label baseline =
  label_y. Core radii: theorem 19, concept 11.
  A node's label box is the COMBINED title+sub box: horizontally
  centred on the node, width = max(title width, sub width),
  vertically title-top .. sub-bottom. One combined box per node is
  used for every check (a)-(f) — stricter than Cycle 19's separate
  title/sub boxes, so a pass here implies a pass there.

verify_geometry(layout, labels) checks, per the WS-D brief:
  (a) every node label box inside the stage;
  (b) no two node label boxes overlap (2-unit margin);
  (c) no node label box intersects a foreign node core;
  (d) every edge-label box inside the stage and clear of all node
      label boxes and all node cores;
  (e) edge-label boxes pairwise non-overlapping;
  (f) curve-vs-label crossings: each Bezier sampled at 25 points
      (24 segments); count non-incident (edge, label-box) pairs
      with at least one crossing segment. The raw crossing-segment
      count is also reported (soft). Desktop target 0; narrow is
      reported honestly (two-column portrait cannot route every
      curve around every label zone).
Hard total = a+b+c+d+e+f(pairs). Soft extras (curve segments
crossing edge-label boxes, curve-vs-foreign-core touches) are
reported but not hard: edge labels paint last with a halo and node
cores paint over curves, so those are masked by draw order.

Stage sizing (desktop): width is packed by the phase-stagger rule
(see the D_* constants): adjacent columns interleave vertically
(pitch 184, phase 92) so only same-phase columns need horizontal
clearance for their widest labels. Width floor 900, legibility cap
1150 (16*804/1150 = 11.2px titles at an 804px stage). Height =
concept band + tallest column stack + margins (floor 600).
If verification still finds hard violations after routing/label
search, the stage grows in deterministic steps: stack pitch first
(+16 per step, height is free via stage aspect), then small width
budgets distributed into the pitches, never past the 1150 cap;
the best (fewest hard violations) in-cap result wins.

Edge direction: layout edges keep MODEL direction (from =
dependent, to = prerequisite), keyed by layout node ids (theorem
legacy_id, concept id). Edge label text comes from the relationship
(EDGE_LABEL) with the Cycle 19 MN-DEP-000005 special case
("modern telling uses" desktop, "modern uses" narrow).

Labels contract: `labels` maps layout node id -> {"title", "sub"}.
Theorem MN ids (t["id"]) are also accepted as keys. Missing entries
fall back to the Cycle 19 rule (SHORT_LABEL-style title split,
sub = field; concepts label/sub from the model).

CLI: python3 graph_layout.py MODEL_JSON [LABELS_JSON]
prints {"layout": ..., "report": {"desktop": ..., "narrow": ...}}
as JSON (sort_keys). Without LABELS_JSON, labels are derived from
the model by the fallback rule above.
"""
import json
import math
import random
import sys

FIELD_ORDER = ["Number theory", "Algebra & series", "Geometry",
               "Combinatorics", "Set theory & logic", "Analysis"]

EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses",
              "proves_using": "proved by"}
# Cycle 19 special case (see model/narrow_layout.py): the
# primes->contradiction edge carries a longer accurate label.
DEP_LABEL_DESKTOP = {"MN-DEP-000005": "modern telling uses"}
DEP_LABEL_NARROW = {"MN-DEP-000005": "modern uses"}

MARGIN = 2.0

# Per-layout metrics. Box offsets are (top, bottom) relative to the
# node centre y (edge box: relative to the label baseline).
METRICS = {
    "desktop": {
        # Title font 16 so rendered titles stay >= 11px at the
        # real ~804px stage width (16*804/w; the layout keeps
        # w <= ~1000, giving ~13px). Per-char widths are Cycle
        # 19's glyph ratios (title 0.56em, sub 0.61em, edge
        # 0.64em) scaled to these fonts, rounded up. Boxes are
        # baseline -0.8em..+0.3em rounded outward, with the
        # baselines graph_v2.js draws: theorem title +48, sub
        # +63; concept title +30, sub +44.
        "w_title": 9.0, "w_sub": 7.7, "w_edge": 8.4,
        "font_title": 16.0, "font_sub": 12.5, "font_edge": 13.0,
        "thm_box": (35, 67), "cpt_box": (17, 48),
        "edge_box": (-11, 4),
        "core_r": {"theorem": 19, "concept": 11},
    },
    "narrow": {
        "w_title": 10.1, "w_sub": 10.1, "w_edge": 10.6,
        "font_title": 18.0, "font_sub": 16.5, "font_edge": 16.5,
        "thm_box": (33, 68), "cpt_box": (15, 49),
        "edge_box": (-13, 5),
        "core_r": {"theorem": 19, "concept": 11},
    },
}

# Desktop layout constants. The stage width is the binding
# constraint (page layout caps it; height is free via aspect
# ratio), so columns are packed horizontally by a phase-stagger
# argument and the stage grows vertically first:
#   * Each field column stacks its theorems by (depth, model
#     order) at D_STACK_PITCH. Odd columns are offset by D_PHASE.
#     A node's vertical footprint is core-top (-19) to label
#     bottom (+67) = 86 units. With pitch 184 / phase 92 the two
#     interleaved grids (relative offsets +92 and -92) clear each
#     other vertically in every pairing: boxes are y-disjoint and
#     cores clear neighbouring boxes (92-19 > 67+2 and
#     -92+67 < -19-2). Pitch must be >= 2*(86+2) for this; at
#     pitch 132 the -40 offset pairing puts a core inside the
#     neighbour's label band. So adjacent columns need no
#     horizontal clearance at all.
#   * Same-phase columns (two apart) share y bands, so their
#     centres must clear each other's widest labels:
#     pitch_i + pitch_{i+1} >= halfw_i + halfw_{i+2} + 44
#     (44 = worst-case lean pair 40 + margin 4).
# That packs six fields into ~950 units at title font 16
# (~13.5px rendered at an 804px stage).
D_MIN_W, D_MIN_H = 900, 600
D_MAX_W = 1150          # legibility cap: 16*804/1150 = 11.2px
D_PITCH_MIN = 118
D_SAME_PHASE_CLEAR = 44
D_SIDE_MARGIN = 10
D_BAND_Y0 = 54          # first concept row centre y
D_BAND_PITCH = 74
D_BAND_GAP = 14
D_TOP_PAD = 49          # first theorem centre below the band
D_STACK_PITCH = 184
D_PHASE = 92
D_BOTTOM_MARGIN = 30
# x lean inside a column grows with label width, depth, dependent
# count and same-depth stack position: wide labels lean right so
# their left edge stops blocking curves from the neighbouring
# column, and deeper/prerequisite theorems sit right of shallower
# labels so their upward curves exit past the label edge. The
# same-phase pitch constraint budgets the actual lean pair.
D_DEPTH_X_STEP = 8
D_STACK_X_STEP = 6
D_LEAN_MIN, D_LEAN_MAX = -18, 34
D_DEPENDENT_X_STEP = 20

# Narrow layout constants (model/narrow_layout.py rule).
N_W = 560
N_COL_X = [175, 385]
N_ROW_PITCH = 115
N_STAGGER = 58
N_BAND_Y0 = 60
N_BAND_PITCH = 90
N_BAND_GAP = 8
N_BAND_MARGIN = 8
N_THEOREM_CLEARANCE = 100
N_BOTTOM_MARGIN = 30


# ---------------------------------------------------------------- model
def theorem_node_id(t):
    return t["legacy_id"]


def compute_depths(model):
    """Foundational depth: concept 0; theorem = 1 + max depth of its
    theorem prerequisites (no prerequisites -> 1). Memoised DFS;
    a prerequisite cycle (should not exist) yields depth 1 for the
    back-edge so the function always terminates."""
    by_id = {t["id"]: t for t in model["theorems"]}
    memo = {}

    def depth(tid, seen):
        if tid in memo:
            return memo[tid]
        if tid in seen or tid not in by_id:
            return 0
        seen = seen | {tid}
        prereqs = by_id[tid].get("prerequisites") or []
        d = 1 + max([depth(p, seen) for p in prereqs], default=0)
        memo[tid] = d
        return d

    return {t["legacy_id"]: depth(t["id"], frozenset())
            for t in model["theorems"]}


_SHORT_TITLES = {
    "poincare-conjecture-3d": "Poincaré Conjecture (3D)",
    # Cycle 24 Increment 4: Dirichlet's full title is too wide
    # for the narrow stage (full title stays on the record).
    "dirichlet-theorem": "Dirichlet's Theorem",
    # v33 Batch B: narrow-stage short forms.
    "taylor-remainder": "Taylor's Theorem",
    "exp-limit": "Exponential Limit",
    "weil-conjectures": "Weil Conjectures",
    # v42 world-24 short forms (full titles on records).
    "jensen-inequality": "Jensen's Inequality",
    "holder-inequality": "Hölder's Inequality",
    "minkowski-inequality": "Minkowski Inequality",
    "bessel-inequality": "Bessel's Inequality",
    "spectral-theorem-hermitian": "Spectral Theorem",
    "halls-marriage-theorem": "Hall's Marriage Theorem",
    "inclusion-exclusion": "Inclusion–Exclusion",
    "mobius-inversion": "Möbius Inversion",
    "handshaking-lemma": "Handshaking Lemma",
    "youngs-inequality-products": "Young's Inequality",
    "law-of-cosines": "Law of Cosines",
    "gauss-lemma-primitive-product": "Gauss's Lemma",
    "determinant-multiplicativity": "Determinant det(MN)",
    "de-moivre-theorem": "De Moivre's Theorem",
    "bayes-theorem": "Bayes' Theorem",
    "markov-inequality": "Markov's Inequality",
    "chebyshev-inequality": "Chebyshev's Inequality",
    "liouville-theorem-complex": "Liouville's Theorem",
    "eisenstein-criterion": "Eisenstein's Criterion",
    "vieta-formulas": "Vieta's Formulas",
    "orbit-stabilizer": "Orbit–Stabilizer",
    "burnside-lemma": "Burnside's Lemma",
    "sylow-first-existence": "Sylow's First Theorem",
    "abel-summation": "Abel Summation",
    "halting-problem-undecidability": "Halting Problem",
    "abel-ruffini-criterion-one-direction": "Abel–Ruffini Criterion",
    "galois-correspondence": "Galois Correspondence",
    "central-limit-theorem-iid": "Central Limit Theorem",
    "strong-law-of-large-numbers": "Strong Law",
    "hahn-banach-normed-extension": "Hahn–Banach Theorem",
    "stone-weierstrass-real": "Stone–Weierstrass",
    "tychonoff-product-compactness": "Tychonoff's Theorem",
    "holomorphic-implies-analytic": "Holomorphic ⇒ Analytic",
    "stirling-formula": "Stirling's Formula",
    "irrationality-of-pi": "Irrationality of π",
    "minkowski-convex-body": "Minkowski Convex Body",
}


def resolve_labels(model, labels):
    """Normalise the caller's labels dict to layout node ids, with
    the Cycle 19 fallback for anything missing."""
    labels = labels or {}
    out = {}
    for t in model["theorems"]:
        nid = theorem_node_id(t)
        lab = labels.get(nid) or labels.get(t["id"])
        if lab:
            out[nid] = {"title": lab["title"], "sub": lab["sub"]}
        else:
            title = t["title"]
            if ", by " in title:
                title = title.split(", by ")[0]
            else:
                title = title.split(" — ")[0]
            # Cycle 23: recorded short forms for titles too
            # wide for the narrow stage (full title stays on
            # the theorem record and detail pages).
            title = _SHORT_TITLES.get(nid, title)
            out[nid] = {"title": title, "sub": t["field"]}
    for c in model["concepts"]:
        lab = labels.get(c["id"])
        if lab:
            out[c["id"]] = {"title": lab["title"], "sub": lab["sub"]}
        else:
            out[c["id"]] = {"title": c["label"], "sub": c["sub"]}
    return out


def model_edges(model, narrow=False):
    """[(from_id, to_id, label, dep_id)] in model direction
    (dependent -> prerequisite), layout node ids, sorted by
    (from, to, dep_id) for determinism."""
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    out = []
    for d in model["dependencies"]:
        frm = legacy.get(d["from_id"], d["from_id"])
        to = legacy.get(d["to_id"], d["to_id"])
        label = EDGE_LABEL.get(d["relationship"], d["relationship"])
        dep_id = d.get("id", "")
        if narrow:
            label = DEP_LABEL_NARROW.get(dep_id, label)
        else:
            label = DEP_LABEL_DESKTOP.get(dep_id, label)
        out.append((frm, to, label, dep_id))
    out.sort(key=lambda e: (e[0], e[1], e[3]))
    return out


def node_kinds(model):
    kinds = {t["legacy_id"]: "theorem" for t in model["theorems"]}
    kinds.update({c["id"]: "concept" for c in model["concepts"]})
    return kinds


# -------------------------------------------------------------- geometry
def label_width(text, per_char):
    return len(text) * per_char


def combined_box(nid, x, y, kind, labels, m):
    """(x0, y0, x1, y1) combined title+sub box for a node."""
    lab = labels[nid]
    w = max(label_width(lab["title"], m["w_title"]),
            label_width(lab["sub"], m["w_sub"]))
    top, bottom = m["thm_box"] if kind == "theorem" else m["cpt_box"]
    return (x - w / 2, y + top, x + w / 2, y + bottom)


def edge_label_box(lx, ly, label, m):
    w = label_width(label, m["w_edge"])
    top, bottom = m["edge_box"]
    return (lx - w / 2, ly + top, lx + w / 2, ly + bottom)


def inflate(box, m=MARGIN):
    return (box[0] - m, box[1] - m, box[2] + m, box[3] + m)


def boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def box_circle(box, cx, cy, r):
    nx = max(box[0], min(cx, box[2]))
    ny = max(box[1], min(cy, box[3]))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def seg_hits_box(x1, y1, x2, y2, box):
    """Liang-Barsky segment vs axis-aligned box (inclusive)."""
    bx0, by0, bx1, by1 = box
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


def bezier_point(p0, c, p1, t):
    mt = 1.0 - t
    return (mt * mt * p0[0] + 2 * mt * t * c[0] + t * t * p1[0],
            mt * mt * p0[1] + 2 * mt * t * c[1] + t * t * p1[1])


def bezier_segments(p0, c, p1, samples=25):
    pts = [bezier_point(p0, c, p1, i / (samples - 1))
           for i in range(samples)]
    return [(pts[i], pts[i + 1]) for i in range(samples - 1)]


def curve_crossings(p0, c, p1, boxes, limit=None, seg_limit=None):
    """(pairs, segments): boxes is {node_id: inflated box}; counts
    boxes hit by >=1 segment and total hitting segments. Boxes
    outside the curve's control-polygon bounding box are skipped
    (the curve lies inside it), as are segments whose own bounding
    box misses the label box. With `limit`, returns early once
    pairs exceeds it (routing search only); with `seg_limit`,
    also returns early once pairs == limit and segments exceeds
    seg_limit (the candidate cannot win the routing tie-break).
    The segment-box test is inlined (Liang-Barsky, same maths as
    seg_hits_box) because this is the routing search's hot loop."""
    pts = []
    for i in range(25):
        t = i / 24
        mt = 1.0 - t
        a, b, d = mt * mt, 2 * mt * t, t * t
        pts.append((a * p0[0] + b * c[0] + d * p1[0],
                    a * p0[1] + b * c[1] + d * p1[1]))
    segs = []
    for i in range(24):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        segs.append((x1, y1, x2, y2,
                     x1 if x1 < x2 else x2, y1 if y1 < y2 else y2,
                     x2 if x1 < x2 else x1, y2 if y1 < y2 else y1))
    minx = min(p0[0], c[0], p1[0])
    maxx = max(p0[0], c[0], p1[0])
    miny = min(p0[1], c[1], p1[1])
    maxy = max(p0[1], c[1], p1[1])
    pairs = 0
    seg_hits = 0
    _items = boxes.items() if isinstance(boxes, dict) else boxes
    for nid, _box in _items:
        bx0, by0, bx1, by1 = _box
        if bx1 < minx or bx0 > maxx or by1 < miny or by0 > maxy:
            continue
        hits = 0
        for (x1, y1, x2, y2, sx0, sy0, sx1, sy1) in segs:
            if sx1 < bx0 or sx0 > bx1 or sy1 < by0 or sy0 > by1:
                continue
            dx, dy = x2 - x1, y2 - y1
            t0, t1 = 0.0, 1.0
            ok = True
            for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                         (-dy, y1 - by0), (dy, by1 - y1)):
                if p == 0:
                    if q < 0:
                        ok = False
                        break
                else:
                    t = q / p
                    if p < 0:
                        if t > t0:
                            t0 = t
                    else:
                        if t < t1:
                            t1 = t
                    if t0 > t1:
                        ok = False
                        break
            if ok:
                hits += 1
        if hits:
            pairs += 1
            seg_hits += hits
            if limit is not None and pairs > limit:
                return pairs, seg_hits
            if (limit is not None and seg_limit is not None
                    and pairs == limit and seg_hits > seg_limit):
                return pairs, seg_hits
    return pairs, seg_hits


# ------------------------------------------------------------- routing
def base_control(p0, p1, nodes_xy, incident):
    """Chord-midpoint control point bowed away from the nearest
    non-incident node centre. Offset = clamp(0.18*chord, 12, 90).
    Perp = (-dy, dx)/len. The nearest node's signed distance picks
    the side; ties (no node / exactly on the chord) bow to +perp."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    off = max(12.0, min(90.0, 0.18 * chord))
    best = None  # (dist, node_id, signed)
    for nid in sorted(nodes_xy):
        if nid in incident:
            continue
        nx, ny = nodes_xy[nid]
        # signed perpendicular distance of the node from the chord
        signed = (nx - p0[0]) * px + (ny - p0[1]) * py
        dist = abs(signed)
        cand = (dist, nid, signed)
        if best is None or cand < best:
            best = cand
    sign = 1.0
    if best is not None and best[2] > 0:
        sign = -1.0
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    return (mx + sign * off * px, my + sign * off * py)


def route_edge(p0, p1, nodes_xy, incident, inflated_boxes,
               trial=False, max_pairs=None):
    """Deterministic control-point search: minimise non-incident
    curve-vs-label crossings. Candidates place the control point at
    p0 + s*(p1-p0) + off*perp over a fixed (s, off) grid, so curves
    can leave an endpoint sideways and thread the vertical channels
    between label boxes. Score = (crossing pairs, crossing
    segments, preference), where preference favours controls near
    the base control (midpoint, away-side offset) so clean curves
    keep the simple shape. The base control itself is always in the
    grid (s=0.5, off=base_off)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    base = base_control(p0, p1, nodes_xy, incident)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    base_off = (base[0] - mx) * px + (base[1] - my) * py
    foreign = {nid: b for nid, b in inflated_boxes.items()
               if nid not in incident}
    foreign_items = sorted(foreign.items())
    best = None  # (pairs, seg_hits, preference, control)
    best_by_side = {}  # bow side (+1/-1) -> best candidate

    def consider(c, pref):
        nonlocal best
        limit = best[0] if best is not None else max_pairs
        if max_pairs is not None and limit is not None:
            limit = min(limit, max_pairs)
        # Large graphs only: stop counting segments once the
        # candidate cannot win the (pairs, segments) tie-break.
        seg_limit = (best[1] if best is not None
                     and len(foreign) > 40 else None)
        pairs, seg_hits = curve_crossings(p0, c, p1, foreign_items,
                                          limit=limit,
                                          seg_limit=seg_limit)
        cand = (pairs, seg_hits, pref, c)
        if best is None or cand[:3] < best[:3]:
            best = cand
        side = 1 if (c[0] - mx) * px + (c[1] - my) * py >= 0 else -1
        cur = best_by_side.get(side)
        if cur is None or cand[:3] < cur[:3]:
            best_by_side[side] = cand

    def grid(ss, offs):
        for s in ss:
            for off in offs:
                c = (p0[0] + s * dx + off * px,
                     p0[1] + s * dy + off * py)
                pref = abs(off - base_off) + abs(s - 0.5) * chord
                consider(c, pref)
                if best[0] == 0 and best[2] == 0:
                    return True
        return best[0] == 0

    # Coarse grid first (base control is its first candidate); most
    # edges are clean there and return immediately.
    if grid([0.5, 0.3, 0.7, 0.15, 0.85],
            [base_off, 0.0, 45.0, -45.0, 90.0, -90.0, 150.0, -150.0,
             230.0, -230.0, 330.0, -330.0, 450.0, -450.0]):
        return best[3]
    # Fine grid around the coarse winner.
    bc = best[3]
    bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / (chord * chord)
    boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
    fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
              if 0.03 <= bs + d <= 0.97]
    fine_o = [boff + d for d in (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
    if grid(fine_s, fine_o):
        return best[3]
    # Channel candidates: control points in the vertical channels
    # just beside label boxes near the chord (box edge +/- 24) and
    # midway between node columns, at a few heights (endpoints,
    # midpoint, nearest band-gap centres). These thread curves
    # through gaps the (s, off) grids can miss. Candidate count is
    # capped so 100-theorem layouts stay fast.
    gxs = set()
    lo = min(p0[0], p1[0]) - 320
    hi = max(p0[0], p1[0]) + 320
    small = len(foreign) <= 40
    for nid in sorted(foreign):
        b = foreign[nid]
        if not small:
            bcx, bcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            # large graphs: only boxes near the chord line
            dist = abs((bcx - p0[0]) * px + (bcy - p0[1]) * py)
            if dist > 300:
                continue
        for gx in (b[0] - 24, b[2] + 24):
            if lo <= gx <= hi:
                gxs.add(round(gx, 2))
    xs = sorted({round(xy[0], 2) for xy in nodes_xy.values()})
    for i in range(len(xs) - 1):
        gx = (xs[i] + xs[i + 1]) / 2
        if lo <= gx <= hi:
            gxs.add(round(gx, 2))
    gys = {p0[1], my, p1[1]}
    bands = sorted({(round(b[1], 2), round(b[3], 2))
                    for b in foreign.values()})
    gaps = []
    for i in range(len(bands) - 1):
        gy = (bands[i][1] + bands[i + 1][0]) / 2
        if min(p0[1], p1[1]) - 60 <= gy <= max(p0[1], p1[1]) + 60:
            gaps.append(gy)
    gaps.sort(key=lambda gy: (abs(gy - my), gy))
    gys.update(gaps[:12] if small else gaps[:2])
    if small:
        gx_order = sorted(gxs)
    else:
        # Large graphs: nearest channels first, capped count.
        gx_order = sorted(gxs, key=lambda gx: (abs(gx - mx), gx))[:24]
    for gx in gx_order:
        for gy in sorted(gys):
            pref = 400 + abs(gx - mx) + abs(gy - my)
            consider((gx, gy), pref)
            if best[0] == 0:
                return best[3]
    if trial:
        # Descent trial scoring: coarse+fine+channel candidates
        # only. The full search below is a superset, so a trial
        # score never understates the final crossing count.
        return best[3]
    # Final fallback for stubborn edges: the dense (s, off) grid
    # (large graphs cap the offset range; the descent pass opens
    # channels by moving nodes instead of extreme bows).
    dense_offs = [base_off, 0.0, 20.0, -20.0, 45.0, -45.0, 80.0,
                  -80.0, 120.0, -120.0, 170.0, -170.0, 230.0,
                  -230.0, 300.0, -300.0, 380.0, -380.0, 470.0,
                  -470.0, 570.0, -570.0, 700.0, -700.0, 850.0,
                  -850.0, 1000.0, -1000.0]
    if small:
        dense_offs += [1150.0, -1150.0, 1300.0, -1300.0,
                       1450.0, -1450.0]
    grid([0.5, 0.35, 0.65, 0.2, 0.8, 0.1, 0.9, 0.42, 0.58,
          0.05, 0.95, 0.28, 0.72], dense_offs)
    if best[0] == 0:
        return best[3]
    # Local refinement: deterministic hill-climbing around the
    # best control point on EACH bow side (shrinking steps, fixed
    # direction order). Threading windows can be a few units wide
    # (a curve clearing a label-box corner); the grids alone step
    # over them, and the clean route may bow the other way from
    # the grid's favourite.
    seeds = []
    for side in (1, -1):
        cand = best_by_side.get(side)
        if cand is not None and cand[3] not in [s[3] for s in seeds]:
            seeds.append(cand)
    if best not in seeds:
        seeds.append(best)
    hill_steps = ((48.0, 24.0, 12.0, 6.0, 3.0) if small
                  else (48.0, 24.0, 12.0, 6.0))
    hill_rounds = 24 if small else 8
    for seed in seeds:
        cur = seed
        for step in hill_steps:
            improved = True
            rounds = 0
            while improved and rounds < hill_rounds:
                improved = False
                rounds += 1
                bc = cur[3]
                for (ddx, ddy) in ((step, 0), (-step, 0), (0, step),
                                   (0, -step), (step, step),
                                   (step, -step), (-step, step),
                                   (-step, -step)):
                    c = (bc[0] + ddx, bc[1] + ddy)
                    pairs, seg_hits = curve_crossings(
                        p0, c, p1, foreign_items, limit=cur[0])
                    if (pairs, seg_hits) < (cur[0], cur[1]):
                        cur = (pairs, seg_hits, cur[2], c)
                        improved = True
                        break
                if cur[0] == 0:
                    break
            if cur[0] == 0:
                break
        if cur[:3] < best[:3]:
            best = cur
        if best[0] == 0:
            return best[3]
    return best[3]


def label_candidates(p0, c, p1, dense=True, stage=None):
    """(t, x, y) label-anchor candidates ordered by preference:
    near t=0.5 and small perpendicular offsets first. Perp is the
    curve tangent's perpendicular at t, oriented to the bow side.
    When `stage`=(w, h, label_w, box_top, box_bottom) is given,
    each candidate also yields a stage-clamped variant (anchor
    shifted so the label box sits fully inside the stage) at
    slightly worse preference, so narrow-layout labels near the
    stage edge always have an in-stage option."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy) or 1.0
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    bow = (c[0] - mx) * (-dy / chord) + (c[1] - my) * (dx / chord)
    bow_sign = 1.0 if bow >= 0 else -1.0
    cands = []
    if dense:
        ts = [0.5 + k * 0.025 for k in range(-14, 15)]
    else:
        ts = [0.5 + k * 0.04 for k in range(-9, 10)]
    offs = [10.0, 18.0, 4.0, 28.0, 40.0, -10.0, -18.0, -28.0,
            55.0, -40.0, 75.0, -55.0]
    for t in ts:
        pt = bezier_point(p0, c, p1, t)
        tx = 2 * (1 - t) * (c[0] - p0[0]) + 2 * t * (p1[0] - c[0])
        ty = 2 * (1 - t) * (c[1] - p0[1]) + 2 * t * (p1[1] - c[1])
        tl = math.hypot(tx, ty) or 1.0
        qx, qy = -ty / tl, tx / tl
        if qx * (-dy / chord) + qy * (dx / chord) < 0:
            qx, qy = -qx, -qy
        for off in offs:
            o = off * bow_sign
            x, y = pt[0] + o * qx, pt[1] + o * qy
            pref = abs(t - 0.5) * 100 + abs(off)
            cands.append((pref, t, x, y))
            if stage is not None:
                sw, sh, lw, btop, bbot = stage
                cx = max(lw / 2 + 1, min(sw - lw / 2 - 1, x))
                cy = max(-btop + 1, min(sh - bbot - 1, y))
                if cx != x or cy != y:
                    cands.append((pref + 0.5, t, cx, cy))
    cands.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
    return [(t, x, y) for (_s, t, x, y) in cands]


def place_edge_labels(edges, nodes_xy, kinds, labels, m, w, h,
                      routed=None):
    """Place every edge label. Edges are processed hardest-first
    (widest label, then (from, to)); each takes the first candidate
    satisfying (d)+(e) against node boxes/cores and already-placed
    labels. If none satisfies, the candidate with fewest violations
    wins (counted honestly by verify_geometry). Returns
    {(from,to,dep_id): (cx, cy, label_x, label_y)} including the
    routed control points."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in nodes_xy.items()}
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    cores = [(nid, xy[0], xy[1], m["core_r"][kinds[nid]])
             for nid, xy in sorted(nodes_xy.items())]
    if routed is None:
        routed = {}
        for (frm, to, label, dep_id) in edges:
            p0, p1 = nodes_xy[frm], nodes_xy[to]
            c = route_edge(p0, p1, nodes_xy, {frm, to}, inflated)
            routed[(frm, to, dep_id)] = c
    order = sorted(edges,
                   key=lambda e: (-label_width(e[2], m["w_edge"]),
                                  e[0], e[1], e[3]))
    # Soft penalty: other edges' curves crossing this label box
    # (masked by the label halo at render time, but avoided when a
    # clean candidate exists). Precompute every routed curve's
    # segments + bounding box once; the soft score is evaluated
    # for at most the first 16 hard-clean candidates per edge.
    curve_segs = {}
    curve_bbox = {}
    for (frm, to, _label, dep_id) in edges:
        key = (frm, to, dep_id)
        curve_segs[key] = bezier_segments(
            nodes_xy[frm], routed[key], nodes_xy[to])
        xs = [nodes_xy[frm][0], routed[key][0], nodes_xy[to][0]]
        ys = [nodes_xy[frm][1], routed[key][1], nodes_xy[to][1]]
        curve_bbox[key] = (min(xs), min(ys), max(xs), max(ys))
    # Y-bucket prefilters (bucket = centre-y // 64; a candidate
    # checks buckets overlapping its y-range +- 40, which covers
    # every box/core that could overlap it: max centre distance
    # for an overlap is < 30 in both metrics). Counts are exact;
    # only the scan order changes.
    box_buckets = {}
    for nid in sorted(boxes):
        b = boxes[nid]
        box_buckets.setdefault(int(((b[1] + b[3]) / 2) // 64),
                               []).append(b)
    core_buckets = {}
    for (cid, cx, cy, r) in cores:
        core_buckets.setdefault(int(cy // 64), []).append((cx, cy, r))
    placed_buckets = {}  # inflated edge-label boxes, as placed

    def _viol(lx, ly, label, cap):
        """Hard violations (d)+(e) for a candidate anchor. Early
        exit once viol exceeds cap (ranking is viol-first, so the
        candidate cannot win)."""
        eb = edge_label_box(lx, ly, label, m)
        ieb = inflate(eb)
        viol = 0
        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
            viol += 1
        lo_b = int((ieb[1] - 40) // 64)
        hi_b = int((ieb[3] + 40) // 64)
        for bk in range(lo_b, hi_b + 1):
            for b in box_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if boxes_overlap(ieb, b):
                    viol += 1
        for bk in range(lo_b, hi_b + 1):
            for (cx, cy, r) in core_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if box_circle(ieb, cx, cy, r):
                    viol += 1
        for bk in range(lo_b, hi_b + 1):
            for pb in placed_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if boxes_overlap(ieb, pb):
                    viol += 1
        return viol

    soft_cap = 16 if len(edges) <= 40 else 4
    out = {}
    for (frm, to, label, dep_id) in order:
        p0, p1 = nodes_xy[frm], nodes_xy[to]
        c = routed[(frm, to, dep_id)]
        best = None  # (violations, soft_crossings, index, x, y)
        soft_evals = 0
        stage_info = (w, h, label_width(label, m["w_edge"]),
                      m["edge_box"][0], m["edge_box"][1])
        for idx, (_t, lx, ly) in enumerate(
                label_candidates(p0, c, p1, dense=len(edges) <= 40,
                                 stage=stage_info)):
            cap = best[0] if best is not None else None
            viol = _viol(lx, ly, label, cap)
            if viol == 0:
                ieb = inflate(edge_label_box(lx, ly, label, m))
                soft = 0
                for key in sorted(curve_segs):
                    if key == (frm, to, dep_id):
                        continue
                    bb = curve_bbox[key]
                    if bb[2] < ieb[0] or bb[0] > ieb[2] \
                            or bb[3] < ieb[1] or bb[1] > ieb[3]:
                        continue
                    if any(seg_hits_box(a[0], a[1], b[0], b[1], ieb)
                           for (a, b) in curve_segs[key]):
                        soft += 1
                        # Later index cannot beat an equal/better
                        # hard-clean best; stop counting.
                        if best is not None and best[0] == 0 \
                                and soft >= best[1]:
                            break
                cand = (0, soft, idx, lx, ly)
                if best is None or cand < best:
                    best = cand
                soft_evals += 1
                if soft == 0 or soft_evals >= soft_cap:
                    break
                continue
            cand = (viol, 0, idx, lx, ly)
            if best is None or cand < best:
                best = cand
        if best[0] > 0:
            # Extended fallback for stubborn labels: denser t,
            # offsets to +-200, stage-clamped variants. Only
            # strictly-fewer violations win; soft is ignored
            # (hard cleanliness first).
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            chord = math.hypot(dx, dy) or 1.0
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            bow = ((c[0] - mx) * (-dy / chord)
                   + (c[1] - my) * (dx / chord))
            bow_sign = 1.0 if bow >= 0 else -1.0
            ext = []
            offs = [0.0]
            for k in range(1, 21):
                offs += [10.0 * k, -10.0 * k]
            lw = label_width(label, m["w_edge"])
            for i in range(49):
                t = 0.02 + 0.02 * i
                pt = bezier_point(p0, c, p1, t)
                tx = (2 * (1 - t) * (c[0] - p0[0])
                      + 2 * t * (p1[0] - c[0]))
                ty = (2 * (1 - t) * (c[1] - p0[1])
                      + 2 * t * (p1[1] - c[1]))
                tl = math.hypot(tx, ty) or 1.0
                qx, qy = -ty / tl, tx / tl
                if qx * (-dy / chord) + qy * (dx / chord) < 0:
                    qx, qy = -qx, -qy
                for off in offs:
                    o = off * bow_sign
                    x, y = pt[0] + o * qx, pt[1] + o * qy
                    pref = abs(t - 0.5) * 100 + abs(off)
                    ext.append((pref, t, x, y))
                    cx2 = max(lw / 2 + 1, min(w - lw / 2 - 1, x))
                    cy2 = max(-m["edge_box"][0] + 1,
                              min(h - m["edge_box"][1] - 1, y))
                    if cx2 != x or cy2 != y:
                        ext.append((pref + 0.5, t, cx2, cy2))
            ext.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
            for j, (_p, _t, lx, ly) in enumerate(ext):
                viol = _viol(lx, ly, label, best[0] - 1)
                if viol < best[0]:
                    best = (viol, 0, 10000 + j, lx, ly)
                    if viol == 0:
                        break
        _v, _s, _i, lx, ly = best
        # Cycle 20 coordinator: a label outside the stage is
        # clipped at render — never acceptable. Clamp the
        # winning anchor so its box fits inside the stage
        # (only fires when every candidate violated; the clamp
        # trades a possible overlap for a visible label).
        _eb = edge_label_box(lx, ly, label, m)
        if _eb[0] < 0:
            lx += -_eb[0]
        if _eb[2] > w:
            lx -= _eb[2] - w
        if _eb[1] < 0:
            ly += -_eb[1]
        if _eb[3] > h:
            ly -= _eb[3] - h
        pb = inflate(edge_label_box(lx, ly, label, m))
        placed_buckets.setdefault(int(((pb[1] + pb[3]) / 2) // 64),
                                  []).append(pb)
        out[(frm, to, dep_id)] = (c[0], c[1], lx, ly)
    # Cycle 24 Inc 4 post-pass: a label whose best candidate
    # still violated (or whose stage clamp traded an
    # out-of-stage box for an overlap) is re-searched against
    # ALL placed labels with the extended candidate set.
    # Only a viol == 0 re-placement is accepted, so the pass
    # can only remove (d)/(e) violations, never add one.
    _by_key = {(f, t, d): (f, t, lb, d)
               for (f, t, lb, d) in edges}

    def _viol_full(key, lx, ly):
        _f, _t, label, _d = _by_key[key]
        eb = edge_label_box(lx, ly, label, m)
        ieb = inflate(eb)
        viol = 0
        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
            viol += 1
        for b in boxes.values():
            if boxes_overlap(ieb, b):
                viol += 1
        for (_cid, cx, cy, r) in cores:
            if box_circle(ieb, cx, cy, r):
                viol += 1
        for k2, (_cx, _cy, lx2, ly2) in out.items():
            if k2 == key:
                continue
            pb2 = inflate(edge_label_box(
                lx2, ly2, _by_key[k2][2], m))
            if boxes_overlap(ieb, pb2):
                viol += 1
        return viol

    def _ext_candidates(key):
        frm, to, label, dep_id = _by_key[key]
        p0, p1 = nodes_xy[frm], nodes_xy[to]
        c = routed[key]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        chord = math.hypot(dx, dy) or 1.0
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        bow = ((c[0] - mx) * (-dy / chord)
               + (c[1] - my) * (dx / chord))
        bow_sign = 1.0 if bow >= 0 else -1.0
        lw = label_width(label, m["w_edge"])
        ext = []
        offs = [0.0]
        for k in range(1, 26):
            offs += [10.0 * k, -10.0 * k]
        for i in range(49):
            t = 0.02 + 0.02 * i
            pt = bezier_point(p0, c, p1, t)
            tx = (2 * (1 - t) * (c[0] - p0[0])
                  + 2 * t * (p1[0] - c[0]))
            ty = (2 * (1 - t) * (c[1] - p0[1])
                  + 2 * t * (p1[1] - c[1]))
            tl = math.hypot(tx, ty) or 1.0
            qx, qy = -ty / tl, tx / tl
            if qx * (-dy / chord) + qy * (dx / chord) < 0:
                qx, qy = -qx, -qy
            for off in offs:
                o = off * bow_sign
                x, y = pt[0] + o * qx, pt[1] + o * qy
                pref = abs(t - 0.5) * 100 + abs(off)
                ext.append((pref, t, x, y))
                cx2 = max(lw / 2 + 1, min(w - lw / 2 - 1, x))
                cy2 = max(-m["edge_box"][0] + 1,
                          min(h - m["edge_box"][1] - 1, y))
                if cx2 != x or cy2 != y:
                    ext.append((pref + 0.5, t, cx2, cy2))
        ext.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
        return [(x, y) for (_p, _t, x, y) in ext]

    for _pass in range(3):
        _bad = [k for k in sorted(out)
                if _viol_full(k, out[k][2], out[k][3]) > 0]
        if not _bad:
            break
        _progress = False
        for key in _bad:
            if _viol_full(key, out[key][2], out[key][3]) == 0:
                continue
            for (lx, ly) in _ext_candidates(key):
                if _viol_full(key, lx, ly) == 0:
                    _c0 = out[key]
                    out[key] = (_c0[0], _c0[1], lx, ly)
                    _progress = True
                    break
        if not _progress:
            break
    return out


# ------------------------------------------------------ desktop layout
def _desktop_once(model, labels, depths, kinds, grow_pitch, grow_w):
    """One desktop layout pass. grow_pitch adds to the stack pitch
    (vertical growth, preferred); grow_w is a total width budget
    distributed into the column pitches."""
    m = METRICS["desktop"]
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    fields = [f for f in FIELD_ORDER
              if any(t["field"] == f for t in model["theorems"])]
    extra = sorted({t["field"] for t in model["theorems"]} - set(fields))
    fields = fields + extra
    # Within a depth group: fewer dependents first (prerequisite
    # theorems sit lower, nearer the deeper theorems that use
    # them), then narrower labels first (wide labels sit lower,
    # so curves from below exit past fewer wide boxes), then
    # model order.
    dependents = {t["legacy_id"]: 0 for t in model["theorems"]}
    _legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    for t in model["theorems"]:
        for p in t.get("prerequisites") or []:
            if p in _legacy:
                dependents[_legacy[p]] += 1

    def _width(nid):
        lab = labels[nid]
        return max(label_width(lab["title"], m["w_title"]),
                   label_width(lab["sub"], m["w_sub"]))

    by_field = {f: sorted(
        (t for t in model["theorems"] if t["field"] == f),
        key=lambda t: (depths[t["legacy_id"]],
                       dependents[t["legacy_id"]],
                       _width(t["legacy_id"]),
                       order[t["legacy_id"]]))
        for f in fields}

    def combined_w(nid):
        lab = labels[nid]
        return max(label_width(lab["title"], m["w_title"]),
                   label_width(lab["sub"], m["w_sub"]))

    # --- column centres by the phase-stagger packing rule.
    # x lean per theorem (computed first: the same-phase pitch
    # constraint budgets the actual lean pair). Lean grows with
    # depth, same-depth stack position and dependent count, so
    # prerequisite theorems sit right, nearer the columns their
    # dependents' curves travel through.
    lean = {}
    for f in fields:
        seen_depth = {}
        for t in by_field[f]:
            d = depths[t["legacy_id"]]
            k = seen_depth.get(d, 0)
            seen_depth[d] = k + 1
            off = (round((_width(t["legacy_id"]) - 150) / 3)
                   + (d - 1) * D_DEPTH_X_STEP
                   + dependents[t["legacy_id"]] * D_DEPENDENT_X_STEP
                   + k * D_STACK_X_STEP)
            lean[t["legacy_id"]] = max(D_LEAN_MIN, min(D_LEAN_MAX, off))
    halfw = [max((combined_w(t["legacy_id"]) for t in by_field[f]),
                 default=0) / 2 for f in fields]
    lean_r = [max([lean[t["legacy_id"]] for t in by_field[f]] + [0])
              for f in fields]
    lean_l = [-min([lean[t["legacy_id"]] for t in by_field[f]] + [0])
              for f in fields]
    n = len(fields)
    col_x = {}
    if len(model["theorems"]) > 40 and n > 1:
        # Large graphs: pair adjacent field columns on shared
        # centres. Phase-stagger packing interleaves wide labels
        # so tightly that no straight vertical corridor exists,
        # and a single quadratic Bezier cannot weave through
        # ~17 alternating label gates on a long concept edge.
        # Pairing opens a straight corridor (>= 40 units) between
        # each pair of columns at the same total width.
        pairs = [fields[i:i + 2] for i in range(0, n, 2)]
        ext_l = []
        ext_r = []
        for pf in pairs:
            lefts = []
            rights = []
            for f in pf:
                for t in by_field[f]:
                    hw = combined_w(t["legacy_id"]) / 2
                    lefts.append(hw - lean[t["legacy_id"]])
                    rights.append(hw + lean[t["legacy_id"]])
            ext_l.append(max(lefts) if lefts else 0.0)
            ext_r.append(max(rights) if rights else 0.0)
        centres = [ext_l[0] + 4]
        for k in range(1, len(pairs)):
            centres.append(centres[-1] + ext_r[k - 1] + ext_l[k]
                           + MARGIN + 40)
        w = centres[-1] + ext_r[-1] + 4
        target_w = max(D_MIN_W, w + grow_w)
        if target_w > w:
            if len(pairs) > 1:
                add = (target_w - w) / (len(pairs) - 1)
                centres = [x + i * add
                           for i, x in enumerate(centres)]
            w = target_w
        for k, pf in enumerate(pairs):
            for f in pf:
                col_x[f] = centres[k]
    else:
        pitches = [D_PITCH_MIN] * max(n - 1, 0)
        for i in range(n - 2):
            need = (halfw[i] + halfw[i + 2] + MARGIN
                    + lean_r[i] + lean_l[i + 2])
            if pitches[i] + pitches[i + 1] < need:
                pitches[i + 1] += need - (pitches[i] + pitches[i + 1])
        w = (halfw[0] + 4 + sum(pitches) + halfw[-1] + 4) \
            if n else D_MIN_W
        target_w = max(D_MIN_W, w + grow_w)
        if n > 1 and target_w > w:
            add = (target_w - w) / (n - 1)
            pitches = [p + add for p in pitches]
            w = target_w
        cx = halfw[0] + 4 if n else 0
        for i, f in enumerate(fields):
            col_x[f] = cx
            if i < n - 1:
                cx += pitches[i]

    # --- concept band: order by neighbour centroid x, first-fit rows
    neighbours = {c["id"]: [] for c in model["concepts"]}
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    for d in model["dependencies"]:
        if d["to_kind"] == "concept" and d["from_kind"] == "theorem":
            neighbours[d["to_id"]].append(legacy[d["from_id"]])
    field_of = {t["legacy_id"]: t["field"] for t in model["theorems"]}

    # Desired concept x = median neighbour theorem x (robust to
    # outlier neighbours in far columns, unlike the mean).
    thm_x = {}
    for f in fields:
        for t in by_field[f]:
            hw = combined_w(t["legacy_id"]) / 2
            thm_x[t["legacy_id"]] = max(
                hw + MARGIN,
                min(w - hw - MARGIN, col_x[f] + lean[t["legacy_id"]]))

    def centroid(cid):
        ns = neighbours[cid]
        if not ns:
            return w / 2
        xs = sorted(thm_x[n] for n in ns)
        mid = len(xs) // 2
        return xs[mid] if len(xs) % 2 else (xs[mid - 1] + xs[mid]) / 2

    c_order = {c["id"]: i for i, c in enumerate(model["concepts"])}
    deg = {cid: len(ns) for cid, ns in neighbours.items()}
    # Order by neighbour centroid; ties by degree (the most-used
    # concept gets first claim on the shared centroid), then model
    # order. Rows are first-fit by width in that order.
    concepts = sorted(model["concepts"],
                      key=lambda c: (centroid(c["id"]), -deg[c["id"]],
                                     c_order[c["id"]]))
    # Row assignment: first-fit by width AND by desired-x
    # feasibility — a concept whose centroid is already claimed
    # by an earlier concept in the row (provisional displacement
    # > 110) starts a new row instead of drifting across columns
    # (c-prime under c-div's centroid goes to row 2, above the
    # Number theory column it serves).
    rows = []
    row_w = []
    row_last = []  # (provisional x, halfw) of last concept per row
    for c in concepts:
        cw = combined_w(c["id"])
        hw = cw / 2
        want = max(D_SIDE_MARGIN + hw,
                   min(w - D_SIDE_MARGIN - hw, centroid(c["id"])))
        placed = False
        for i in range(len(rows)):
            if row_w[i] + D_BAND_GAP + cw > w - 2 * D_SIDE_MARGIN:
                continue
            lx, lhw = row_last[i]
            prov = max(want, lx + lhw + D_BAND_GAP + hw)
            if prov - want > 110:
                continue
            rows[i].append(c)
            row_w[i] += D_BAND_GAP + cw
            row_last[i] = (prov, hw)
            placed = True
            break
        if not placed:
            rows.append([c])
            row_w.append(cw)
            row_last.append((want, hw))
    # Position each row minimising total displacement from the
    # neighbour centroids subject to gap constraints: L1 isotonic
    # regression (PAVA with block medians) on y_i = x_i - prefix_i,
    # where prefix_i is the minimum centre offset from the row's
    # first concept. A left-to-right sweep would push every later
    # concept right of its column (the Cycle 20 crossing source:
    # c-induct drifted 160 units right of the Algebra column).
    pos = {}
    for i, row in enumerate(rows):
        y = D_BAND_Y0 + i * D_BAND_PITCH
        halfws = [combined_w(c["id"]) / 2 for c in row]
        desired = [max(D_SIDE_MARGIN + hw,
                       min(w - D_SIDE_MARGIN - hw, centroid(c["id"])))
                   for c, hw in zip(row, halfws)]
        prefix = [0.0]
        for j in range(1, len(row)):
            prefix.append(prefix[-1] + halfws[j - 1] + D_BAND_GAP
                          + halfws[j])
        vals = [d - p for d, p in zip(desired, prefix)]
        # PAVA: blocks of (median, count, start index)
        blocks = []
        for j, v in enumerate(vals):
            blocks.append([v, 1, j, [v]])
            while len(blocks) >= 2 and blocks[-2][0] > blocks[-1][0]:
                b = blocks.pop()
                a = blocks.pop()
                merged = sorted(a[3] + b[3])
                med = merged[len(merged) // 2] if len(merged) % 2                     else (merged[len(merged) // 2 - 1]
                          + merged[len(merged) // 2]) / 2
                blocks.append([med, a[1] + b[1], a[2], merged])
        ys = [0.0] * len(row)
        for med, cnt, start, _vals in blocks:
            for j in range(start, start + cnt):
                ys[j] = med
        xs = [ys[j] + prefix[j] for j in range(len(row))]
        # Shift the whole row into the stage bounds (gaps preserved).
        lo = D_SIDE_MARGIN + halfws[0] - xs[0]
        hi = (w - D_SIDE_MARGIN - halfws[-1]) - xs[-1]
        shift = lo if lo > 0 else (hi if hi < 0 else 0.0)
        for c, x in zip(row, xs):
            pos[c["id"]] = (x + shift, y)
    band_bottom = (D_BAND_Y0 + (len(rows) - 1) * D_BAND_PITCH
                   + m["cpt_box"][1]) if rows else D_BAND_Y0

    # --- theorem columns: sequential (depth, model order) stacks,
    # odd columns phase-offset. Depth rows are per-column ordered;
    # columns share horizontal bands via the phase stagger.
    pitch = D_STACK_PITCH + grow_pitch
    y0 = band_bottom + D_TOP_PAD
    max_y = y0
    for i, f in enumerate(fields):
        phase = D_PHASE if i % 2 == 1 else 0
        for j, t in enumerate(by_field[f]):
            hw = combined_w(t["legacy_id"]) / 2
            x = max(hw + MARGIN,
                    min(w - hw - MARGIN,
                        col_x[f] + lean[t["legacy_id"]]))
            y = y0 + phase + j * pitch
            pos[t["legacy_id"]] = (x, y)
            max_y = max(max_y, y)
    h = max(D_MIN_H, max_y + m["thm_box"][1] + D_BOTTOM_MARGIN)

    pos = _resolve_collisions(pos, kinds, labels, m, w, h)
    edges = model_edges(model, narrow=False)
    placed = place_edge_labels(edges, pos, kinds, labels, m, w, h)
    return _emit(pos, kinds, edges, placed, w, h, "desktop")


def _resolve_collisions(pos, kinds, labels, m, w, h):
    """Deterministic nudge-apart: fixed sorted order, y-first moves,
    fixed pass cap. Only moves a node when its combined label box
    (inflated) overlaps another's or hits a foreign core."""
    pos = dict(pos)
    ids = sorted(pos)
    for _pass in range(300):
        moved = False
        boxes = {nid: combined_box(nid, pos[nid][0], pos[nid][1],
                                   kinds[nid], labels, m)
                 for nid in ids}
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                ba, bb = boxes[a], boxes[b]
                if boxes_overlap(inflate(ba), bb):
                    # move b down just past a's box (or up if no room)
                    need = (ba[3] + MARGIN) - bb[1]
                    _move(pos, b, 0, need, kinds, m, w, h)
                    boxes[b] = combined_box(b, pos[b][0], pos[b][1],
                                            kinds[b], labels, m)
                    moved = True
        for nid in ids:
            box = inflate(combined_box(nid, pos[nid][0], pos[nid][1],
                                       kinds[nid], labels, m))
            for other in ids:
                if other == nid:
                    continue
                ox, oy = pos[other]
                if box_circle(box, ox, oy, m["core_r"][kinds[other]]):
                    # shift nid's owner down past the core
                    need = (oy + m["core_r"][kinds[other]] + MARGIN) - box[1]
                    _move(pos, nid, 0, max(need, 4.0), kinds, m, w, h)
                    box = inflate(combined_box(
                        nid, pos[nid][0], pos[nid][1], kinds[nid],
                        labels, m))
                    moved = True
        if not moved:
            break
    return pos


def _move(pos, nid, dx, dy, kinds, m, w, h):
    x, y = pos[nid]
    top, bottom = m["thm_box"] if kinds[nid] == "theorem" else m["cpt_box"]
    r = m["core_r"][kinds[nid]]
    y = y + dy
    if y + bottom > h or y - r < 0:
        y = y - 2 * dy  # bounce the other way
    y = max(r + 1, min(h - bottom - 1, y))
    x = max(r + 1, min(w - r - 1, x + dx))
    pos[nid] = (x, y)


# ------------------------------------------------------- narrow layout
def _narrow_once(model, labels, depths, kinds):
    m = METRICS["narrow"]
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    fields = [f for f in FIELD_ORDER
              if any(t["field"] == f for t in model["theorems"])]
    extra = sorted({t["field"] for t in model["theorems"]} - set(fields))
    fields = fields + extra
    # Assign whole fields to the shorter column (canonical field
    # order; ties -> column 0). Generalises narrow_layout.py's fixed
    # FIELD_COLUMN map while keeping its balance rule.
    counts = [0, 0]
    col_of_field = {}
    for f in fields:
        n = sum(1 for t in model["theorems"] if t["field"] == f)
        c = 0 if counts[0] <= counts[1] else 1
        col_of_field[f] = c
        counts[c] += n
    by_col = {0: [], 1: []}
    for t in model["theorems"]:
        by_col[col_of_field[t["field"]]].append(t)
    for c in (0, 1):
        by_col[c].sort(key=lambda t: (depths[t["legacy_id"]],
                                      order[t["legacy_id"]]))

    # Concepts: narrow_layout.py packing verbatim (ascending
    # neighbour degree, first-fit by max(label, sub) width).
    deg = {c["id"]: 0 for c in model["concepts"]}
    for d in model["dependencies"]:
        if d["to_kind"] == "concept":
            deg[d["to_id"]] += 1
    c_order = {c["id"]: i for i, c in enumerate(model["concepts"])}
    concepts = sorted(model["concepts"],
                      key=lambda c: (deg[c["id"]], c_order[c["id"]]))
    half_w = {}
    for c in concepts:
        lab = labels[c["id"]]
        half_w[c["id"]] = max(label_width(lab["title"], m["w_title"]),
                              label_width(lab["sub"], m["w_sub"])) / 2
    rows = []
    row_w = []
    for c in concepts:
        cw = 2 * half_w[c["id"]]
        placed = False
        for i in range(len(rows)):
            if row_w[i] + N_BAND_GAP + cw <= N_W - 2 * N_BAND_MARGIN:
                rows[i].append(c)
                row_w[i] += N_BAND_GAP + cw
                placed = True
                break
        if not placed:
            rows.append([c])
            row_w.append(cw)
    pos = {}
    for i, row in enumerate(rows):
        y = N_BAND_Y0 + i * N_BAND_PITCH
        cursor = N_BAND_MARGIN
        xs = {}
        for c in row:
            xs[c["id"]] = cursor + half_w[c["id"]]
            cursor += 2 * half_w[c["id"]] + N_BAND_GAP
        shift = (N_W - (cursor - N_BAND_GAP) - N_BAND_MARGIN) / 2
        for c in row:
            pos[c["id"]] = (xs[c["id"]] + shift, y)
    band_last_y = N_BAND_Y0 + (len(rows) - 1) * N_BAND_PITCH if rows else 0
    y0 = band_last_y + N_THEOREM_CLEARANCE
    max_y = y0
    for c in (0, 1):
        for i, t in enumerate(by_col[c]):
            y = y0 + i * N_ROW_PITCH + (N_STAGGER if c == 1 else 0)
            pos[t["legacy_id"]] = (N_COL_X[c], y)
            max_y = max(max_y, y)
    h = max_y + m["thm_box"][1] + N_BOTTOM_MARGIN
    # A title wider than its column allowance would put the
    # label box outside the stage (Cycle 24 Inc 3: the
    # prime-reciprocals title at x=175 starts at -1.75).
    # Nudge x so every label box stays inside [0, N_W].
    for nid in list(pos):
        _x, _y = pos[nid]
        _b = combined_box(nid, _x, _y, kinds[nid], labels, m)
        _dx = 0.0
        if _b[0] < 0:
            _dx = -_b[0]
        elif _b[2] > N_W:
            _dx = N_W - _b[2]
        if _dx:
            pos[nid] = (_x + _dx, _y)
    edges = model_edges(model, narrow=True)
    placed = place_edge_labels(edges, pos, kinds, labels, m, N_W, h)
    return _emit(pos, kinds, edges, placed, N_W, h, "narrow")


def _emit(pos, kinds, edges, placed, w, h, which):
    m = METRICS[which]
    nodes = {}
    for nid in sorted(pos):
        nodes[nid] = {"x": round(pos[nid][0], 2),
                      "y": round(pos[nid][1], 2),
                      "kind": kinds[nid]}
    out_edges = []
    for (frm, to, label, dep_id) in edges:
        cx, cy, lx, ly = placed[(frm, to, dep_id)]
        out_edges.append({"from": frm, "to": to,
                          "cx": round(cx, 2), "cy": round(cy, 2),
                          "label_x": round(lx, 2),
                          "label_y": round(ly, 2),
                          "label": label})
    return {"w": round(w, 2), "h": round(h, 2), "nodes": nodes,
            "edges": out_edges,
            "fonts": {"title": m["font_title"], "sub": m["font_sub"],
                      "edge": m["font_edge"]},
            "core_r": dict(m["core_r"])}


# ------------------------------------------------------------ verify
def verify_geometry(layout, labels):
    """Recompute checks (a)-(f) from an emitted layout dict.
    `labels` is the resolved labels dict (layout node ids).
    Returns {"hard": int, "counts": {...}, "worst": {...},
    "soft": {...}}."""
    which = "narrow" if layout["w"] == N_W and "fonts" in layout \
        and layout["fonts"]["title"] == METRICS["narrow"]["font_title"] \
        else "desktop"
    m = METRICS[which]
    w, h = layout["w"], layout["h"]
    nodes = layout["nodes"]
    boxes = {nid: combined_box(nid, n["x"], n["y"], n["kind"],
                               labels, m)
             for nid, n in nodes.items()}
    cores = [(nid, n["x"], n["y"], m["core_r"][n["kind"]])
             for nid, n in sorted(nodes.items())]
    counts = {"a_outside": 0, "b_overlap": 0, "c_core": 0,
              "d_edge_label": 0, "e_edge_overlap": 0,
              "f_curve_crossings": 0}
    worst = {k: [] for k in counts}

    def note(key, msg):
        counts[key] += 1
        if len(worst[key]) < 5:
            worst[key].append(msg)

    for nid in sorted(boxes):
        b = boxes[nid]
        if b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > h:
            note("a_outside", f"{nid} box {b} outside {w}x{h}")
    ids = sorted(boxes)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if boxes_overlap(inflate(boxes[a]), boxes[b]):
                note("b_overlap", f"{a} vs {b}")
    for nid in ids:
        ib = inflate(boxes[nid])
        for (cid, cx, cy, r) in cores:
            if cid != nid and box_circle(ib, cx, cy, r):
                note("c_core", f"{nid} label on core {cid}")
    eboxes = []
    for e in layout["edges"]:
        eb = edge_label_box(e["label_x"], e["label_y"], e["label"], m)
        eboxes.append((e, eb))
        ieb = inflate(eb)
        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
            note("d_edge_label",
                 f"{e['from']}->{e['to']} {e['label']!r} outside")
        for nid in ids:
            if boxes_overlap(ieb, boxes[nid]):
                note("d_edge_label",
                     f"{e['from']}->{e['to']} {e['label']!r} on {nid}")
        for (cid, cx, cy, r) in cores:
            if box_circle(ieb, cx, cy, r):
                note("d_edge_label",
                     f"{e['from']}->{e['to']} {e['label']!r} on core {cid}")
    for i in range(len(eboxes)):
        for j in range(i + 1, len(eboxes)):
            ei, bi = eboxes[i]
            ej, bj = eboxes[j]
            if boxes_overlap(inflate(bi), bj):
                note("e_edge_overlap",
                     f"{ei['from']}->{ei['to']} vs {ej['from']}->{ej['to']}")
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    inflated_eboxes = [(oe, inflate(ob)) for (oe, ob) in eboxes]
    f_segments = 0
    soft_label_cross = 0
    soft_core_touch = 0
    for e in layout["edges"]:
        p0 = (nodes[e["from"]]["x"], nodes[e["from"]]["y"])
        p1 = (nodes[e["to"]]["x"], nodes[e["to"]]["y"])
        c = (e["cx"], e["cy"])
        # Sample the curve once (25 points -> 24 segments); the
        # segment bounding boxes are exact prefilters for the
        # Liang-Barsky test in seg_hits_box.
        segs = []
        for (a, b) in bezier_segments(p0, c, p1):
            segs.append((a, b,
                         a[0] if a[0] < b[0] else b[0],
                         a[1] if a[1] < b[1] else b[1],
                         b[0] if a[0] < b[0] else a[0],
                         b[1] if a[1] < b[1] else a[1]))
        ux0 = min(s[2] for s in segs)
        uy0 = min(s[3] for s in segs)
        ux1 = max(s[4] for s in segs)
        uy1 = max(s[5] for s in segs)

        def _hits(box):
            hits = 0
            for (a, b, sx0, sy0, sx1, sy1) in segs:
                if sx1 < box[0] or sx0 > box[2] \
                        or sy1 < box[1] or sy0 > box[3]:
                    continue
                if seg_hits_box(a[0], a[1], b[0], b[1], box):
                    hits += 1
            return hits

        pairs = 0
        for nid in ids:
            if nid in (e["from"], e["to"]):
                continue
            box = inflated[nid]
            if box[2] < ux0 or box[0] > ux1 \
                    or box[3] < uy0 or box[1] > uy1:
                continue
            hits = _hits(box)
            if hits:
                pairs += 1
                f_segments += hits
        if pairs:
            counts["f_curve_crossings"] += pairs
            if len(worst["f_curve_crossings"]) < 5:
                worst["f_curve_crossings"].append(
                    f"{e['from']}->{e['to']} crosses {pairs} label box(es)")
        # soft: this curve vs other edges' label boxes / foreign cores
        for (oe, iob) in inflated_eboxes:
            if oe is e:
                continue
            if iob[2] < ux0 or iob[0] > ux1 \
                    or iob[3] < uy0 or iob[1] > uy1:
                continue
            if _hits(iob):
                soft_label_cross += 1
        for (cid, cx, cy, r) in cores:
            if cid in (e["from"], e["to"]):
                continue
            if cx + r < ux0 or cx - r > ux1 \
                    or cy + r < uy0 or cy - r > uy1:
                continue
            if any(_seg_circle_dist(a, b, cx, cy) < r
                   for (a, b, _x0, _y0, _x1, _y1) in segs):
                soft_core_touch += 1
    hard = sum(counts.values())
    return {"hard": hard, "counts": counts, "worst": worst,
            "soft": {"f_segments": f_segments,
                     "curve_vs_edge_label": soft_label_cross,
                     "curve_vs_core": soft_core_touch},
            "stage": {"w": w, "h": h}}


def _seg_circle_dist(a, b, cx, cy):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == 0 and dy == 0:
        return math.hypot(cx - a[0], cy - a[1])
    t = max(0.0, min(1.0, ((cx - a[0]) * dx + (cy - a[1]) * dy)
                     / (dx * dx + dy * dy)))
    return math.hypot(cx - (a[0] + t * dx), cy - (a[1] + t * dy))


# --------------------------------------------------------------- top
def _route_all(pos, kinds, edges, labels, m):
    """Route every edge once; return (routed, inflated boxes)."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in pos.items()}
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    routed = {}
    for (frm, to, label, dep_id) in edges:
        routed[(frm, to, dep_id)] = route_edge(
            pos[frm], pos[to], pos, {frm, to}, inflated)
    return routed, inflated


def _pairs_for(pos, routed, inflated, edges):
    """Crossing pairs + blocker detail from pre-routed curves.
    Single pass per edge: segments computed once, blockers
    collected directly (the descent's hot loop)."""
    total = 0
    detail = []
    for (frm, to, label, dep_id) in edges:
        c = routed[(frm, to, dep_id)]
        p0, p1 = pos[frm], pos[to]
        pts = [bezier_point(p0, c, p1, i / 24) for i in range(25)]
        minx = min(p0[0], c[0], p1[0])
        maxx = max(p0[0], c[0], p1[0])
        miny = min(p0[1], c[1], p1[1])
        maxy = max(p0[1], c[1], p1[1])
        for nid in sorted(inflated):
            if nid in (frm, to):
                continue
            bx0, by0, bx1, by1 = inflated[nid]
            if bx1 < minx or bx0 > maxx or by1 < miny or by0 > maxy:
                continue
            hit = False
            for i in range(24):
                if seg_hits_box(pts[i][0], pts[i][1],
                                pts[i + 1][0], pts[i + 1][1],
                                inflated[nid]):
                    hit = True
                    break
            if hit:
                total += 1
                detail.append((frm, to, dep_id, nid))
    return total, detail


def _edge_blockers(p0, c, p1, foreign):
    """Sorted node ids whose inflated label box the curve crosses
    (the per-edge detail behind _pairs_for)."""
    pts = [bezier_point(p0, c, p1, i / 24) for i in range(25)]
    minx = min(p0[0], c[0], p1[0])
    maxx = max(p0[0], c[0], p1[0])
    miny = min(p0[1], c[1], p1[1])
    maxy = max(p0[1], c[1], p1[1])
    out = []
    for nid in sorted(foreign):
        box = foreign[nid]
        if box[2] < minx or box[0] > maxx \
                or box[3] < miny or box[1] > maxy:
            continue
        for i in range(24):
            if seg_hits_box(pts[i][0], pts[i][1],
                            pts[i + 1][0], pts[i + 1][1], box):
                out.append(nid)
                break
    return out


def _descent(pos, kinds, edges, labels, m, w, h=None, max_iter=96,
             shifts=(-180, -140, -96, -64, -48, -32, -20, -12,
                     12, 20, 32, 48, 64, 96, 140, 180),
             yshifts=(0, -64, -48, -32, 32, 48, 64, -16, 16),
             pair_moves=True, route_budget=None):
    """Deterministic node-shift descent (Cycle 20 coordinator):
    while curves cross label boxes, shift a blocking node or a
    crossing edge's endpoint horizontally (then vertically) to
    open a channel — the automated form of Cycle 19's
    hand-tuned placement. Only strictly-improving,
    violation-free moves are kept. Incremental: a trial move
    re-routes only edges incident to the moved node or whose
    curve passes near it."""
    pos = dict(pos)
    routed, inflated = _route_all(pos, kinds, edges, labels, m)
    best_pairs, detail = _pairs_for(pos, routed, inflated, edges)
    route_calls = 0
    exhausted = False
    for _it in range(max_iter):
        if best_pairs == 0 or exhausted:
            break
        mover_set = ({d[3] for d in detail}
                     | {d[0] for d in detail}
                     | {d[1] for d in detail})
        if len(edges) > 60:
            # Large graphs: try the most-blocking nodes first
            # (deterministic tie-break by node id).
            block_count = {}
            for d in detail:
                block_count[d[3]] = block_count.get(d[3], 0) + 1
            movers = sorted(mover_set,
                            key=lambda nid: (-block_count.get(nid, 0),
                                             nid))
        else:
            movers = sorted(mover_set)
        # Per-edge crossing contributions, for incremental trial
        # scoring: a trial move only re-scores edges incident to
        # the moved node, edges it currently blocks, and edges
        # whose curve passes near its old or new label box.
        contrib = {}
        blockers = {}
        for (frm, to, _label, dep_id) in edges:
            contrib[(frm, to, dep_id)] = 0
            blockers[(frm, to, dep_id)] = []
        for d in detail:
            key = (d[0], d[1], d[2])
            contrib[key] += 1
            blockers[key].append(d[3])
        improved = False
        for nid in movers:
            x, y = pos[nid]
            r = m["core_r"][kinds[nid]]
            for dy in yshifts:
                for dx in shifts:
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    b = combined_box(nid, nx, ny, kinds[nid],
                                     labels, m)
                    if b[0] < 0 or b[2] > w or b[1] < 0:
                        continue
                    if h is not None and b[3] > h:
                        continue
                    if nx < r or nx > w - r or ny < r:
                        continue
                    if h is not None and ny > h - r:
                        continue
                    trial = dict(pos)
                    trial[nid] = (nx, ny)
                    if _label_violations(trial, kinds, labels, m,
                                         nid):
                        continue
                    # Incremental trial scoring. Only affected
                    # edges are re-scored: incident edges (scored
                    # with the new endpoint + old control first),
                    # edges whose curve passes near the moved
                    # node's old/new label box, and crossing
                    # edges whose channel x-range contains the
                    # moved box. An old control that is already
                    # clean under the trial positions stays;
                    # crossing affected edges are re-routed.
                    t_inflated = dict(inflated)
                    t_inflated[nid] = inflate(b)
                    old_box = inflated[nid]
                    new_box = t_inflated[nid]
                    affected = []
                    for (frm, to, _label, dep_id) in edges:
                        key = (frm, to, dep_id)
                        if frm == nid or to == nid:
                            affected.append(key)
                            continue
                        if nid in blockers[key]:
                            affected.append(key)
                            continue
                        c0 = routed[key]
                        q0, q1 = pos[frm], pos[to]
                        near_box = (
                            min(q0[0], c0[0], q1[0]) - 60,
                            min(q0[1], c0[1], q1[1]) - 60,
                            max(q0[0], c0[0], q1[0]) + 60,
                            max(q0[1], c0[1], q1[1]) + 60)
                        if boxes_overlap(old_box, near_box) \
                                or boxes_overlap(new_box, near_box):
                            affected.append(key)
                    trial_routed = {}
                    trial_blockers = {}
                    delta = 0
                    for key in affected:
                        frm, to, dep_id = key
                        foreign = {n2: bb for n2, bb
                                   in t_inflated.items()
                                   if n2 not in (frm, to)}
                        # Score with the old control first (exact
                        # for the moved box's effect). Re-route
                        # only incident edges and edges the moved
                        # node blocks under the trial positions;
                        # keep whichever control crosses less.
                        bl = _edge_blockers(trial[frm], routed[key],
                                            trial[to], foreign)
                        nc = routed[key]
                        # Small graphs re-route every crossing
                        # affected edge with the full search (the
                        # narrow 13-theorem descent needs the
                        # dense/hill-climb stages to thread its
                        # two crossings). Large graphs re-route
                        # only incident/blocked edges, trial
                        # effort, under the route budget.
                        if bl and (len(edges) <= 60
                                   or frm == nid or to == nid
                                   or nid in bl):
                            if route_budget is not None \
                                    and route_calls >= route_budget:
                                exhausted = True
                                break
                            route_calls += 1
                            rc = route_edge(trial[frm], trial[to],
                                            trial, {frm, to},
                                            t_inflated,
                                            trial=len(edges) > 60,
                                            max_pairs=len(bl) - 1)
                            bl_new = _edge_blockers(
                                trial[frm], rc, trial[to], foreign)
                            if len(bl_new) < len(bl):
                                nc, bl = rc, bl_new
                        trial_routed[key] = nc
                        trial_blockers[key] = bl
                        delta += len(bl) - contrib[key]
                    if exhausted:
                        break
                    pairs = best_pairs + delta
                    if pairs < best_pairs:
                        pos = trial
                        for key in affected:
                            routed[key] = trial_routed[key]
                            blockers[key] = trial_blockers[key]
                            contrib[key] = len(trial_blockers[key])
                        inflated = t_inflated
                        best_pairs = pairs
                        detail = [(frm, to, dep_id, blk)
                                  for (frm, to, _l, dep_id) in edges
                                  for blk in blockers[(frm, to,
                                                       dep_id)]]
                        improved = True
                        break
                if improved or exhausted:
                    break
            if improved or exhausted:
                break
        if not improved or exhausted:
            break
    # Pair-move lookahead: single moves stall when clearing one
    # crossing needs two nodes to move together. Try shifting
    # (blocker, endpoint) pairs for each remaining crossing.
    if pair_moves and not exhausted and best_pairs > 0:
        for _round in range(12):
            if best_pairs == 0:
                break
            moved = False
            for (frm, to, _dep, blocker) in detail:
                for n1, n2 in ((blocker, frm), (blocker, to),
                               (frm, to)):
                    for dx1 in (-64, -40, -20, 20, 40, 64):
                        for dx2 in (-64, -40, -20, 20, 40, 64):
                            trial = dict(pos)
                            ok = True
                            for nid, dx in ((n1, dx1), (n2, dx2)):
                                x, y = trial[nid]
                                nx = x + dx
                                b = combined_box(nid, nx, y,
                                                 kinds[nid],
                                                 labels, m)
                                r = m["core_r"][kinds[nid]]
                                if b[0] < 0 or b[2] > w or b[1] < 0:
                                    ok = False
                                    break
                                if h is not None and b[3] > h:
                                    ok = False
                                    break
                                if nx < r or nx > w - r or y < r:
                                    ok = False
                                    break
                                if h is not None and y > h - r:
                                    ok = False
                                    break
                                trial[nid] = (nx, y)
                            if not ok:
                                continue
                            if _label_violations(trial, kinds,
                                                 labels, m, n1):
                                continue
                            if _label_violations(trial, kinds,
                                                 labels, m, n2):
                                continue
                            # Incremental pair scoring (Cycle 20
                            # coordinator): re-score only edges
                            # incident to either moved node,
                            # blocked by either, or passing near
                            # either old/new label box — the
                            # single-move discipline extended to
                            # two movers. Final geometry is
                            # verified exactly on emit, so the
                            # search approximation cannot ship a
                            # crossing silently.
                            t_inflated = dict(inflated)
                            for nid in (n1, n2):
                                t_inflated[nid] = inflate(
                                    combined_box(
                                        nid, trial[nid][0],
                                        trial[nid][1], kinds[nid],
                                        labels, m))
                            contrib = {}
                            blockers = {}
                            for (f2, t2, _l2, d2) in edges:
                                contrib[(f2, t2, d2)] = 0
                                blockers[(f2, t2, d2)] = []
                            for d in detail:
                                contrib[(d[0], d[1], d[2])] += 1
                                blockers[(d[0], d[1], d[2])].append(
                                    d[3])
                            affected = []
                            for (f2, t2, _l2, d2) in edges:
                                key = (f2, t2, d2)
                                if f2 in (n1, n2) or t2 in (n1, n2) \
                                        or n1 in blockers[key] \
                                        or n2 in blockers[key]:
                                    affected.append(key)
                                    continue
                                c0 = routed[key]
                                q0, q1 = pos[f2], pos[t2]
                                near_box = (
                                    min(q0[0], c0[0], q1[0]) - 60,
                                    min(q0[1], c0[1], q1[1]) - 60,
                                    max(q0[0], c0[0], q1[0]) + 60,
                                    max(q0[1], c0[1], q1[1]) + 60)
                                if any(
                                        boxes_overlap(
                                            inflated[nid], near_box)
                                        or boxes_overlap(
                                            t_inflated[nid],
                                            near_box)
                                        for nid in (n1, n2)):
                                    affected.append(key)
                            trial_routed = {}
                            trial_blockers = {}
                            delta = 0
                            for key in affected:
                                f2, t2, d2 = key
                                foreign = {n3: bb for n3, bb
                                           in t_inflated.items()
                                           if n3 not in (f2, t2)}
                                bl = _edge_blockers(
                                    trial[f2], routed[key],
                                    trial[t2], foreign)
                                nc = routed[key]
                                if bl and (len(edges) <= 60
                                           or f2 in (n1, n2)
                                           or t2 in (n1, n2)
                                           or n1 in bl
                                           or n2 in bl):
                                    if route_budget is not None \
                                            and route_calls \
                                            >= route_budget:
                                        exhausted = True
                                        break
                                    route_calls += 1
                                    rc = route_edge(
                                        trial[f2], trial[t2],
                                        trial, {f2, t2},
                                        t_inflated,
                                        trial=len(edges) > 60,
                                        max_pairs=len(bl) - 1)
                                    bl_new = _edge_blockers(
                                        trial[f2], rc, trial[t2],
                                        foreign)
                                    if len(bl_new) < len(bl):
                                        nc, bl = rc, bl_new
                                trial_routed[key] = nc
                                trial_blockers[key] = bl
                                delta += len(bl) - contrib[key]
                            if exhausted:
                                break
                            pairs = best_pairs + delta
                            if pairs < best_pairs:
                                pos = trial
                                for key in affected:
                                    routed[key] = trial_routed[key]
                                    blockers[key] = \
                                        trial_blockers[key]
                                inflated = t_inflated
                                best_pairs = pairs
                                detail = [(f2, t2, d2, blk)
                                          for (f2, t2, _l2, d2)
                                          in edges
                                          for blk in blockers[
                                              (f2, t2, d2)]]
                                moved = True
                                break
                        if moved:
                            break
                    if moved:
                        break
                if moved:
                    break
            if not moved:
                break
    return pos


def _label_violations(pos, kinds, labels, m, moved):
    """True if moving `moved` created a label overlap or a
    label-on-core violation (verify checks (b)/(c) for it)."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in pos.items()}
    mb = inflate(boxes[moved])
    mx, my = pos[moved]
    mr = m["core_r"][kinds[moved]]
    for nid in sorted(boxes):
        if nid == moved:
            continue
        if boxes_overlap(mb, boxes[nid]):
            return True
        if boxes_overlap(inflate(boxes[nid]), boxes[moved]):
            return True
        cx, cy = pos[nid]
        if box_circle(mb, cx, cy, m["core_r"][kinds[nid]]):
            return True
        if box_circle(inflate(boxes[nid]), mx, my, mr):
            return True
    return False


# ------------------------------------------- serpentine candidate
# v45 (99 theorems): the classic field-column layout's long
# concept edges (mean order span ~37) cannot all be routed clear
# of foreign label boxes with one quadratic Bezier per edge
# (desktop f=107, narrow f=315). The serpentine candidate orders
# every node (theorems + concepts) by dependency adjacency --
# spectral ordering of the graph Laplacian (deterministic Jacobi
# eigensolver, stdlib only) refined by seeded simulated annealing
# on edge order-span -- then lays the order out row-major
# serpentine (desktop 3 columns at the 1150 cap, narrow 2
# staggered columns at 560), so graph neighbours sit in adjacent
# grid cells (mean span ~6-7) and concepts sit among their users
# instead of in a distant top band. Edges are then routed with
# the expanded control-point search below. Measured at 99
# theorems: hard == 0 both layouts, desktop 1150x6120 (classic
# 1027x12156), curve midpoints outside the stage 9/214 desktop
# and 73/214 narrow (classic 100/193). The classic pipeline
# remains the fallback whenever the candidate is not hard-clean,
# and repair=False (synthetic benchmarks) skips the candidate.

def _jacobi_eigen(matrix):
    """Eigenpairs of a symmetric matrix by cyclic Jacobi rotation.
    Deterministic: fixed sweep/rotation order, no randomness.
    Returns [(value, vector)] sorted by value."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    v = [[1.0 if i == j else 0.0 for j in range(n)]
         for i in range(n)]
    for _sweep in range(30):
        off = sum(a[p][q] ** 2 for p in range(n)
                  for q in range(p + 1, n))
        if off < 1e-18:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = a[p][q]
                if abs(apq) < 1e-14:
                    continue
                app, aqq = a[p][p], a[q][q]
                tau = (aqq - app) / (2 * apq)
                t = ((1.0 if tau >= 0 else -1.0)
                     / (abs(tau) + math.sqrt(1 + tau * tau)))
                c = 1 / math.sqrt(1 + t * t)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - s * akq
                    a[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - s * aqk
                    a[q][k] = s * apk + c * aqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - s * vkq
                    v[k][q] = s * vkp + c * vkq
    vals = [a[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: (round(vals[i], 9), i))
    return [(vals[i], [v[r][i] for r in range(n)]) for i in order]


def _anneal_order(order, edge_idx, incident, power, seed, iters):
    """Seeded simulated annealing on sum |span|**power over edges
    (swap + insertion moves, incremental delta scoring). Fixed
    seed and sorted affected-edge lists: byte-deterministic."""
    rng = random.Random(seed)
    n = len(order)
    order = list(order)
    pos = [0] * n
    for i, a in enumerate(order):
        pos[a] = i
    ecost = [abs(pos[a] - pos[b]) ** power for a, b in edge_idx]
    cur = sum(ecost)
    best, bestc = list(order), cur
    t0 = 8.0 if power < 2 else 60.0
    for it in range(iters):
        temp = t0 * (0.99997 ** it) + 0.05
        if rng.random() < 0.55:
            i, j = rng.randrange(n), rng.randrange(n)
            if i == j:
                continue
            a, b = order[i], order[j]
            aff = sorted(set(incident[a]) | set(incident[b]))
            old = sum(ecost[e] for e in aff)
            pos[a], pos[b] = j, i
            new = sum(abs(pos[edge_idx[e][0]]
                          - pos[edge_idx[e][1]]) ** power
                      for e in aff)
            delta = new - old
            if delta <= 0 or rng.random() < math.exp(-delta / temp):
                order[i], order[j] = b, a
                cur += delta
                for e in aff:
                    ecost[e] = abs(pos[edge_idx[e][0]]
                                   - pos[edge_idx[e][1]]) ** power
                if cur < bestc:
                    bestc, best = cur, list(order)
            else:
                pos[a], pos[b] = i, j
        else:
            i, j = rng.randrange(n), rng.randrange(n)
            if i == j:
                continue
            lo, hi = min(i, j), max(i, j)
            aff_set = set()
            for a in order[lo:hi + 1]:
                aff_set.update(incident[a])
            aff = sorted(aff_set)
            old = sum(ecost[e] for e in aff)
            neworder = order[:]
            a = neworder.pop(i)
            neworder.insert(j, a)
            for p in range(lo, hi + 1):
                pos[neworder[p]] = p
            new = sum(abs(pos[edge_idx[e][0]]
                          - pos[edge_idx[e][1]]) ** power
                      for e in aff)
            delta = new - old
            if delta <= 0 or rng.random() < math.exp(-delta / temp):
                order = neworder
                cur += delta
                for e in aff:
                    ecost[e] = abs(pos[edge_idx[e][0]]
                                   - pos[edge_idx[e][1]]) ** power
                if cur < bestc:
                    bestc, best = cur, list(order)
            else:
                for p in range(lo, hi + 1):
                    pos[order[p]] = p
    return best


def _serpentine_orderings(model, kinds):
    """Two candidate node orderings (span**1.5 and span**2
    anneals from the best spectral start)."""
    nodes = sorted(kinds)
    idx = {nid: i for i, nid in enumerate(nodes)}
    n = len(nodes)
    edges = model_edges(model, narrow=False)
    edge_idx = [(idx[f], idx[t]) for f, t, _l, _d in edges]
    incident = [[] for _ in range(n)]
    for ei, (a, b) in enumerate(edge_idx):
        incident[a].append(ei)
        incident[b].append(ei)
    lap = [[0.0] * n for _ in range(n)]
    deg = [0] * n
    for a, b in edge_idx:
        lap[a][b] -= 1
        lap[b][a] -= 1
        deg[a] += 1
        deg[b] += 1
    for i in range(n):
        lap[i][i] = deg[i]
    eig = _jacobi_eigen(lap)
    starts = []
    for k in range(1, min(7, n)):
        vec = eig[k][1]
        starts.append(sorted(range(n),
                             key=lambda i: (vec[i], nodes[i])))
        starts.append(sorted(range(n),
                             key=lambda i: (-vec[i], nodes[i])))

    def _cost(order):
        pos = [0] * n
        for i, a in enumerate(order):
            pos[a] = i
        return sum(abs(pos[a] - pos[b]) ** 1.5
                   for a, b in edge_idx)

    starts.sort(key=_cost)
    iters = 300000 if n <= 130 else 150000
    out = []
    for power, seed in ((1.5, 3000), (2.0, 4000)):
        best = _anneal_order(starts[0], edge_idx, incident,
                             power, seed, iters)
        out.append([nodes[i] for i in best])
    return out


def _route_edge_expanded(p0, p1, pos, incident, inflated, w, h,
                         bound=1800, safety=1.5):
    """Expanded deterministic control-point search: dense (s, off)
    grid, absolute channel/rail candidates beside label boxes and
    at band-gap heights, then multi-seed hill climbing. Score is
    (crossing pairs, crossing segments, preference) against boxes
    inflated by an extra `safety` units, so 2-decimal rounding of
    the shipped control cannot flip a grazing curve into a
    crossing. Preference penalises control points (and curve
    midpoints) outside the stage, so among clean routes the most
    contained wins. `bound` caps how far outside the stage a
    control point may lie."""
    foreign = sorted(
        (nid, (b[0] - safety, b[1] - safety,
               b[2] + safety, b[3] + safety))
        for nid, b in inflated.items() if nid not in incident)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy) or 1.0
    px, py = -dy / chord, dx / chord
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2

    def pref(c):
        ox = max(0.0, -c[0], c[0] - w)
        oy = max(0.0, -c[1], c[1] - h)
        mmx = (p0[0] + 2 * c[0] + p1[0]) / 4
        mmy = (p0[1] + 2 * c[1] + p1[1]) / 4
        mox = max(0.0, -mmx, mmx - w)
        moy = max(0.0, -mmy, mmy - h)
        return ((ox + oy) * 2.0 + (mox + moy) * 6.0
                + 0.02 * math.hypot(c[0] - mx, c[1] - my))

    cands = set()

    def add(c):
        if -bound <= c[0] <= w + bound \
                and -bound <= c[1] <= h + bound:
            cands.add((round(c[0], 2), round(c[1], 2)))

    add(route_edge(p0, p1, pos, incident, inflated))
    offs = [0, 10, -10, 20, -20, 35, -35, 55, -55, 85, -85,
            130, -130, 200, -200, 300, -300, 450, -450, 650,
            -650, 950, -950, 1400, -1400, 2000, -2000, 2800,
            -2800, 4000, -4000, 5600, -5600, 8000, -8000,
            11000, -11000]
    for si in range(25):
        s = 0.02 + 0.04 * si
        for off in offs:
            add((p0[0] + s * dx + off * px,
                 p0[1] + s * dy + off * py))
    gxs = {-12000, -9000, -6000, -4000, -2500, -1800, -1200,
           -800, -500, -300, -180, -100, -50, -20, 8, 20,
           w - 20, w - 8, w + 20, w + 50, w + 100, w + 180,
           w + 300, w + 500, w + 800, w + 1200, w + 1800,
           w + 2500, w + 4000, w + 6000, w + 9000, w + 12000}
    for _nid, b in foreign:
        if b[3] < min(p0[1], p1[1]) - 250 \
                or b[1] > max(p0[1], p1[1]) + 250:
            continue
        for gx in (b[0] - 8, b[2] + 8, b[0] - 18, b[2] + 18,
                   b[0] - 32, b[2] + 32):
            if -700 <= gx <= w + 700:
                gxs.add(round(gx, 1))
    gys = {p0[1], p1[1], my, (p0[1] + my) / 2, (p1[1] + my) / 2,
           p0[1] + dy * 0.25, p0[1] + dy * 0.75}
    bands = sorted({(round(b[1], 1), round(b[3], 1))
                    for _nid, b in foreign})
    gaps = []
    for i in range(len(bands) - 1):
        gy = (bands[i][1] + bands[i + 1][0]) / 2
        if min(p0[1], p1[1]) - 100 <= gy \
                <= max(p0[1], p1[1]) + 100:
            gaps.append(gy)
    gaps.sort(key=lambda gy: (abs(gy - my), gy))
    gys.update(gaps[:8])
    for gx in gxs:
        for gy in gys:
            add((gx, gy))
    for gy in (-12000, -9000, -6000, -4000, -2500, -1800, -1200,
               -800, -500, -300, -150, -60, h + 60, h + 150,
               h + 300, h + 500, h + 800, h + 1200, h + 1800,
               h + 2500, h + 4000, h + 6000, h + 9000, h + 12000):
        for gx in (p0[0], p1[0], mx):
            add((gx, gy))
    # Candidates in preference order: once a clean (0, 0) route is
    # found, no later candidate can beat it. The list is capped
    # by stratified sampling (nearest 450, an even stride through
    # the rest, farthest 60) so long classic-layout edges, which
    # stay unclean through most candidates, cannot make the
    # fallback repair run for many minutes per bound tier.
    ordered = sorted(cands, key=lambda c: (pref(c), c))
    cap = 900 if bound <= 3000 else 1800
    if len(ordered) > cap:
        n_head, n_tail = cap // 2, cap // 10
        head, tail = ordered[:n_head], ordered[-n_tail:]
        mid = ordered[n_head:-n_tail]
        stride = max(1, len(mid) // (cap - n_head - n_tail))
        ordered = head + mid[::stride] + tail
    best = None
    seeds = []
    for c in ordered:
        if best is not None and best[0] == 0 and best[1] == 0 \
                and pref(c) >= best[2]:
            break
        pairs, segs = curve_crossings(
            p0, c, p1, foreign,
            limit=best[0] if best else None,
            seg_limit=best[1] if best else None)
        cand = (pairs, segs, pref(c), c)
        if best is None or cand[:3] < best[:3]:
            best = cand
        if pairs <= best[0]:
            seeds.append(cand)
    seed_list = [best]
    for cand in sorted(seeds, key=lambda x: x[:3]):
        if all(math.hypot(cand[3][0] - s[3][0],
                          cand[3][1] - s[3][1]) > 250
               for s in seed_list):
            seed_list.append(cand)
        if len(seed_list) >= 4:
            break
    for seed in seed_list:
        cur = seed
        for step in (48, 24, 12, 6, 3, 1.5):
            improved = True
            rounds = 0
            while improved and rounds < 40:
                improved = False
                rounds += 1
                bc = cur[3]
                for ddx, ddy in (
                        (step, 0), (-step, 0), (0, step),
                        (0, -step), (step, step), (step, -step),
                        (-step, step), (-step, -step),
                        (step, step / 2), (step, -step / 2),
                        (-step, step / 2), (-step, -step / 2),
                        (step / 2, step), (step / 2, -step),
                        (-step / 2, step), (-step / 2, -step)):
                    c = (round(bc[0] + ddx, 2),
                         round(bc[1] + ddy, 2))
                    if not (-bound <= c[0] <= w + bound
                            and -bound <= c[1] <= h + bound):
                        continue
                    if cur[0] == 0 and cur[1] == 0 \
                            and pref(c) >= cur[2]:
                        continue
                    pairs, segs = curve_crossings(
                        p0, c, p1, foreign, limit=cur[0],
                        seg_limit=cur[1])
                    cand = (pairs, segs, pref(c), c)
                    if cand[:3] < cur[:3]:
                        cur = cand
                        improved = True
                        break
        if cur[:3] < best[:3]:
            best = cur
    return best[3]


def _layout_score(layout, labels):
    """(hard, max control excursion, curve midpoints outside,
    controls outside, soft crossings, height): lower is better.
    Hard cleanliness dominates; containment breaks ties."""
    rep = verify_geometry(layout, labels)
    w, h = layout["w"], layout["h"]
    nodes = layout["nodes"]
    mid_out = ctrl_out = 0
    max_out = 0.0
    for e in layout["edges"]:
        p0 = nodes[e["from"]]
        p1 = nodes[e["to"]]
        mmx = (p0["x"] + 2 * e["cx"] + p1["x"]) / 4
        mmy = (p0["y"] + 2 * e["cy"] + p1["y"]) / 4
        if not (0 <= mmx <= w and 0 <= mmy <= h):
            mid_out += 1
        if not (0 <= e["cx"] <= w and 0 <= e["cy"] <= h):
            ctrl_out += 1
        max_out = max(max_out, -e["cx"], e["cx"] - w,
                      -e["cy"], e["cy"] - h)
    return (rep["hard"], round(max_out, 1), mid_out, ctrl_out,
            rep["soft"]["curve_vs_edge_label"]
            + rep["soft"]["curve_vs_core"], h)


def _expanded_layout(pos, kinds, edges, labels, which, w, h,
                     bound):
    """Route every edge with the expanded search at `bound`,
    place edge labels on those curves, emit."""
    m = METRICS[which]
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in pos.items()}
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    routed = {}
    for (frm, to, _label, dep_id) in edges:
        routed[(frm, to, dep_id)] = _route_edge_expanded(
            pos[frm], pos[to], pos, {frm, to}, inflated, w, h,
            bound=bound)
    placed = place_edge_labels(edges, pos, kinds, labels, m, w, h,
                               routed=routed)
    return _emit(pos, kinds, edges, placed, w, h, which)


def _serpentine_layouts(model, labels, kinds):
    """Best serpentine layout per breakpoint over the candidate
    orderings, escalating the routing bound only while f > 0."""
    orderings = _serpentine_orderings(model, kinds)
    specs = {
        "desktop": (D_MAX_W, [195, 575, 955], 160, 0),
        "narrow": (N_W, [175, 385], 190, 95),
    }
    out = {}
    for which in ("desktop", "narrow"):
        w, cols, pitch, stagger = specs[which]
        m = METRICS[which]
        edges = model_edges(model, narrow=(which == "narrow"))
        best = None
        for order in orderings:
            pos = {}
            for i, nid in enumerate(order):
                r, c = divmod(i, len(cols))
                if r % 2 == 1:
                    c = len(cols) - 1 - c
                pos[nid] = (cols[c],
                            90 + r * pitch
                            + (stagger if c == 1 else 0))
            rows = (len(order) + len(cols) - 1) // len(cols)
            h = 90 + (rows - 1) * pitch + stagger + 110
            # Keep every label box inside the stage horizontally.
            for nid in list(pos):
                x, y = pos[nid]
                b = combined_box(nid, x, y, kinds[nid], labels, m)
                if b[0] < 2:
                    x += 2 - b[0]
                elif b[2] > w - 2:
                    x -= b[2] - (w - 2)
                pos[nid] = (x, y)
            pos = _resolve_collisions(pos, kinds, labels, m, w, h)
            # Collision nudges may push a label past the bottom;
            # grow the stage (height is free) rather than clip.
            h = max(h, max(
                combined_box(nid, xy[0], xy[1], kinds[nid],
                             labels, m)[3]
                for nid, xy in pos.items()) + 30)
            for bound in (1800, 3000):
                lay = _expanded_layout(pos, kinds, edges, labels,
                                       which, w, h, bound)
                score = _layout_score(lay, labels)
                if best is None or score < best[0]:
                    best = (score, lay)
                if score[0] == 0:
                    break
        out[which] = best[1]
    return out


def _expanded_repair(layout, which, model, labels, kinds):
    """Re-route an existing layout's positions with the expanded
    search; keep the best-scoring result (never worse than the
    input). One wide bound tier: the router's preference already
    penalises excursion, so a single bound=12000 pass finds
    near-most-contained clean routes without re-routing every
    edge at each escalating tier (measured minutes per tier on
    the classic long-edge layout)."""
    pos = {nid: (nd["x"], nd["y"])
           for nid, nd in layout["nodes"].items()}
    edges = model_edges(model, narrow=(which == "narrow"))
    best = (_layout_score(layout, labels), layout)
    if best[0][0] == 0:
        return layout
    lay = _expanded_layout(pos, kinds, edges, labels, which,
                           layout["w"], layout["h"], 12000)
    if _layout_score(lay, labels) < best[0]:
        best = (_layout_score(lay, labels), lay)
    return best[1]


def _compute_layout_classic(model, labels=None, repair=True):
    """Return {"desktop": {...}, "narrow": {...}} per the WS-D
    contract. Desktop grows deterministically until verify passes
    or the growth cap is hit (best result kept).
    repair=False skips the Cycle 23 targeted repair passes
    (synthetic benchmarks assert a-e only and report f;
    the shipped model always runs with repair=True)."""
    labels = resolve_labels(model, labels)
    depths = compute_depths(model)
    kinds = node_kinds(model)

    def _score(rep):
        # (a-e violations, hard total): never trade label/core
        # cleanliness for fewer curve crossings.
        return (rep["hard"] - rep["counts"]["f_curve_crossings"],
                rep["hard"])

    best = None
    starts = []
    # Growth: vertical first (stack pitch — height is free via
    # stage aspect), width rarely and capped by D_MAX_W so the
    # rendered title size stays >= 11px at an 804px stage.
    # Large models take coarser steps (each step re-routes every
    # edge); the descent pass does the fine work there.
    if len(model["theorems"]) > 40:
        steps = [(0, 0), (32, 0), (96, 20), (176, 80),
                 (272, 80), (384, 80)]  # v42: taller stacks
    else:
        steps = [(0, 0), (16, 0), (32, 0), (48, 0), (64, 0),
                 (80, 20), (96, 20), (112, 40), (128, 40),
                 (144, 60), (160, 60), (176, 80)]
    for (grow_pitch, grow_w) in steps:
        lay = _desktop_once(model, labels, depths, kinds,
                            grow_pitch, grow_w)
        rep = verify_geometry(lay, labels)
        if lay["w"] <= D_MAX_W and (
                best is None or _score(rep) < _score(best[1])):
            best = (lay, rep)
        if lay["w"] <= D_MAX_W:
            starts.append((_score(rep), lay))
        if rep["hard"] == 0 and lay["w"] <= D_MAX_W:
            break
    if best is None:
        # Packed width exceeded the legibility cap at every step
        # (very wide labels): keep the first step's layout rather
        # than failing; verify reports the true stage size.
        best = (lay, rep)
    desktop = best[0]
    # Multi-start node-shift descent (Cycle 20 coordinator):
    # greedy descent is path-dependent, so descend from the
    # best few grown layouts and keep the best result; grow
    # once more only if every start stalls above zero.
    edges = model_edges(model, narrow=False)
    m = METRICS["desktop"]
    starts.sort(key=lambda s: (s[0], s[1]["w"] * s[1]["h"]))
    _drep0 = verify_geometry(desktop, labels)
    _f0 = _drep0["hard"] - _score(_drep0)[0]
    if _drep0["hard"] == 0:
        starts = []  # growth already clean; descent cannot improve
    # Batch C: desktop descent enabled at current scale
    # (Batch C pack: f=34 vs cap 56 at 57; measured again at 63).
    # Cycle 23: threshold raised 60 -> 90 edges (32
    # theorems / 75 edges still descends cleanly with the
    # full multi-start budget; the 100-theorem deep-stack
    # measurement that motivated 60 does not apply here).
    large = len(edges) > 90
    descent_kw = ({"max_iter": 192, "pair_moves": True,
                   "route_budget": 24000} if large else
                  {"max_iter": 96, "pair_moves": True,
                   "route_budget": None})
    seen_pos = set()
    for _score0, start in starts[:2]:
        sig = tuple(sorted((nid, n["x"], n["y"])
                           for nid, n in start["nodes"].items()))
        if sig in seen_pos:
            continue
        seen_pos.add(sig)
        pos = {nid: (n["x"], n["y"])
               for nid, n in start["nodes"].items()}
        pos = _descent(pos, kinds, edges, labels, m, start["w"],
                       start["h"], **descent_kw)
        placed = place_edge_labels(edges, pos, kinds, labels, m,
                                   start["w"], start["h"])
        cand = _emit(pos, kinds, edges, placed, start["w"],
                     start["h"], "desktop")
        crep = verify_geometry(cand, labels)
        drep = verify_geometry(desktop, labels)
        if _score(crep) < _score(drep):
            desktop = cand
        if crep["hard"] == 0:
            break
    desktop_rep = verify_geometry(desktop, labels)
    # Large graphs: the extra growth step only helps label
    # (a-e) violations; with a-e clean it just lengthens curves.
    if desktop_rep["hard"] > 0 and (
            not large or _score(desktop_rep)[0] > 0):
        grown = _desktop_once(model, labels, depths, kinds,
                              216, 100)
        if grown["w"] <= D_MAX_W:
            pos = {nid: (n["x"], n["y"])
                   for nid, n in grown["nodes"].items()}
            pos = _descent(pos, kinds, edges, labels, m,
                           grown["w"], grown["h"], **descent_kw)
            placed = place_edge_labels(edges, pos, kinds, labels,
                                       m, grown["w"], grown["h"])
            cand = _emit(pos, kinds, edges, placed, grown["w"],
                         grown["h"], "desktop")
            if _score(verify_geometry(cand, labels)) < \
                    _score(verify_geometry(desktop, labels)):
                desktop = cand
    # Cycle 23 targeted concept-shift pass: concept label
    # boxes are the usual crossing gates, and the descent's
    # incremental pairs metric can stall one move away from
    # clean (measured at 32 theorems: c-contra +(120,-20)
    # takes f 2 -> 0 while descent stalls). Movers are the
    # crossing blockers/endpoints (concepts first); trials
    # are pre-scored with the pairs metric and confirmed
    # by full verify_geometry; strict improvements only.
    desktop_rep = verify_geometry(desktop, labels)
    if repair and not large and desktop_rep["hard"] > 0 and _score(desktop_rep)[0] == 0:
        _pos = {nid: (n["x"], n["y"])
                for nid, n in desktop["nodes"].items()}
        _shifts = [(dx, dy)
                   for dx in (-160, -120, -80, -40, -20, 20,
                              40, 80, 120, 160)
                   for dy in (-40, -20, 0, 20, 40)]
        _best = _score(desktop_rep)
        _routed, _infl = _route_all(_pos, kinds, edges,
                                    labels, m)
        _pairs, _detail = _pairs_for(_pos, _routed, _infl,
                                     edges)
        _movers = sorted(
            {d[3] for d in _detail}
            | {d[0] for d in _detail}
            | {d[1] for d in _detail},
            key=lambda n: (kinds[n] != "concept", n))
        for _nid in _movers:
            _x0, _y0 = _pos[_nid]
            for _dx, _dy in _shifts:
                _trial = dict(_pos)
                _trial[_nid] = (_x0 + _dx, _y0 + _dy)
                _tr, _ti = _route_all(_trial, kinds, edges,
                                      labels, m)
                _tp, _td = _pairs_for(_trial, _tr, _ti,
                                      edges)
                if _tp >= _pairs:
                    continue
                _placed = place_edge_labels(
                    edges, _trial, kinds, labels, m,
                    desktop["w"], desktop["h"])
                _cand = _emit(_trial, kinds, edges, _placed,
                              desktop["w"], desktop["h"],
                              "desktop")
                _crep = verify_geometry(_cand, labels)
                if _score(_crep) < _best:
                    _best = _score(_crep)
                    desktop = _cand
                    _pos = _trial
                    _pairs = _tp
                    _x0, _y0 = _pos[_nid]
                    if _crep["hard"] == 0:
                        break
            if _best == (0, 0):
                break
    narrow = _narrow_once(model, labels, depths, kinds)
    # Narrow descent (small shifts; columns stay recognisable).
    # Descent only reduces curve crossings (f), so it runs only
    # when the a-e checks are already clean, and only at small
    # scale (at 100+ edges the narrow f count is reported
    # honestly instead of spending minutes shifting nodes).
    nrep = verify_geometry(narrow, labels)
    if nrep["hard"] > 0 and _score(nrep)[0] == 0:
        # Batch C: narrow descent enabled at current scale.
        nedges = model_edges(model, narrow=True)
        nm = METRICS["narrow"]
        npos = {nid: (n["x"], n["y"])
                for nid, n in narrow["nodes"].items()}
        npos = _descent(npos, kinds, nedges, labels, nm, N_W,
                        narrow["h"], max_iter=192,
                        shifts=(-40, -24, -16, -10, 10, 16, 24, 40),
                        yshifts=(0, -16, 16, -32, 32, -48, 48),
                        pair_moves=True,
                        route_budget=24000)
        nplaced = place_edge_labels(nedges, npos, kinds, labels,
                                    nm, N_W, narrow["h"])
        ncand = _emit(npos, kinds, nedges, nplaced, N_W,
                      narrow["h"], "narrow")
        crep = verify_geometry(ncand, labels)
        # Narrow keeps Cycle 19's a-e cleanliness: only accept a
        # descent result that stays a-e clean and reduces f.
        if _score(crep)[0] == 0 and _score(crep) < _score(nrep):
            narrow = ncand
    # Cycle 23: same targeted concept-shift pass for narrow
    # (concept labels gate the remaining crossings; scored
    # by full verify_geometry, strict improvements only,
    # a-e cleanliness preserved).
    nrep = verify_geometry(narrow, labels)
    if repair and not large and nrep["hard"] > 0 and _score(nrep)[0] == 0:
        # Per-crossing repair (Cycle 23, 34 theorems):
        # descent stalls at f=5; for each crossing, shift
        # its blocker/endpoints on a fine grid, pre-scored
        # with incremental re-routing (edges incident to
        # the moved node or whose segment bbox intersects
        # its old/new inflated box), confirmed by full
        # verify_geometry. Measured wins at 34 theorems:
        # cauchy-schwarz (-40,-16), mvt (40,16),
        # squeeze (-160,-64), c-contra (180,80) -> f=0.
        nedges = model_edges(model, narrow=True)
        nm = METRICS["narrow"]
        _npos = {nid: (n["x"], n["y"])
                 for nid, n in narrow["nodes"].items()}
        _shifts = sorted(
            [(dx, dy)
             for dx in range(-240, 241, 20)
             for dy in range(-160, 161, 16)
             if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        _best = _score(nrep)

        def _seg_bbox(p0, p1, pad=80):
            return (min(p0[0], p1[0]) - pad,
                    min(p0[1], p1[1]) - pad,
                    max(p0[0], p1[0]) + pad,
                    max(p0[1], p1[1]) + pad)

        def _inter(a, b):
            return not (a[2] < b[0] or b[2] < a[0]
                        or a[3] < b[1] or b[3] < a[1])

        _routed, _infl = _route_all(_npos, kinds, nedges,
                                    labels, nm)
        _pairs, _detail = _pairs_for(_npos, _routed,
                                     _infl, nedges)
        for _round in range(10):
            if _pairs == 0:
                break
            _improved = False
            for (_frm, _to, _dep, _blocker) in _detail:
                for _nid in (_blocker, _frm, _to):
                    _x0, _y0 = _npos[_nid]
                    _old_box = _infl[_nid]
                    for _dx, _dy in _shifts:
                        _trial = dict(_npos)
                        _trial[_nid] = (_x0 + _dx,
                                        _y0 + _dy)
                        _new_box = inflate(combined_box(
                            _nid, _x0 + _dx, _y0 + _dy,
                            kinds[_nid], labels, nm))
                        _tinfl = dict(_infl)
                        _tinfl[_nid] = _new_box
                        _trouted = dict(_routed)
                        for (_f2, _t2, _l2, _d2) in nedges:
                            _bb = _seg_bbox(_trial[_f2],
                                            _trial[_t2])
                            if _nid in (_f2, _t2) or \
                                    _inter(_bb, _old_box) \
                                    or _inter(_bb,
                                              _new_box):
                                _trouted[(_f2, _t2, _d2)] = \
                                    route_edge(
                                        _trial[_f2],
                                        _trial[_t2],
                                        _trial, {_f2, _t2},
                                        _tinfl)
                        _tp, _td = _pairs_for(_trial,
                                              _trouted,
                                              _tinfl,
                                              nedges)
                        if _tp >= _pairs:
                            continue
                        _placed = place_edge_labels(
                            nedges, _trial, kinds, labels,
                            nm, N_W, narrow["h"])
                        _cand = _emit(_trial, kinds,
                                      nedges, _placed,
                                      N_W, narrow["h"],
                                      "narrow")
                        _crep = verify_geometry(_cand,
                                                labels)
                        if _score(_crep)[0] == 0 and \
                                _score(_crep) < _best:
                            _best = _score(_crep)
                            narrow = _cand
                            _npos = _trial
                            _pairs = _tp
                            _improved = True
                            break
                    if _improved:
                        break
                if _improved:
                    break
            if not _improved:
                break
            _routed, _infl = _route_all(_npos, kinds,
                                        nedges, labels,
                                        nm)
            _pairs, _detail = _pairs_for(_npos, _routed,
                                         _infl, nedges)
    return {"desktop": desktop, "narrow": narrow}


def compute_layout(model, labels=None, repair=True):
    """Return {"desktop": ..., "narrow": ...} per the WS-D
    contract. At scale (>= 40 nodes) with repair enabled the
    serpentine candidate runs first and ships when it verifies
    hard == 0 on both breakpoints; otherwise the classic
    field-column pipeline runs and its result is re-routed with
    the expanded search, keeping whichever candidate scores
    best. repair=False is the classic pipeline only (synthetic
    benchmarks assert a-e and report f)."""
    resolved = resolve_labels(model, labels)
    kinds = node_kinds(model)
    serp = None
    if repair and len(kinds) >= 40:
        serp = _serpentine_layouts(model, resolved, kinds)
        if all(verify_geometry(serp[k], resolved)["hard"] == 0
               for k in ("desktop", "narrow")):
            return serp
    classic = _compute_layout_classic(model, labels,
                                      repair=repair)
    if not repair:
        return classic
    out = {}
    for which in ("desktop", "narrow"):
        cand = _expanded_repair(classic[which], which, model,
                                resolved, kinds)
        if serp is not None and _layout_score(
                serp[which], resolved) < _layout_score(
                cand, resolved):
            cand = serp[which]
        out[which] = cand
    return out


def compute_layout_cached(model, cache_path=None):
    """compute_layout with a model-SHA-keyed disk cache
    (Cycle 23: full layout search at 34 theorems takes
    ~45 min; the cache makes rebuilds instant while
    staying honest — cached layouts are accepted only
    when verify_geometry recomputes hard == 0 for both
    layouts against the current model labels, and any
    model change (SHA mismatch) forces a recompute).
    The cache file is a build artefact of the search,
    never a source of truth: geometry is re-verified
    on every use."""
    import hashlib as _hashlib
    import json as _json
    from pathlib import Path as _Path
    if cache_path is None:
        cache_path = _Path(__file__).resolve().parent / \
            "layout-cache.json"
    # Cache key = layout-relevant projection only (node
    # ids/titles/fields, concepts, dependency endpoints):
    # revision histories and prose do not move nodes, and
    # keying on them would bust the cache every regen.
    _proj = {
        "theorems": [[t["id"], t.get("legacy_id"),
                      t["title"], t["field"]]
                     for t in model["theorems"]],
        "concepts": [[c["id"], c["label"], c["sub"]]
                     for c in model["concepts"]],
        "dependencies": [[d["id"], d["from_id"], d["to_id"],
                          d["from_kind"], d["to_kind"]]
                         for d in model["dependencies"]],
    }
    _canon = _json.dumps(_proj, sort_keys=True,
                         ensure_ascii=False).encode()
    _sha = _hashlib.sha256(_canon).hexdigest()
    labels = resolve_labels(model, None)
    if _Path(cache_path).is_file():
        try:
            _cache = _json.loads(
                _Path(cache_path).read_text(
                    encoding="utf-8"))
            if _cache.get("model_sha256") == _sha:
                _lay = _cache["layout"]
                # v45: acceptance is hard == 0 on both
                # breakpoints, f included (the docstring above
                # always promised this; the code previously
                # accepted a-e-clean caches with f > 0, which
                # is how f=107/315 shipped in the cache).
                if all(verify_geometry(_lay[k], labels)["hard"]
                       == 0 for k in ("desktop", "narrow")):
                    return _lay
        except (ValueError, KeyError, OSError):
            pass
    _lay = compute_layout(model)
    _Path(cache_path).write_text(_json.dumps(
        {"model_sha256": _sha, "layout": _lay},
        ensure_ascii=False), encoding="utf-8")
    return _lay


def main(argv):
    with open(argv[1], encoding="utf-8") as fh:
        model = json.load(fh)
    labels = None
    if len(argv) > 2:
        with open(argv[2], encoding="utf-8") as fh:
            labels = json.load(fh)
    layout = compute_layout(model, labels)
    resolved = resolve_labels(model, labels)
    report = {k: verify_geometry(v, resolved)
              for k, v in layout.items()}
    json.dump({"layout": layout, "report": report,
               "depths": compute_depths(model)}, sys.stdout,
              sort_keys=True, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

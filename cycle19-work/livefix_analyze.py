#!/usr/bin/env python3
"""Live-fix analysis: which desktop edge labels intersect incident
node cores (r=19 theorems / r=11 concepts), and search nudges."""
import sys
sys.path.insert(0, "/home/hatch/workspace/commercial/mathnet/cycle19-work")
import geometry as G

model = G.load_model()
pos = {t["legacy_id"]: model["graph_positions"][t["id"]]
       for t in model["theorems"]}
EDGE_POS = {
    ('c-contra', 'cantor'): (0.96, 0, 0),
    ('c-contra', 'pigeonhole'): (0.45, -1, 1),
    ('c-contra', 'primes'): (0.42, 0, 0),
    ('c-contra', 'sqrt2'): (0.55, 0, -5),
    ('c-div', 'bezout'): (0.49, -1, -1),
    ('c-div', 'fermat'): (0.30, 0, 0),
    ('c-div', 'fta'): (0.77, 2, -2),
    ('c-div', 'primes'): (0.23, 1, 6),
    ('c-div', 'sqrt2'): (0.24, 0, -1),
    ('c-induct', 'binomial'): (0.02, -60, 52),
    ('c-induct', 'geom-sum'): (0.76, -1, -2),
    ('c-induct', 'sum'): (0.96, 0, -1),
    ('c-prime', 'fermat'): (0.02, -8, -12),
    ('c-prime', 'fta'): (0.48, 1, -1),
    ('c-prime', 'primes'): (0.59, 2, -1),
    ('c-right', 'angle-sum'): (0.76, -1, 1),
    ('c-right', 'pythagoras'): (0.77, 0, -1),
    ('euclid-lemma', 'bezout'): (0.20, 1, -1),
    ('fermat', 'euclid-lemma'): (0.60, 1, 0),
    ('fta', 'euclid-lemma'): (0.41, -1, 0),
    ('sqrt2', 'fta'): (0.62, -12, 4),
    ('sqrt2', 'pythagoras'): (0.04, -80, 76),
}
xy = G.desktop_node_xy(model, pos)
edges = G.emitted_edges(model)

CORE_R = {}
for t in model["theorems"]:
    CORE_R[t["legacy_id"]] = 19
for c in model["concepts"]:
    CORE_R[c["id"]] = 11


def label_box(frm, to, label, frac, ox, oy):
    ax, ay = xy[frm]
    bx, by = xy[to]
    lx = ax + (bx - ax) * frac + ox
    ly = ay + (by - ay) * frac + oy
    lw = len(label) * G.D_W_EDGE
    return (lx - lw / 2, ly + G.D_EDGE_BOX[0], lx + lw / 2,
            ly + G.D_EDGE_BOX[1]), (lx, ly)


def core_hits(edge_pos):
    """Edge labels whose (uninflated) box intersects an incident
    node's core circle; also report halo (r=30) intersections."""
    hits = []
    for (frm, to, label, dep) in edges:
        frac, ox, oy = edge_pos.get((frm, to), (0.5, 0, -10))
        eb, (lx, ly) = label_box(frm, to, label, frac, ox, oy)
        for nid in (frm, to):
            cx, cy = xy[nid]
            r = CORE_R[nid]
            if G.box_circle(eb[0], eb[1], eb[2], eb[3], cx, cy, r):
                d = G._seg_circle_dist((eb[0], eb[1]), (eb[2], eb[3]),
                                       cx, cy)
                hits.append((frm, to, label, nid, r, (lx, ly)))
            elif r == 19 and G.box_circle(eb[0], eb[1], eb[2], eb[3],
                                          cx, cy, 30):
                hits.append((frm, to, label, nid, 30, (lx, ly)))
    return hits


hard, soft = G.desktop_violations(model, pos, EDGE_POS)
print("baseline desktop hard:", len(hard), "soft:", soft)
for h in hard:
    print("  HARD:", h)
print("\ncore/halo intersections (incident nodes):")
for h in core_hits(EDGE_POS):
    print(f"  {h[0]}->{h[1]} {h[2]!r} intersects {h[3]} r={h[4]} "
          f"at label centre ({h[5][0]:.1f},{h[5][1]:.1f})")

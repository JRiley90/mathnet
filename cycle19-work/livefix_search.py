#!/usr/bin/env python3
"""Live-fix nudge search: for each desktop edge label intersecting
an incident node core, find the smallest (frac, ox, oy) move that
clears the core while keeping desktop hard == 0."""
import sys
sys.path.insert(0, "/home/hatch/workspace/commercial/mathnet/cycle19-work")
import geometry as G
from livefix_analyze import EDGE_POS, CORE_R, xy, edges, model, pos


def label_box(frm, to, label, frac, ox, oy):
    ax, ay = xy[frm]
    bx, by = xy[to]
    lx = ax + (bx - ax) * frac + ox
    ly = ay + (by - ay) * frac + oy
    lw = len(label) * G.D_W_EDGE
    return (lx - lw / 2, ly + G.D_EDGE_BOX[0], lx + lw / 2,
            ly + G.D_EDGE_BOX[1])


def core_clear(frm, to, label, frac, ox, oy):
    eb = label_box(frm, to, label, frac, ox, oy)
    for nid in (frm, to):
        cx, cy = xy[nid]
        if G.box_circle(eb[0], eb[1], eb[2], eb[3], cx, cy, CORE_R[nid]):
            return False
    return True


def core_margin(frm, to, label, frac, ox, oy):
    """Min clearance of the label box from incident cores (>0 good)."""
    eb = label_box(frm, to, label, frac, ox, oy)
    m = 1e9
    for nid in (frm, to):
        cx, cy = xy[nid]
        nx = max(eb[0], min(cx, eb[2]))
        ny = max(eb[1], min(cy, eb[3]))
        d = ((nx - cx) ** 2 + (ny - cy) ** 2) ** 0.5
        m = min(m, d - CORE_R[nid])
    return m


TARGETS = [("c-induct", "sum"), ("c-prime", "fermat"),
           ("c-right", "angle-sum"), ("c-induct", "binomial"),
           ("c-contra", "cantor")]
labels = {(f, t): lab for (f, t, lab, _d) in edges}

cur = dict(EDGE_POS)
for key in TARGETS:
    frm, to = key
    lab = labels[key]
    f0, ox0, oy0 = cur[key]
    best = None
    # candidate moves: frac steps of 0.01 in both directions,
    # ox/oy integer offsets in a growing ring; score = movement
    # distance of the label centre, require hard==0 + core clear
    # + margin >= 2 (the R13 clearance margin).
    ax, ay = xy[frm]
    bx, by = xy[to]
    cands = []
    for df_i in range(-60, 61):
        f = round(f0 + df_i * 0.01, 2)
        if f < 0.0 or f > 1.0:
            continue
        for dox in range(-70, 71, 2):
            for doy in range(-70, 71, 2):
                if df_i == 0 and dox == 0 and doy == 0:
                    continue
                cands.append((f, ox0 + dox, oy0 + doy))
    scored = []
    for (f, ox, oy) in cands:
        if not core_clear(frm, to, lab, f, ox, oy):
            continue
        if core_margin(frm, to, lab, f, ox, oy) < 2.0:
            continue
        lx0 = ax + (bx - ax) * f0 + ox0
        ly0 = ay + (by - ay) * f0 + oy0
        lx = ax + (bx - ax) * f + ox
        ly = ay + (by - ay) * f + oy
        move = ((lx - lx0) ** 2 + (ly - ly0) ** 2) ** 0.5
        scored.append((move, f, ox, oy))
    scored.sort()
    found = None
    for (move, f, ox, oy) in scored[:400]:
        trial = dict(cur)
        trial[key] = (f, ox, oy)
        hard, _soft = G.desktop_violations(model, pos, trial)
        if not hard:
            found = (move, f, ox, oy)
            break
    if found is None:
        print(f"{frm}->{to}: NO feasible nudge in search space")
        continue
    move, f, ox, oy = found
    print(f"{frm}->{to} {lab!r}: ({f0}, {ox0}, {oy0}) -> ({f}, {ox}, {oy})"
          f"  centre move {move:.1f} units, core margin "
          f"{core_margin(frm, to, lab, f, ox, oy):.1f}")
    cur[key] = (f, ox, oy)

hard, soft = G.desktop_violations(model, pos, cur)
print("\nfinal desktop hard:", len(hard), "soft:", soft)
for h in hard:
    print("  HARD:", h)
print("\nfinal EDGE_POS changes:")
for k in TARGETS:
    if cur[k] != EDGE_POS[k]:
        print(f"  {k}: {EDGE_POS[k]} -> {cur[k]}")
# remaining halo-only intersections (acceptable: labels paint last)
from livefix_analyze import core_hits
print("\nremaining core/halo intersections:")
for h in core_hits(cur):
    print(f"  {h[0]}->{h[1]} {h[2]!r} intersects {h[3]} r={h[4]}")

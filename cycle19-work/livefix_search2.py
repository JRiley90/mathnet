#!/usr/bin/env python3
"""Live-fix nudge search v2: full enumeration, no candidate cap."""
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
            ly + G.D_EDGE_BOX[1]), (lx, ly)


def core_margin(frm, to, label, frac, ox, oy):
    eb, _ = label_box(frm, to, label, frac, ox, oy)
    m = 1e9
    for nid in (frm, to):
        cx, cy = xy[nid]
        nx = max(eb[0], min(cx, eb[2]))
        ny = max(eb[1], min(cy, eb[3]))
        d = ((nx - cx) ** 2 + (ny - cy) ** 2) ** 0.5
        m = min(m, d - CORE_R[nid])
    return m


labels = {(f, t): lab for (f, t, lab, _d) in edges}
cur = dict(EDGE_POS)
# keep the three v1 finds
cur[('c-induct', 'sum')] = (1.0, 0, -25)
cur[('c-prime', 'fermat')] = (0.14, -28, -46)
cur[('c-contra', 'cantor')] = (0.78, 34, -18)

for key in [("c-right", "angle-sum"), ("c-induct", "binomial")]:
    frm, to = key
    lab = labels[key]
    f0, ox0, oy0 = EDGE_POS[key]
    ax, ay = xy[frm]
    bx, by = xy[to]
    _, (cx0, cy0) = label_box(frm, to, lab, f0, ox0, oy0)
    scored = []
    for fi in range(0, 101):
        f = fi / 100.0
        px = ax + (bx - ax) * f
        py = ay + (by - ay) * f
        for ox in range(-180, 181, 2):
            lx = px + ox
            if lx < 40 or lx > 860:
                continue
            for oy in range(-180, 181, 2):
                ly = py + oy
                if ly < 20 or ly > 500:
                    continue
                if core_margin(frm, to, lab, f, ox, oy) < 2.0:
                    continue
                move = ((lx - cx0) ** 2 + (ly - cy0) ** 2) ** 0.5
                scored.append((move, f, ox, oy))
    scored.sort()
    print(f"{frm}->{to}: {len(scored)} core-clear candidates")
    found = None
    for i, (move, f, ox, oy) in enumerate(scored):
        trial = dict(cur)
        trial[key] = (f, ox, oy)
        hard, _ = G.desktop_violations(model, pos, trial)
        if not hard:
            found = (move, f, ox, oy, i)
            break
    if found is None:
        print(f"  NO feasible nudge")
        continue
    move, f, ox, oy, i = found
    print(f"  ({f0}, {ox0}, {oy0}) -> ({f}, {ox}, {oy}) move {move:.1f} "
          f"margin {core_margin(frm, to, lab, f, ox, oy):.1f} "
          f"(candidate #{i})")
    cur[key] = (f, ox, oy)

hard, soft = G.desktop_violations(model, pos, cur)
print("\nfinal desktop hard:", len(hard), "soft:", soft)
for h in hard:
    print("  HARD:", h)
print("\nall EDGE_POS changes vs baseline:")
for k in sorted(cur):
    if cur[k] != EDGE_POS[k]:
        print(f"  {k}: {EDGE_POS[k]} -> {cur[k]}")
from livefix_analyze import core_hits
print("\nremaining core/halo intersections:")
for h in core_hits(cur):
    print(f"  {h[0]}->{h[1]} {h[2]!r} intersects {h[3]} r={h[4]}")

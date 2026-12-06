#!/usr/bin/env python3
"""Cycle 19 desktop layout search v13 — quality annealing from
the v2 feasible basin, then hard==0 polish.

v2 found hard=0 in a poor-quality basin (geom-sum top-left
with a graph-wide diagonal, primes in the concept band);
single-node descent (v12) cannot migrate out of it without
crossing infeasible territory. v13 anneals from the v2 state
with objective 10000*hard + quality (movement from Cycle 18
spots, edge length, label proximity, band penalties) so the
layout can migrate through temporary violations toward the
good basin while the best (hard, quality) state is tracked
lexicographically. A final hard==0 grid polish (v12) cleans
up. Integer positions throughout."""
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geometry as G

random.seed(19)
m = G.load_model()
short = G.short_labels(m)
edges = G.emitted_edges(m)
edge_keys = [(e[0], e[1]) for e in edges]
thm_ids = [t["legacy_id"] for t in m["theorems"]]
cpt_ids = [c["id"] for c in m["concepts"]]
label_of = {(e[0], e[1]): e[2] for e in edges}

C18_POS = {"angle-sum": (105, 210), "primes": (290, 170),
           "sqrt2": (545, 170), "geom-sum": (740, 185),
           "fermat": (290, 300), "bezout": (545, 300),
           "sum": (775, 300), "pythagoras": (290, 430),
           "fta": (545, 430), "euclid-lemma": (775, 430)}
C18_CPT = {"c-prime": (105, 95), "c-div": (450, 55),
           "c-contra": (650, 55), "c-induct": (775, 95),
           "c-right": (105, 350)}


def apply_cpos(cpos):
    for c in m["concepts"]:
        c["x"], c["y"] = cpos[c["id"]]["x"], cpos[c["id"]]["y"]


def quality(pos, cpos, ep):
    q = 0.0
    xy = {k: (v["x"], v["y"]) for k, v in pos.items()}
    xy.update({k: (v["x"], v["y"]) for k, v in cpos.items()})
    for tid, (ox, oy) in C18_POS.items():
        q += ((pos[tid]["x"] - ox) ** 2 + (pos[tid]["y"] - oy) ** 2) * 0.02
    for cid, (ox, oy) in C18_CPT.items():
        q += ((cpos[cid]["x"] - ox) ** 2 + (cpos[cid]["y"] - oy) ** 2) * 0.02
    for tid in thm_ids:
        if pos[tid]["y"] < 115:
            q += 400 + (115 - pos[tid]["y"]) * 4
    for cid in cpt_ids:
        if cid != "c-right" and cpos[cid]["y"] > 110:
            q += 400 + (cpos[cid]["y"] - 110) * 4
    for (frm, to) in edge_keys:
        ax, ay = xy[frm]
        bx, by = xy[to]
        q += math.hypot(bx - ax, by - ay) * 0.3
        frac, ox, oy = ep[(frm, to)]
        lx = ax + (bx - ax) * frac + ox
        ly = ay + (by - ay) * frac + oy
        d = G._seg_circle_dist((ax, ay), (bx, by), lx, ly)
        q += max(0.0, d - 18) * 1.5 + abs(ox) * 0.1 + abs(oy) * 0.1
    return q


def full(pos, cpos, ep):
    apply_cpos(cpos)
    return G.desktop_violations(m, pos, ep, short)


def ascore(pos, cpos, ep):
    hard, soft = full(pos, cpos, ep)
    return (10000 * len(hard) + 30 * soft["line_circle_crossings"]
            + quality(pos, cpos, ep)), hard, soft


lay = json.loads(Path("cycle19-work/desktop_layout.json").read_text())
pos = {k: {"x": v["x"], "y": v["y"]} for k, v in lay["pos"].items()}
cpos = {k: {"x": v["x"], "y": v["y"]} for k, v in lay["cpos"].items()}
ep = {tuple(k.split("->")): tuple(v) for k, v in lay["edge_pos"].items()}
cur_s, hard, soft = ascore(pos, cpos, ep)
print(f"start: score={cur_s:.1f} hard={len(hard)} "
      f"quality={quality(pos, cpos, ep):.1f}")
best = ({k: dict(v) for k, v in pos.items()},
        {k: dict(v) for k, v in cpos.items()}, dict(ep))
best_key = (len(hard), cur_s)

ITERS = 260000
for it in range(ITERS):
    T = 90.0 * (0.001 ** (it / ITERS)) + 0.05
    if it in (65000, 130000, 195000):
        T = 30.0
    kind = random.random()
    undo = None
    if kind < 0.45:
        tid = random.choice(thm_ids)
        old = dict(pos[tid])
        step = 70 if random.random() < 0.25 else 16
        pos[tid] = {"x": max(40, min(860, old["x"] + round(random.gauss(0, step)))),
                    "y": max(40, min(454, old["y"] + round(random.gauss(0, step))))}
        undo = ("pos", tid, old)
    elif kind < 0.55:
        cid = random.choice([c for c in cpt_ids if c != "c-right"])
        old = dict(cpos[cid])
        cpos[cid] = {"x": max(40, min(860, old["x"] + round(random.gauss(0, 10)))),
                     "y": max(35, min(160, old["y"] + round(random.gauss(0, 7))))}
        undo = ("cpos", cid, old)
    else:
        key = random.choice(edge_keys)
        old = ep[key]
        f, ox, oy = old
        r = random.random()
        if r < 0.45:
            f = min(0.98, max(0.02, f + random.gauss(0, 0.05)))
        elif r < 0.75:
            ox = max(-80, min(80, ox + round(random.gauss(0, 8))))
        else:
            oy = max(-80, min(80, oy + round(random.gauss(0, 8))))
        ep[key] = (round(f, 3), ox, oy)
        undo = ("ep", key, old)
    s, h, sf = ascore(pos, cpos, ep)
    if s <= cur_s or random.random() < math.exp(-(s - cur_s) / T):
        cur_s = s
        if (len(h), s) < best_key:
            best_key = (len(h), s)
            best = ({k: dict(v) for k, v in pos.items()},
                    {k: dict(v) for k, v in cpos.items()}, dict(ep))
    else:
        typ, key, old = undo
        if typ == "pos":
            pos[key] = old
        elif typ == "cpos":
            cpos[key] = old
        else:
            ep[key] = old
    if (it + 1) % 40000 == 0:
        print(f"iter {it + 1}: best hard={best_key[0]} "
              f"score={best_key[1]:.1f}", flush=True)

pos, cpos, ep = best
hard, soft = full(pos, cpos, ep)
print(f"\nanneal final: hard={len(hard)} "
      f"line-circle={soft['line_circle_crossings']} "
      f"quality={quality(pos, cpos, ep):.1f}")
for h in hard:
    print("  HARD:", h)

# Hard==0 grid polish (v12 descent).
def qscore(p, c, e):
    h, sf = full(p, c, e)
    return (len(h), sf["line_circle_crossings"],
            round(quality(p, c, e), 1))


def label_hard(key, cand, p, c, e):
    apply_cpos(c)
    boxes, circs = G.desktop_boxes(m, p, short)
    xy = G.desktop_node_xy(m, p)
    frm, to = key
    ax, ay = xy[frm]
    bx, by = xy[to]
    frac, ox, oy = cand
    lx = ax + (bx - ax) * frac + ox
    ly = ay + (by - ay) * frac + oy
    lw = len(label_of[key]) * G.D_W_EDGE
    eb = (lx - lw / 2, ly + G.D_EDGE_BOX[0], lx + lw / 2,
          ly + G.D_EDGE_BOX[1])
    ieb = G.inflate(eb)
    n = 0
    if eb[0] < 0 or eb[2] > 900 or eb[1] < 0 or eb[3] > 520:
        n += 1
    for b in boxes:
        if G.overlap(ieb, (b[2], b[3], b[4], b[5])):
            n += 1
    for (cid, cx, cy, r) in circs:
        if cid in (frm, to):
            continue
        if G.box_circle(ieb[0], ieb[1], ieb[2], ieb[3], cx, cy, r):
            n += 1
    for okey in e:
        if okey == key:
            continue
        oax, oay = xy[okey[0]]
        obx, oby = xy[okey[1]]
        of, oox, ooy = e[okey]
        olx = oax + (obx - oax) * of + oox
        oly = oay + (oby - oay) * of + ooy
        olw = len(label_of[okey]) * G.D_W_EDGE
        ob = (olx - olw / 2, oly + G.D_EDGE_BOX[0],
              olx + olw / 2, oly + G.D_EDGE_BOX[1])
        if G.overlap(ieb, ob):
            n += 1
        if G.seg_hits_box(oax, oay, obx, oby,
                          ieb[0], ieb[1], ieb[2], ieb[3]):
            n += 1
    return n, G._seg_circle_dist((ax, ay), (bx, by), lx, ly)


if len(hard) == 0:
    for pass_no in range(6):
        improved = False
        for step, span in ((10, 110), (4, 28)):
            for tid in thm_ids:
                cur = qscore(pos, cpos, ep)
                x0, y0 = pos[tid]["x"], pos[tid]["y"]
                bestm = (cur, (x0, y0))
                for dx in range(-span, span + 1, step):
                    for dy in range(-span, span + 1, step):
                        nx = max(40, min(860, x0 + dx))
                        ny = max(40, min(454, y0 + dy))
                        if (nx, ny) == (x0, y0):
                            continue
                        old = pos[tid]
                        pos[tid] = {"x": nx, "y": ny}
                        s = qscore(pos, cpos, ep)
                        pos[tid] = old
                        if s[0] == 0 and s < bestm[0]:
                            bestm = (s, (nx, ny))
                if bestm[1] != (x0, y0):
                    pos[tid] = {"x": bestm[1][0], "y": bestm[1][1]}
                    improved = True
            for cid in [c for c in cpt_ids if c != "c-right"]:
                cur = qscore(pos, cpos, ep)
                x0, y0 = cpos[cid]["x"], cpos[cid]["y"]
                bestm = (cur, (x0, y0))
                for dx in range(-span, span + 1, step):
                    for dy in range(-span // 2, span // 2 + 1, step):
                        nx = max(40, min(860, x0 + dx))
                        ny = max(35, min(160, y0 + dy))
                        if (nx, ny) == (x0, y0):
                            continue
                        old = cpos[cid]
                        cpos[cid] = {"x": nx, "y": ny}
                        s = qscore(pos, cpos, ep)
                        cpos[cid] = old
                        if s[0] == 0 and s < bestm[0]:
                            bestm = (s, (nx, ny))
                if bestm[1] != (x0, y0):
                    cpos[cid] = {"x": bestm[1][0], "y": bestm[1][1]}
                    improved = True
        for key in edge_keys:
            cur_n, cur_d = label_hard(key, ep[key], pos, cpos, ep)
            bestl = None
            for fi in range(2, 99, 2):
                f = fi / 100
                for ox in range(-80, 81, 4):
                    for oy in range(-80, 81, 4):
                        n, d = label_hard(key, (f, ox, oy), pos, cpos, ep)
                        s = (n, round(d, 1), abs(ox) + abs(oy))
                        if bestl is None or s < bestl[0]:
                            bestl = (s, (f, ox, oy))
                            if n == 0 and d < 10:
                                break
                    if bestl and bestl[0][0] == 0 and bestl[0][1] < 10:
                        break
                if bestl and bestl[0][0] == 0 and bestl[0][1] < 10:
                    break
            (bn, bd, _), cand = bestl
            if bn < cur_n or (bn == cur_n and bd < cur_d - 0.5):
                ep[key] = cand
                improved = True
        s = qscore(pos, cpos, ep)
        print(f"polish pass {pass_no + 1}: {s}", flush=True)
        if not improved:
            break

hard, soft = full(pos, cpos, ep)
print(f"\nfinal: hard={len(hard)} line-circle={soft['line_circle_crossings']} "
      f"quality={quality(pos, cpos, ep):.1f}")
for h in hard:
    print("  HARD:", h)
print("\npositions:")
for tid in thm_ids:
    print(f"  {tid}: {pos[tid]['x']}, {pos[tid]['y']}")
for cid in cpt_ids:
    print(f"  {cid}: {cpos[cid]['x']}, {cpos[cid]['y']}")
print("\nEDGE_POS:")
for key in sorted(ep):
    f, ox, oy = ep[key]
    print(f"    {key!r}: ({f:.2f}, {ox:.0f}, {oy:.0f}),")
out = {"pos": {k: {"x": round(v["x"]), "y": round(v["y"])}
               for k, v in pos.items()},
       "cpos": {k: {"x": round(v["x"]), "y": round(v["y"])}
                for k, v in cpos.items()},
       "edge_pos": {f"{k[0]}->{k[1]}": [round(v[0], 3), round(v[1]),
                                        round(v[2])]
                    for k, v in ep.items()},
       "hard": len(hard), "soft": soft}
pos_r = {k: {"x": v["x"], "y": v["y"]} for k, v in out["pos"].items()}
cpos_r = {k: {"x": v["x"], "y": v["y"]} for k, v in out["cpos"].items()}
ep_r = {tuple(k.split("->")): tuple(v) for k, v in out["edge_pos"].items()}
hard2, soft2 = full(pos_r, cpos_r, ep_r)
print(f"\nrounded re-verify: hard={len(hard2)} "
      f"line-circle={soft2['line_circle_crossings']}")
for h in hard2:
    print("  HARD:", h)
out["hard"] = len(hard2)
out["soft"] = soft2
Path("cycle19-work/desktop_layout.json").write_text(json.dumps(out, indent=1))
print("wrote desktop_layout.json")

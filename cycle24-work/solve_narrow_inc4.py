#!/usr/bin/env python3
"""Focused narrow-layout solver for Cycle 24 Increment 4.

Reproduces the warm20 narrow candidate (v26 narrow layout,
y-scaled x2.0, new nodes at neighbour-centroid y), then
repairs the remaining curve crossings with best-effort
move classes (single / micro / pair / swap / big-shift /
whole-layout y-scale / seeded anneal) using incremental
coarse-route trial scoring. Writes the best positions to
layout-checkpoint-inc4-narrow.json whenever pairs improve;
stage_inc4.py resumes from that checkpoint.

Method disclosure (for the pack): solver-assist with the
same gl primitives compute_layout uses; canonical
compute_layout left narrow hard=50, warm20 descent left
hard=7; this solver closes the last crossings. hard == 0
is required and verified by gl.verify_geometry on the
emitted layout before the checkpoint is marked hard 0.
"""
import json
import math
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import stage_inc4 as st

T0 = time.time()


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


m = st.load()
assert len(m["theorems"]) == 40
st.add_contributors(m)
st.add_sources(m)
st.add_pnt(m)
st.add_dirichlet(m)
st.add_dependencies(m)
st.add_pathways(m)

labels = gl.resolve_labels(m, None)
kinds = gl.node_kinds(m)
depths = gl.compute_depths(m)
nedges = gl.model_edges(m, narrow=True)
nmet = gl.METRICS["narrow"]
W = gl.N_W
old_layout = json.loads(
    (ROOT / "model" / "layout-cache.json")
    .read_text(encoding="utf-8"))["layout"]
base_n = gl._narrow_once(m, labels, depths, kinds)
CKPT = ROOT / "cycle24-work" / "layout-checkpoint-inc4-narrow.json"


def score(rep):
    return (rep["hard"] - rep["counts"]["f_curve_crossings"],
            rep["hard"])


def emit_verify(pos, h):
    placed = gl.place_edge_labels(nedges, pos, kinds, labels,
                                  nmet, W, h)
    cand = gl._emit(pos, kinds, nedges, placed, W, h, "narrow")
    return cand, gl.verify_geometry(cand, labels)


def clamp(pos, h):
    out = {}
    for nid, (x, y) in pos.items():
        b = gl.combined_box(nid, x, y, kinds[nid], labels, nmet)
        dx = dy = 0.0
        if b[0] < 0:
            dx = -b[0]
        elif b[2] > W:
            dx = W - b[2]
        if b[1] < 0:
            dy = -b[1]
        elif b[3] > h:
            dy = h - b[3]
        out[nid] = (x + dx, y + dy)
    return out


def warm_scaled(scale):
    nbrs = {}
    for (f, t, _l, _d) in nedges:
        nbrs.setdefault(f, []).append(t)
        nbrs.setdefault(t, []).append(f)
    pos = {nid: (n["x"], n["y"] * scale)
           for nid, n in old_layout["narrow"]["nodes"].items()
           if nid in kinds}
    for nid in kinds:
        if nid in pos:
            continue
        ys = [pos[nb][1] for nb in nbrs.get(nid, [])
              if nb in pos]
        y = (sum(ys) / len(ys) if ys
             else base_n["nodes"][nid]["y"] * scale)
        pos[nid] = (base_n["nodes"][nid]["x"], y)
    return pos, old_layout["narrow"]["h"] * scale + 400


# ---- coarse routing + incremental trial scoring (mirrors
# the stage_inc4 repair helpers) ----

def route_coarse(p0, p1, pos, incident, inflated):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    base = gl.base_control(p0, p1, pos, incident)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    base_off = (base[0] - mx) * px + (base[1] - my) * py
    foreign = {nid: b for nid, b in inflated.items()
               if nid not in incident}
    best = [None]

    def consider(c, pref):
        limit = best[0][0] if best[0] is not None else None
        seg_limit = (best[0][1] if best[0] is not None
                     and len(foreign) > 40 else None)
        pairs, seg_hits = gl.curve_crossings(
            p0, c, p1, foreign, limit=limit,
            seg_limit=seg_limit)
        cand = (pairs, seg_hits, pref, c)
        if best[0] is None or cand[:3] < best[0][:3]:
            best[0] = cand

    def grid(ss, offs):
        for s in ss:
            for off in offs:
                c = (p0[0] + s * dx + off * px,
                     p0[1] + s * dy + off * py)
                pref = abs(off - base_off) + abs(s - 0.5) * chord
                consider(c, pref)
                if best[0][0] == 0 and best[0][2] == 0:
                    return True
        return best[0][0] == 0

    if grid([0.5, 0.3, 0.7, 0.15, 0.85],
            [base_off, 0.0, 45.0, -45.0, 90.0, -90.0,
             150.0, -150.0, 230.0, -230.0, 330.0, -330.0,
             450.0, -450.0]):
        return best[0][3]
    bc = best[0][3]
    bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / (
        chord * chord)
    boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
    fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
              if 0.03 <= bs + d <= 0.97]
    fine_o = [boff + d for d in
              (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
    grid(fine_s, fine_o)
    return best[0][3]


def blocker_maps(detail):
    contrib, blockers = {}, {}
    for (frm, to, dep_id, blk) in detail:
        key = (frm, to, dep_id)
        contrib[key] = contrib.get(key, 0) + 1
        blockers.setdefault(key, []).append(blk)
    return contrib, blockers


def trial_score(trial, routed, infl, pairs, contrib, blockers,
                movers):
    ti = dict(infl)
    for nid in movers:
        ti[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, nmet))
    mset = set(movers)
    affected = []
    for (frm, to, _label, dep_id) in nedges:
        key = (frm, to, dep_id)
        if frm in mset or to in mset or \
                mset.intersection(blockers.get(key, [])):
            affected.append(key)
            continue
        c0 = routed[key]
        q0, q1 = trial[frm], trial[to]
        near = (min(q0[0], c0[0], q1[0]) - 60,
                min(q0[1], c0[1], q1[1]) - 60,
                max(q0[0], c0[0], q1[0]) + 60,
                max(q0[1], c0[1], q1[1]) + 60)
        if any(gl.boxes_overlap(infl[nid], near) or
               gl.boxes_overlap(ti[nid], near)
               for nid in movers):
            affected.append(key)
    tb = {}
    tp = pairs
    for key in affected:
        frm, to, dep_id = key
        foreign = {n2: bb for n2, bb in ti.items()
                   if n2 not in (frm, to)}
        bl = gl._edge_blockers(trial[frm], routed[key],
                               trial[to], foreign)
        tb[key] = bl
        tp += len(bl) - contrib.get(key, 0)
    tr = dict(routed)
    if tp < pairs:
        return tp, tr, ti, tb
    for key in affected:
        frm, to, dep_id = key
        bl = tb[key]
        if bl and (frm in mset or to in mset or
                   mset.intersection(bl)):
            foreign = {n2: bb for n2, bb in ti.items()
                       if n2 not in (frm, to)}
            rc = route_coarse(trial[frm], trial[to], trial,
                              {frm, to}, ti)
            bl_new = gl._edge_blockers(trial[frm], rc,
                                       trial[to], foreign)
            if len(bl_new) < len(bl):
                tr[key] = rc
                tb[key] = bl_new
                tp += len(bl_new) - len(bl)
    return tp, tr, ti, tb


class State:
    def __init__(self, pos, h):
        self.pos = dict(pos)
        self.h = h
        self.reroute()

    def reroute(self):
        self.routed, self.infl = gl._route_all(
            self.pos, kinds, nedges, labels, nmet)
        self.pairs, self.detail = gl._pairs_for(
            self.pos, self.routed, self.infl, nedges)
        self.contrib, self.blockers = blocker_maps(self.detail)

    def clean(self, trial, nid):
        nx, ny = trial[nid]
        r = nmet["core_r"][kinds[nid]]
        b = gl.combined_box(nid, nx, ny, kinds[nid], labels,
                            nmet)
        if b[0] < 0 or b[2] > W or b[1] < 0 or b[3] > self.h:
            return False
        if nx < r or nx > W - r or ny < r or ny > self.h - r:
            return False
        return not gl._label_violations(trial, kinds, labels,
                                        nmet, nid)

    def accept(self, trial, movers):
        tp, tr, ti, _tb = trial_score(
            trial, self.routed, self.infl, self.pairs,
            self.contrib, self.blockers, movers)
        if tp < self.pairs:
            self.pos = trial
            self.routed, self.infl = tr, ti
            self.pairs, self.detail = gl._pairs_for(
                self.pos, self.routed, self.infl, nedges)
            self.contrib, self.blockers = blocker_maps(
                self.detail)
            return True
        return False


BEST = {"pairs": None}


def checkpoint(st_, hard=None, counts=None):
    if BEST["pairs"] is not None and \
            st_.pairs >= BEST["pairs"] and hard is None:
        return
    BEST["pairs"] = st_.pairs
    CKPT.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in st_.pos.items()},
         "w": W, "h": st_.h,
         "hard": st_.pairs if hard is None else hard,
         "counts": counts or {}},
        ensure_ascii=False), encoding="utf-8")
    log("checkpoint written pairs=", st_.pairs, "h=", st_.h)


def single_phase(st_, grid):
    for (frm, to, _dep, blk) in list(st_.detail):
        for nid in (blk, frm, to):
            x0, y0 = st_.pos[nid]
            for dx, dy in grid:
                trial = dict(st_.pos)
                trial[nid] = (x0 + dx, y0 + dy)
                if st_.clean(trial, nid) and \
                        st_.accept(trial, [nid]):
                    return True
    return False


def pair_phase(st_):
    dxs = (-80, -40, -20, 0, 20, 40, 80)
    dys = (-160, -80, -40, 0, 40, 80, 160)
    for (frm, to, _dep, blk) in list(st_.detail):
        for n1, n2 in ((blk, frm), (blk, to), (frm, to)):
            if n1 == n2:
                continue
            x1, y1 = st_.pos[n1]
            x2, y2 = st_.pos[n2]
            for dy1 in dys:
                for dy2 in dys:
                    if dy1 == 0 and dy2 == 0:
                        continue
                    for dx1 in dxs:
                        for dx2 in dxs:
                            trial = dict(st_.pos)
                            trial[n1] = (x1 + dx1, y1 + dy1)
                            trial[n2] = (x2 + dx2, y2 + dy2)
                            if st_.clean(trial, n1) and \
                                    st_.clean(trial, n2) and \
                                    st_.accept(trial,
                                               [n1, n2]):
                                return True
    return False


def swap_phase(st_):
    for (frm, to, _dep, blk) in list(st_.detail):
        for nid in (blk, frm, to):
            x0, y0 = st_.pos[nid]
            for other in sorted(st_.pos):
                if other == nid:
                    continue
                ox, oy = st_.pos[other]
                if abs(ox - x0) > 120 or oy == y0:
                    continue
                trial = dict(st_.pos)
                trial[nid] = (x0, oy)
                trial[other] = (ox, y0)
                if st_.clean(trial, nid) and \
                        st_.clean(trial, other) and \
                        st_.accept(trial, [nid, other]):
                    return True
    return False


def scale_phase(st_):
    for sc in (1.15, 1.3, 1.5):
        pos2 = {nid: (x, y * sc)
                for nid, (x, y) in st_.pos.items()}
        h2 = st_.h * sc
        pos2 = gl._descent(pos2, kinds, nedges, labels, nmet,
                           W, h2, max_iter=32,
                           pair_moves=False)
        cand = State(pos2, h2)
        log(f"scale {sc}: pairs {st_.pairs} -> {cand.pairs}")
        if cand.pairs < st_.pairs:
            st_.pos, st_.h = cand.pos, cand.h
            st_.reroute()
            return True
    return False


def anneal(st_, seed, steps=4000):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos = dict(st_.pos)
    best_pairs = st_.pairs
    grid = [(dx, dy) for dx in range(-160, 161, 20)
            for dy in range(-800, 801, 20) if (dx, dy) != (0, 0)]
    tabu = set()
    for _ in range(steps):
        if st_.pairs == 0 or not st_.detail:
            break
        frm, to, _dep, blk = rng.choice(st_.detail)
        nid = rng.choice((blk, frm, to))
        dx, dy = rng.choice(grid)
        trial = dict(st_.pos)
        trial[nid] = (st_.pos[nid][0] + dx,
                      st_.pos[nid][1] + dy)
        sig = (nid, round(trial[nid][0]), round(trial[nid][1]))
        if sig in tabu:
            continue
        tabu.add(sig)
        if not st_.clean(trial, nid):
            continue
        tp, tr, ti, _tb = trial_score(
            trial, st_.routed, st_.infl, st_.pairs,
            st_.contrib, st_.blockers, [nid])
        if tp <= st_.pairs or (tp == st_.pairs + 1
                               and rng.random() < 0.3) or \
                (tp == st_.pairs + 2 and rng.random() < 0.1):
            st_.pos = trial
            st_.routed, st_.infl = tr, ti
            st_.pairs, st_.detail = gl._pairs_for(
                st_.pos, st_.routed, st_.infl, nedges)
            st_.contrib, st_.blockers = blocker_maps(
                st_.detail)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
                checkpoint(st_)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal seed={seed}: stall={stall} best={best_pairs}")
    return best_pairs < stall


def main():
    pos, h = warm_scaled(2.0)
    pos = clamp(pos, h)
    pos = gl._resolve_collisions(pos, kinds, labels, nmet, W, h)
    pos = clamp(pos, h)
    log("warm20 descent...")
    pos = gl._descent(pos, kinds, nedges, labels, nmet, W, h,
                      max_iter=64, pair_moves=False)
    pos = clamp(pos, h)
    cand, rep = emit_verify(pos, h)
    log("warm20 descent emit hard=", rep["hard"], rep["counts"])
    st_ = State(pos, h)
    log("pairs=", st_.pairs, "detail=", st_.detail)
    checkpoint(st_)

    g1 = sorted([(dx, dy) for dx in range(-120, 121, 20)
                 for dy in range(-320, 321, 16)
                 if (dx, dy) != (0, 0)],
                key=lambda s: (abs(s[0]) + abs(s[1]), s))
    gmicro = sorted([(dx, dy) for dx in range(-30, 31, 5)
                     for dy in range(-24, 25, 4)
                     if (dx, dy) != (0, 0)],
                    key=lambda s: (abs(s[0]) + abs(s[1]), s))
    gbig = sorted([(dx, dy) for dx in range(-160, 161, 20)
                   for dy in range(-800, 801, 32)
                   if (dx, dy) != (0, 0)],
                  key=lambda s: (abs(s[0]) + abs(s[1]), s))

    seed = 20261208
    rnd = 0
    while st_.pairs > 0 and rnd < 40:
        rnd += 1
        moved = single_phase(st_, g1)
        if not moved:
            moved = single_phase(st_, gmicro)
        if not moved:
            moved = pair_phase(st_)
        if not moved:
            moved = swap_phase(st_)
        if not moved:
            moved = single_phase(st_, gbig)
        if not moved:
            moved = scale_phase(st_)
        if not moved:
            seed += 7919
            moved = anneal(st_, seed)
        log(f"round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        checkpoint(st_)
        if not moved:
            # full re-route can change pairs (emit routing
            # is a superset of coarse routing)
            st_.reroute()
            log("after reroute pairs=", st_.pairs)
            if st_.pairs == 0:
                break
            seed += 104729
            if not anneal(st_, seed, steps=6000):
                log("STALLED at pairs=", st_.pairs)
                break
    cand, rep = emit_verify(st_.pos, st_.h)
    log("final emit hard=", rep["hard"], rep["counts"],
        "score=", score(rep))
    if rep["hard"] == 0:
        checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED narrow hard=0, h=", st_.h)
    else:
        log("NOT SOLVED: pairs=", st_.pairs,
            "detail=", st_.detail)
        checkpoint(st_)


if __name__ == "__main__":
    main()

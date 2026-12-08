#!/usr/bin/env python3
"""Narrow solver v2 for Cycle 24 Increment 4: closes the
last 4 curve crossings from the v1 checkpoint with
gap-insertion, teleport, full-route and cluster-spread
phases. Reuses solve_narrow_inc4 helpers (import runs its
model build only; main is guarded)."""
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import solve_narrow_inc4 as sv

T0 = time.time()
labels, kinds, nedges, nmet, W = (sv.labels, sv.kinds,
                                   sv.nedges, sv.nmet, sv.W)
State = sv.State


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def trial_score_full(st_, trial, movers):
    """Trial score re-routing affected edges with the
    full route_edge search (coarse scoring can overstate
    pairs and reject moves the emit routing accepts)."""
    ti = dict(st_.infl)
    for nid in movers:
        ti[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, nmet))
    mset = set(movers)
    tp = st_.pairs
    tr = dict(st_.routed)
    for (frm, to, _label, dep_id) in nedges:
        key = (frm, to, dep_id)
        affected = (frm in mset or to in mset
                    or mset.intersection(
                        st_.blockers.get(key, [])))
        if not affected:
            c0 = st_.routed[key]
            q0, q1 = trial[frm], trial[to]
            near = (min(q0[0], c0[0], q1[0]) - 60,
                    min(q0[1], c0[1], q1[1]) - 60,
                    max(q0[0], c0[0], q1[0]) + 60,
                    max(q0[1], c0[1], q1[1]) + 60)
            affected = any(
                gl.boxes_overlap(st_.infl[nid], near) or
                gl.boxes_overlap(ti[nid], near)
                for nid in movers)
        if not affected:
            continue
        foreign = {n2: bb for n2, bb in ti.items()
                   if n2 not in (frm, to)}
        rc = gl.route_edge(trial[frm], trial[to], trial,
                           {frm, to}, ti)
        bl = gl._edge_blockers(trial[frm], rc, trial[to],
                               foreign)
        tp += len(bl) - st_.contrib.get(key, 0)
        tr[key] = rc
    return tp, tr, ti


def accept_full(st_, trial, movers):
    tp, tr, ti = trial_score_full(st_, trial, movers)
    if tp < st_.pairs:
        st_.pos = trial
        st_.routed, st_.infl = tr, ti
        st_.pairs, st_.detail = gl._pairs_for(
            st_.pos, st_.routed, st_.infl, nedges)
        st_.contrib, st_.blockers = sv.blocker_maps(st_.detail)
        return True
    return False


def involved(st_):
    s = set()
    for (frm, to, _d, blk) in st_.detail:
        s.update((frm, to, blk))
    return sorted(s)


def gap_phase(st_):
    ys = sorted({round(y) for _x, y in st_.pos.values()})
    mids = [(a + b) / 2 for a, b in zip(ys, ys[1:])]
    best = None
    for y0 in mids:
        for g in (60, 120, 200, 320, 480, 720):
            trial = {nid: (x, y + g if y > y0 else y)
                     for nid, (x, y) in st_.pos.items()}
            cand = State(trial, st_.h + g)
            if cand.pairs < st_.pairs and (
                    best is None or cand.pairs < best[0]):
                best = (cand.pairs, trial, st_.h + g, y0, g)
    if best is None:
        return False
    _p, trial, h2, y0, g = best
    st_.pos, st_.h = trial, h2
    st_.reroute()
    log(f"gap y0={y0} g={g}: pairs -> {st_.pairs}")
    return True


def teleport_phase(st_):
    moved_any = False
    for nid in involved(st_):
        best = None
        x0, y0 = st_.pos[nid]
        for x in range(40, 521, 20):
            for y in range(60, int(st_.h) - 40, 40):
                if abs(x - x0) < 1 and abs(y - y0) < 1:
                    continue
                trial = dict(st_.pos)
                trial[nid] = (float(x), float(y))
                if not st_.clean(trial, nid):
                    continue
                tp, _tr, _ti, _tb = sv.trial_score(
                    trial, st_.routed, st_.infl, st_.pairs,
                    st_.contrib, st_.blockers, [nid])
                if tp < st_.pairs and (best is None
                                       or tp < best[0]):
                    best = (tp, trial)
        if best is not None:
            st_.pos = best[1]
            st_.reroute()
            moved_any = True
            log(f"teleport {nid}: pairs -> {st_.pairs} "
                f"at {st_.pos[nid]}")
            sv.checkpoint(st_)
            if st_.pairs == 0:
                break
    return moved_any


def full_route_phase(st_):
    grid = sorted([(dx, dy) for dx in range(-240, 241, 20)
                   for dy in range(-1200, 1201, 40)
                   if (dx, dy) != (0, 0)],
                  key=lambda s: (abs(s[0]) + abs(s[1]), s))
    for (frm, to, _d, blk) in list(st_.detail):
        for nid in (blk, frm, to):
            x0, y0 = st_.pos[nid]
            for dx, dy in grid:
                trial = dict(st_.pos)
                trial[nid] = (x0 + dx, y0 + dy)
                if st_.clean(trial, nid) and \
                        accept_full(st_, trial, [nid]):
                    log(f"full-route move {nid} "
                        f"({dx},{dy}): pairs -> {st_.pairs}")
                    return True
    return False


def spread_phase(st_, centre="c-prime"):
    cy = st_.pos[centre][1]
    band = [nid for nid, (_x, y) in st_.pos.items()
            if abs(y - cy) < 1000]
    for f in (1.4, 1.8, 2.4, 3.0):
        trial = dict(st_.pos)
        for nid in band:
            x, y = trial[nid]
            trial[nid] = (x, cy + (y - cy) * f)
        h2 = st_.h + max(0.0, max(y for _x, y in
                                  trial.values()) - st_.h + 200)
        cand = State(trial, h2)
        log(f"spread x{f}: pairs {st_.pairs} -> {cand.pairs}")
        if cand.pairs < st_.pairs:
            st_.pos, st_.h = cand.pos, cand.h
            st_.reroute()
            return True
    return False


def anneal2(st_, seed, steps=3000):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos, best_pairs = dict(st_.pos), st_.pairs
    inv = involved(st_)
    for _ in range(steps):
        if st_.pairs == 0:
            break
        nid = rng.choice(inv)
        if rng.random() < 0.5:
            trial = dict(st_.pos)
            trial[nid] = (float(rng.randrange(40, 521, 20)),
                          float(rng.randrange(
                              60, int(st_.h) - 40, 40)))
        else:
            trial = dict(st_.pos)
            trial[nid] = (st_.pos[nid][0]
                          + rng.randrange(-160, 161, 20),
                          st_.pos[nid][1]
                          + rng.randrange(-800, 801, 20))
        if not st_.clean(trial, nid):
            continue
        tp, tr, ti, _tb = sv.trial_score(
            trial, st_.routed, st_.infl, st_.pairs,
            st_.contrib, st_.blockers, [nid])
        if tp <= st_.pairs or (tp == st_.pairs + 1
                               and rng.random() < 0.3):
            st_.pos = trial
            st_.routed, st_.infl = tr, ti
            st_.pairs, st_.detail = gl._pairs_for(
                st_.pos, st_.routed, st_.infl, nedges)
            st_.contrib, st_.blockers = sv.blocker_maps(
                st_.detail)
            inv = involved(st_)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
                sv.checkpoint(st_)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal2 seed={seed}: stall={stall} best={best_pairs}")
    return best_pairs < stall


def emit_phase(st_):
    """Pairs are 0 but emit hard > 0 (edge-label d/e):
    single moves scored by full emit."""
    _c, rep0 = sv.emit_verify(st_.pos, st_.h)
    if rep0["hard"] == 0:
        return True
    grid = [(dx, dy) for dx in range(-120, 121, 20)
            for dy in range(-240, 241, 20) if (dx, dy) != (0, 0)]
    for nid in involved(st_) or sorted(st_.pos):
        x0, y0 = st_.pos[nid]
        for dx, dy in grid:
            trial = dict(st_.pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if not st_.clean(trial, nid):
                continue
            cand = State(trial, st_.h)
            if cand.pairs > 0:
                continue
            _c, rep = sv.emit_verify(cand.pos, cand.h)
            if sv.score(rep) < sv.score(rep0):
                st_.pos = cand.pos
                st_.reroute()
                log(f"emit-phase move {nid} ({dx},{dy}): "
                    f"hard -> {rep['hard']}")
                return rep["hard"] == 0
    return False


def main():
    ck = json.loads(sv.CKPT.read_text(encoding="utf-8"))
    pos = {k: tuple(v) for k, v in ck["pos"].items()}
    st_ = State(pos, ck["h"])
    log("start pairs=", st_.pairs, "detail=", st_.detail)
    sv.BEST["pairs"] = st_.pairs
    seed = 987654
    rnd = 0
    while st_.pairs > 0 and rnd < 12:
        rnd += 1
        moved = gap_phase(st_)
        if not moved and st_.pairs > 0:
            moved = teleport_phase(st_)
        if not moved and st_.pairs > 0:
            moved = full_route_phase(st_)
        if not moved and st_.pairs > 0:
            moved = spread_phase(st_)
        if not moved and st_.pairs > 0:
            moved = sv.single_phase(
                st_, sorted([(dx, dy)
                             for dx in range(-160, 161, 20)
                             for dy in range(-800, 801, 32)
                             if (dx, dy) != (0, 0)],
                            key=lambda s: (abs(s[0])
                                           + abs(s[1]), s)))
        if not moved and st_.pairs > 0:
            seed += 7919
            moved = anneal2(st_, seed)
        log(f"v2 round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        sv.checkpoint(st_)
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] > 0 and st_.pairs == 0:
        for _ in range(6):
            if emit_phase(st_):
                break
        cand, rep = sv.emit_verify(st_.pos, st_.h)
        log("after emit-phase hard=", rep["hard"],
            rep["counts"])
    if rep["hard"] == 0:
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED narrow hard=0 h=", st_.h)
    else:
        log("NOT SOLVED pairs=", st_.pairs,
            "detail=", st_.detail)
        sv.checkpoint(st_)


if __name__ == "__main__":
    main()

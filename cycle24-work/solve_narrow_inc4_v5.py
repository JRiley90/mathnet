#!/usr/bin/env python3
"""Narrow solver v5 for Cycle 24 Increment 4.

From the v4 pairs=3 state (harmonic teleported), search
with FULL route_edge trial scoring (coarse scoring
overstates crossings and rejects moves the emit routing
accepts). Movers exclude c-prime and chebyshev-bounds.
Checkpoint written only on verified hard == 0."""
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
import solve_narrow_inc4_v2 as sv2
import solve_narrow_inc4_v4 as sv4

T0 = time.time()
State = sv.State
labels, kinds, nedges, nmet, W = (sv.labels, sv.kinds,
                                   sv.nedges, sv.nmet, sv.W)
FROZEN = sv4.FROZEN


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def movers(st_):
    blk = [d[3] for d in st_.detail]
    ends = []
    for (f, t, _d, _b) in st_.detail:
        ends += [f, t]
    nbrs = {}
    for (f, t, _l, _d) in nedges:
        nbrs.setdefault(f, []).append(t)
        nbrs.setdefault(t, []).append(f)
    extra = []
    for nid in blk + ends:
        extra += nbrs.get(nid, [])
    seen, out = set(), []
    for nid in blk + ends + extra:
        if nid not in seen and nid not in FROZEN:
            seen.add(nid)
            out.append(nid)
    return out


def full_single(st_):
    grid = sorted([(dx, dy) for dx in range(-240, 241, 20)
                   for dy in range(-1600, 1601, 20)
                   if (dx, dy) != (0, 0)],
                  key=lambda s: (abs(s[0]) + abs(s[1]), s))
    for nid in movers(st_):
        x0, y0 = st_.pos[nid]
        for dx, dy in grid:
            trial = dict(st_.pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if not st_.clean(trial, nid):
                continue
            tp_c, _a, _b, _c = sv.trial_score(
                trial, st_.routed, st_.infl, st_.pairs,
                st_.contrib, st_.blockers, [nid])
            if tp_c > st_.pairs + 1:
                continue
            if sv2.accept_full(st_, trial, [nid]):
                log(f"full-single {nid} ({dx},{dy}): "
                    f"pairs -> {st_.pairs}")
                return True
    return False


def full_teleport(st_):
    for nid in movers(st_):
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
                tp_c, _a, _b, _c = sv.trial_score(
                    trial, st_.routed, st_.infl, st_.pairs,
                    st_.contrib, st_.blockers, [nid])
                if tp_c > st_.pairs + 1:
                    continue
                tp, _tr, _ti = sv2.trial_score_full(
                    st_, trial, [nid])
                if tp < st_.pairs and (best is None
                                       or tp < best[0]):
                    best = (tp, trial)
                    if tp == 0:
                        break
            if best is not None and best[0] == 0:
                break
        if best is not None:
            st_.pos = best[1]
            st_.reroute()
            log(f"full-teleport {nid}: pairs -> {st_.pairs} "
                f"at {st_.pos[nid]}")
            return True
    return False


def full_pair(st_):
    for (frm, to, _d, blk) in list(st_.detail):
        for n1, n2 in ((blk, frm), (blk, to), (frm, to)):
            if n1 in FROZEN or n2 in FROZEN or n1 == n2:
                continue
            x1, y1 = st_.pos[n1]
            x2, y2 = st_.pos[n2]
            for dy1 in (-320, -160, -80, -40, 0, 40, 80,
                        160, 320):
                for dy2 in (-320, -160, -80, -40, 0, 40,
                            80, 160, 320):
                    if dy1 == 0 and dy2 == 0:
                        continue
                    for dx1 in (-80, -40, 0, 40, 80):
                        for dx2 in (-80, -40, 0, 40, 80):
                            trial = dict(st_.pos)
                            trial[n1] = (x1 + dx1, y1 + dy1)
                            trial[n2] = (x2 + dx2, y2 + dy2)
                            if not st_.clean(trial, n1):
                                continue
                            if not st_.clean(trial, n2):
                                continue
                            if sv2.accept_full(
                                    st_, trial, [n1, n2]):
                                log(f"full-pair {n1}+{n2}: "
                                    f"pairs -> {st_.pairs}")
                                return True
    return False


def anneal_full(st_, seed, steps=1500):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos, best_pairs = dict(st_.pos), st_.pairs
    mv = movers(st_)
    for _ in range(steps):
        if st_.pairs == 0:
            break
        nid = rng.choice(mv)
        trial = dict(st_.pos)
        if rng.random() < 0.5:
            trial[nid] = (float(rng.randrange(40, 521, 20)),
                          float(rng.randrange(
                              60, int(st_.h) - 40, 40)))
        else:
            trial[nid] = (st_.pos[nid][0]
                          + rng.randrange(-200, 201, 20),
                          st_.pos[nid][1]
                          + rng.randrange(-1000, 1001, 20))
        if not st_.clean(trial, nid):
            continue
        tp_c, _a, _b, _c = sv.trial_score(
            trial, st_.routed, st_.infl, st_.pairs,
            st_.contrib, st_.blockers, [nid])
        if tp_c > st_.pairs + 1:
            continue
        tp, tr, ti = sv2.trial_score_full(st_, trial, [nid])
        if tp <= st_.pairs or (tp == st_.pairs + 1
                               and rng.random() < 0.3):
            st_.pos = trial
            st_.routed, st_.infl = tr, ti
            st_.pairs, st_.detail = gl._pairs_for(
                st_.pos, st_.routed, st_.infl, nedges)
            st_.contrib, st_.blockers = sv.blocker_maps(
                st_.detail)
            mv = movers(st_)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal_full seed={seed}: stall={stall} "
        f"best={best_pairs}")
    return best_pairs < stall


def main():
    st_ = sv4.reconstruct_pairs4()
    # v4 round 1: harmonic teleport (220, 6740) -> pairs 3
    trial = dict(st_.pos)
    trial["harmonic"] = (220.0, 6740.0)
    assert st_.clean(trial, "harmonic")
    st_.pos = trial
    st_.reroute()
    log("pairs3 state pairs=", st_.pairs,
        "detail=", st_.detail)
    seed = 24680
    rnd = 0
    while st_.pairs > 0 and rnd < 12:
        rnd += 1
        moved = sv2.gap_phase(st_)
        if not moved and st_.pairs > 0:
            moved = full_single(st_)
        if not moved and st_.pairs > 0:
            moved = full_teleport(st_)
        if not moved and st_.pairs > 0:
            moved = full_pair(st_)
        if not moved and st_.pairs > 0:
            seed += 7919
            moved = anneal_full(st_, seed)
        log(f"v5 round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED (v5) narrow hard=0 h=", st_.h)
        for nid in ("c-prime", "chebyshev-bounds",
                    "prime-number-theorem",
                    "dirichlet-theorem", "harmonic",
                    "c-div"):
            log(nid, st_.pos[nid])
    else:
        log("v5 did not solve; v3 checkpoint stands")


if __name__ == "__main__":
    main()

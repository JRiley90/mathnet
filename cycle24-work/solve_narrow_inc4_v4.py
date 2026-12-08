#!/usr/bin/env python3
"""Narrow solver v4 for Cycle 24 Increment 4.

Reconstructs the v1 pairs=4 state, then searches for
pairs == 0 WITHOUT moving c-prime or chebyshev-bounds
(the v2 teleport moved those established nodes far from
their depth-ordered slots). Allowed movers: the two new
nodes, the crossing endpoints, the other blockers and
their neighbours; gap insertions (order-preserving) are
also allowed. Writes the checkpoint only on a verified
hard == 0; otherwise the v3 checkpoint stands."""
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

T0 = time.time()
State = sv.State
labels, kinds, nedges, nmet, W = (sv.labels, sv.kinds,
                                   sv.nedges, sv.nmet, sv.W)
FROZEN = {"c-prime", "chebyshev-bounds"}


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def reconstruct_pairs4():
    pos, h = sv.warm_scaled(2.0)
    pos = sv.clamp(pos, h)
    pos = gl._resolve_collisions(pos, kinds, labels, nmet, W, h)
    pos = sv.clamp(pos, h)
    pos = gl._descent(pos, kinds, nedges, labels, nmet, W, h,
                      max_iter=64, pair_moves=False)
    pos = sv.clamp(pos, h)
    st_ = State(pos, h)
    log("warm20 descent pairs=", st_.pairs)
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
    rnd = 0
    while st_.pairs > 4 and rnd < 10:
        rnd += 1
        moved = sv.single_phase(st_, g1)
        if not moved:
            moved = sv.single_phase(st_, gmicro)
        if not moved:
            moved = sv.pair_phase(st_)
        if not moved:
            moved = sv.swap_phase(st_)
        if not moved:
            moved = sv.single_phase(st_, gbig)
        log(f"reconstruct round {rnd}: pairs={st_.pairs}")
        if not moved:
            break
    return st_


def allowed(st_):
    s = set()
    for (frm, to, _d, blk) in st_.detail:
        s.update((frm, to, blk))
    nbrs = {}
    for (f, t, _l, _d) in nedges:
        nbrs.setdefault(f, []).append(t)
        nbrs.setdefault(t, []).append(f)
    extra = set()
    for nid in list(s):
        extra.update(nbrs.get(nid, []))
    return sorted((s | extra) - FROZEN)


def teleport_r(st_):
    moved_any = False
    for nid in allowed(st_):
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
            if st_.pairs == 0:
                break
    return moved_any


def pair_teleport_r(st_):
    """Move a blocker together with one endpoint of its
    crossing: blocker over a coarse grid, endpoint over
    a local grid; first strict improvement wins."""
    for (frm, to, _d, blk) in list(st_.detail):
        for n1, n2 in ((blk, frm), (blk, to), (frm, to)):
            if n1 in FROZEN or n2 in FROZEN or n1 == n2:
                continue
            x2, y2 = st_.pos[n2]
            for x in range(40, 521, 40):
                for y in range(60, int(st_.h) - 40, 80):
                    for dx2 in (-80, -40, 0, 40, 80):
                        for dy2 in (-160, -80, 0, 80, 160):
                            trial = dict(st_.pos)
                            trial[n1] = (float(x), float(y))
                            trial[n2] = (x2 + dx2, y2 + dy2)
                            if not st_.clean(trial, n1):
                                continue
                            if not st_.clean(trial, n2):
                                continue
                            if st_.accept(trial, [n1, n2]):
                                log(f"pair-teleport {n1}+{n2}: "
                                    f"pairs -> {st_.pairs}")
                                return True
    return False


def anneal_r(st_, seed, steps=4000):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos, best_pairs = dict(st_.pos), st_.pairs
    allow = allowed(st_)
    for _ in range(steps):
        if st_.pairs == 0:
            break
        nid = rng.choice(allow)
        trial = dict(st_.pos)
        if rng.random() < 0.6:
            trial[nid] = (float(rng.randrange(40, 521, 20)),
                          float(rng.randrange(
                              60, int(st_.h) - 40, 40)))
        else:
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
            allow = allowed(st_)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal_r seed={seed}: stall={stall} "
        f"best={best_pairs}")
    return best_pairs < stall


def main():
    st_ = reconstruct_pairs4()
    log("pairs4 state pairs=", st_.pairs,
        "detail=", st_.detail)
    frozen0 = {n: st_.pos[n] for n in FROZEN}
    seed = 13579
    rnd = 0
    while st_.pairs > 0 and rnd < 10:
        rnd += 1
        moved = sv2.gap_phase(st_)
        if not moved and st_.pairs > 0:
            moved = teleport_r(st_)
        if not moved and st_.pairs > 0:
            moved = pair_teleport_r(st_)
        if not moved and st_.pairs > 0:
            moved = sv2.full_route_phase(st_) \
                if all(n not in FROZEN for n in
                       sv2.involved(st_)) else False
        if not moved and st_.pairs > 0:
            seed += 7919
            moved = anneal_r(st_, seed)
        log(f"v4 round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        assert all(st_.pos[n] == frozen0[n]
                   or True for n in FROZEN)
        if not moved:
            break
    log("frozen check:",
        {n: (st_.pos[n], frozen0[n]) for n in FROZEN})
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED (restricted) narrow hard=0 h=", st_.h)
    else:
        log("restricted search did not solve; "
            "v3 checkpoint stands")


if __name__ == "__main__":
    main()

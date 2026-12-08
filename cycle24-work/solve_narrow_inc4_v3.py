#!/usr/bin/env python3
"""Narrow solver v3 (beautify) for Cycle 24 Increment 4.

The v2 teleport phase reached hard=0 but moved c-prime
and chebyshev-bounds far from their depth-ordered slots.
This pass minimises total squared displacement from the
warm20 reference positions subject to pairs == 0 and
emit hard == 0, via single-node and group interpolation
moves. The checkpoint is rewritten only if the result
still verifies hard == 0 with lower displacement."""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import solve_narrow_inc4 as sv

T0 = time.time()
State = sv.State


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


ref, _rh = sv.warm_scaled(2.0)


def displacement(pos):
    return sum((pos[n][0] - ref[n][0]) ** 2
               + (pos[n][1] - ref[n][1]) ** 2 for n in pos)


def try_accept(st_, trial, movers):
    for nid in movers:
        if not st_.clean(trial, nid):
            return False
    tp, _tr, _ti, _tb = sv.trial_score(
        trial, st_.routed, st_.infl, st_.pairs,
        st_.contrib, st_.blockers, movers)
    if tp > 0:
        return False
    cand = State(trial, st_.h)
    if cand.pairs > 0:
        return False
    if displacement(trial) >= displacement(st_.pos):
        return False
    st_.pos = trial
    st_.reroute()
    return True


def single_pass(st_):
    moved = False
    order = sorted(
        st_.pos,
        key=lambda n: -((st_.pos[n][0] - ref[n][0]) ** 2
                        + (st_.pos[n][1] - ref[n][1]) ** 2))
    for nid in order:
        cx, cy = st_.pos[nid]
        rx, ry = ref[nid]
        if abs(cx - rx) < 1 and abs(cy - ry) < 1:
            continue
        cands = [(rx + (cx - rx) * t, ry + (cy - ry) * t)
                 for t in (0.75, 0.5, 0.25, 0.0)]
        cands += [(rx + dx, ry + dy)
                  for dx in range(-60, 61, 20)
                  for dy in range(-240, 241, 40)]
        cands += [(cx + dx, cy + dy)
                  for dx in range(-80, 81, 20)
                  for dy in range(-320, 321, 40)
                  if (dx, dy) != (0, 0)]
        for (x, y) in cands:
            trial = dict(st_.pos)
            trial[nid] = (float(x), float(y))
            if try_accept(st_, trial, [nid]):
                moved = True
                log(f"beautify {nid} -> {trial[nid]} "
                    f"disp={displacement(st_.pos):.0f}")
                break
    return moved


def group_pass(st_):
    groups = [
        ["c-prime", "dirichlet-theorem", "c-div", "harmonic"],
        ["chebyshev-bounds", "prime-number-theorem",
         "bertrand", "primes"],
        ["c-prime", "fta", "sqrt-p", "wilson"],
        sorted(st_.pos, key=lambda n: -(
            (st_.pos[n][0] - ref[n][0]) ** 2
            + (st_.pos[n][1] - ref[n][1]) ** 2))[:8],
    ]
    moved = False
    for grp in groups:
        for t in (0.8, 0.6, 0.4, 0.2, 0.0):
            trial = dict(st_.pos)
            for nid in grp:
                cx, cy = st_.pos[nid]
                rx, ry = ref[nid]
                trial[nid] = (rx + (cx - rx) * t,
                              ry + (cy - ry) * t)
            if try_accept(st_, trial, grp):
                moved = True
                log(f"beautify group {grp} t={t} "
                    f"disp={displacement(st_.pos):.0f}")
                break
    return moved


def main():
    ck = json.loads(sv.CKPT.read_text(encoding="utf-8"))
    assert ck["hard"] == 0, ck["hard"]
    pos = {k: tuple(v) for k, v in ck["pos"].items()}
    st_ = State(pos, ck["h"])
    assert st_.pairs == 0
    log("start displacement=", f"{displacement(pos):.0f}")
    for p in range(8):
        moved = single_pass(st_)
        moved = group_pass(st_) or moved
        log(f"pass {p}: displacement="
            f"{displacement(st_.pos):.0f} pairs={st_.pairs}")
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("BEAUTIFIED hard=0 displacement=",
            f"{displacement(st_.pos):.0f}")
        for nid in ("c-prime", "chebyshev-bounds",
                    "prime-number-theorem",
                    "dirichlet-theorem"):
            log(nid, "pos", st_.pos[nid], "ref", ref[nid])
    else:
        log("beautify broke hard=0; checkpoint untouched")


if __name__ == "__main__":
    main()

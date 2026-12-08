#!/usr/bin/env python3
"""Narrow solver v6 (beautify harmonic) for Inc 4.

v5 solved hard=0 but harmonic sits teleported at
(220, 6740). Move harmonic (and c-div) back toward
their pairs=4 slots subject to full-route pairs == 0,
with pair moves harmonic+wilson / harmonic+PNT.
Checkpoint rewritten only on verified hard == 0."""
import json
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
REF = {"harmonic": (369.0, 1634.0), "c-div": (160.0, 692.0),
       "prime-number-theorem": (175.0, 1671.0),
       "dirichlet-theorem": (175.0, 2375.0)}


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def disp(pos):
    return sum((pos[n][0] - REF[n][0]) ** 2
               + (pos[n][1] - REF[n][1]) ** 2 for n in REF)


def try_accept(st_, trial, movers):
    for nid in movers:
        if not st_.clean(trial, nid):
            return False
    tp, _tr, _ti = sv2.trial_score_full(st_, trial, movers)
    if tp > 0:
        return False
    cand = State(trial, st_.h)
    if cand.pairs > 0:
        return False
    if disp(trial) >= disp(st_.pos):
        return False
    st_.pos = trial
    st_.reroute()
    return True


def main():
    ck = json.loads(sv.CKPT.read_text(encoding="utf-8"))
    assert ck["hard"] == 0
    pos = {k: tuple(v) for k, v in ck["pos"].items()}
    st_ = State(pos, ck["h"])
    assert st_.pairs == 0
    log("start disp=", f"{disp(pos):.0f}")
    for p in range(6):
        moved = False
        # single-node beautify for REF nodes
        for nid in REF:
            cx, cy = st_.pos[nid]
            rx, ry = REF[nid]
            cands = [(rx + (cx - rx) * t, ry + (cy - ry) * t)
                     for t in (0.75, 0.5, 0.25, 0.0)]
            cands += [(float(x), float(y))
                      for x in range(120, 501, 20)
                      for y in range(1200, 2401, 40)]
            cands += [(cx + dx, cy + dy)
                      for dx in range(-120, 121, 20)
                      for dy in range(-600, 601, 40)
                      if (dx, dy) != (0, 0)]
            cands.sort(key=lambda c: (c[0] - rx) ** 2
                       + (c[1] - ry) ** 2)
            for (x, y) in cands:
                trial = dict(st_.pos)
                trial[nid] = (x, y)
                if try_accept(st_, trial, [nid]):
                    moved = True
                    log(f"beautify {nid} -> {(x, y)} "
                        f"disp={disp(st_.pos):.0f}")
                    break
        # pair beautify: harmonic with wilson / PNT / sum
        hx, hy = st_.pos["harmonic"]
        rx, ry = REF["harmonic"]
        for other in ("wilson", "prime-number-theorem",
                      "sum", "primes"):
            ox, oy = st_.pos[other]
            done = False
            for t in (0.5, 0.25, 0.0):
                for dy in (-240, -160, -80, -40, 0, 40, 80,
                           160, 240):
                    for dx in (-80, -40, 0, 40, 80):
                        trial = dict(st_.pos)
                        trial["harmonic"] = (
                            rx + (hx - rx) * t,
                            ry + (hy - ry) * t)
                        trial[other] = (ox + dx, oy + dy)
                        if try_accept(st_, trial,
                                      ["harmonic", other]):
                            moved = True
                            done = True
                            log(f"beautify harmonic+{other} "
                                f"t={t} disp="
                                f"{disp(st_.pos):.0f}")
                            break
                    if done:
                        break
                if done:
                    break
        log(f"pass {p}: disp={disp(st_.pos):.0f} "
            f"pairs={st_.pairs}")
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("BEAUTIFIED v6 hard=0")
        for nid in REF:
            log(nid, st_.pos[nid], "ref", REF[nid])
    else:
        log("v6 broke hard=0; checkpoint untouched")


if __name__ == "__main__":
    main()

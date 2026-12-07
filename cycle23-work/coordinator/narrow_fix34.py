#!/usr/bin/env python3
"""Cycle 23 narrow-layout repair at 34 theorems (v2,
incremental routing).

Descent stalls at f=5. Targeted per-crossing shifts;
each trial re-routes only edges incident to the moved
node or whose endpoint-segment bounding box intersects
the moved node's old/new inflated label box (a superset
of edges whose route can change), then re-scores pairs.
Full verify_geometry confirms every accepted move.
Deterministic. Prints winning shifts for encoding in
graph_layout.compute_layout.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "model"))
import graph_layout as gl  # noqa: E402


def score(rep):
    c = rep["counts"]
    return (c["a_outside"] + c["b_overlap"] + c["c_core"]
            + c["d_edge_label"] + c["e_edge_overlap"],
            c["f_curve_crossings"])


def seg_bbox(p0, p1, pad=60):
    return (min(p0[0], p1[0]) - pad, min(p0[1], p1[1]) - pad,
            max(p0[0], p1[0]) + pad, max(p0[1], p1[1]) + pad)


def intersects(a, b):
    return not (a[2] < b[0] or b[2] < a[0]
                or a[3] < b[1] or b[3] < a[1])


def main():
    m = json.loads((ROOT / "model/mathnet-model-v1.json")
                   .read_text())
    labels = gl.resolve_labels(m, None)
    depths = gl.compute_depths(m)
    kinds = gl.node_kinds(m)
    nedges = gl.model_edges(m, narrow=True)
    nm = gl.METRICS["narrow"]
    narrow = gl._narrow_once(m, labels, depths, kinds)
    npos = {nid: (n["x"], n["y"])
            for nid, n in narrow["nodes"].items()}
    t0 = time.time()
    npos = gl._descent(npos, kinds, nedges, labels, nm,
                       gl.N_W, narrow["h"], max_iter=48,
                       pair_moves=True, route_budget=None)
    print("descent done", round(time.time() - t0, 1),
          flush=True)

    def full(p):
        placed = gl.place_edge_labels(nedges, p, kinds,
                                      labels, nm, gl.N_W,
                                      narrow["h"])
        cand = gl._emit(p, kinds, nedges, placed, gl.N_W,
                        narrow["h"], "narrow")
        return gl.verify_geometry(cand, labels)

    rep = full(npos)
    print("after descent", rep["counts"], flush=True)
    best = score(rep)
    routed, infl = gl._route_all(npos, kinds, nedges,
                                 labels, nm)
    pairs, detail = gl._pairs_for(npos, routed, infl,
                                  nedges)
    shifts = [(dx, dy)
              for dx in (-160, -120, -80, -40, -20, 20, 40,
                         80, 120, 160)
              for dy in (-96, -64, -32, -16, 0, 16, 32,
                         64, 96)]
    wins = []
    for rnd in range(10):
        print("round", rnd, "pairs", pairs, detail,
              flush=True)
        if pairs == 0:
            break
        improved = False
        for (frm, to, dep, blocker) in detail:
            for nid in (blocker, frm, to):
                x0, y0 = npos[nid]
                old_box = infl[nid]
                for dx, dy in shifts:
                    trial = dict(npos)
                    trial[nid] = (x0 + dx, y0 + dy)
                    new_box = gl.inflate(gl.combined_box(
                        nid, x0 + dx, y0 + dy, kinds[nid],
                        labels, nm))
                    tinfl = dict(infl)
                    tinfl[nid] = new_box
                    trouted = dict(routed)
                    for (f2, t2, _l2, d2) in nedges:
                        if nid in (f2, t2) or intersects(
                                seg_bbox(trial[f2],
                                         trial[t2]),
                                old_box) or intersects(
                                seg_bbox(trial[f2],
                                         trial[t2]),
                                new_box):
                            trouted[(f2, t2, d2)] = \
                                gl.route_edge(
                                    trial[f2], trial[t2],
                                    trial, {f2, t2},
                                    tinfl)
                    tp, _td = gl._pairs_for(trial, trouted,
                                            tinfl, nedges)
                    if tp >= pairs:
                        continue
                    crep = full(trial)
                    if score(crep)[0] == 0 and \
                            score(crep) < best:
                        best = score(crep)
                        npos = trial
                        routed, infl = trouted, tinfl
                        pairs = tp
                        improved = True
                        wins.append((nid, dx, dy))
                        print(" improve", nid, dx, dy,
                              crep["counts"],
                              round(time.time() - t0, 1),
                              flush=True)
                        break
                if improved:
                    break
            if improved:
                break
        if not improved:
            print("stalled", flush=True)
            break
        routed, infl = gl._route_all(npos, kinds, nedges,
                                     labels, nm)
        pairs, detail = gl._pairs_for(npos, routed, infl,
                                      nedges)
    print("final", full(npos)["counts"], "wins", wins,
          flush=True)
    out = ROOT / "cycle23-work/coordinator/npos34.json"
    out.write_text(json.dumps(
        {k: list(v) for k, v in npos.items()}))
    print("wrote", out)


if __name__ == "__main__":
    main()

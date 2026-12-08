"""Targeted repair of the last desktop f-curve crossing.

Loads the staged (in-memory) Increment 3 model exactly as
stage_inc3.main builds it, loads the desktop checkpoint
positions (hard=1), identifies the single crossing, and
searches node moves scored with FULL route_edge re-routing
of affected edges (the stage repair loop scores trials with
coarse routing, which can reject moves that full routing
would accept). On hard == 0 (verified via place_edge_labels
+ _emit + verify_geometry) rewrites the checkpoint so the
staging run resumes from the clean layout.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cycle24-work"))
sys.path.insert(0, str(ROOT / "model"))
import stage_inc3 as st
import graph_layout as gl

m = st.load()
assert len(m["theorems"]) == 34
st.add_contributors(m)
st.add_sources(m)
st.add_ftc(m)
st.add_euler(m)
st.add_basel(m)
st.add_sigma(m)
st.add_chebyshev(m)
st.add_bertrand(m)
st.add_dependencies(m)
st.add_pathways(m)
st.update_scope(m)
st.refresh_comp(m)
st.set_env_pin(m)
print("staged in memory:", len(m["theorems"]), "theorems")

labels = gl.resolve_labels(m, None)
kinds = gl.node_kinds(m)
edges = gl.model_edges(m, narrow=False)
met = gl.METRICS["desktop"]

ck_path = ROOT / "cycle24-work" / "layout-checkpoint-desktop.json"
ck = json.loads(ck_path.read_text(encoding="utf-8"))
pos = {k: tuple(v) for k, v in ck["pos"].items()}
w, h = ck["w"], ck["h"]
print("checkpoint hard", ck["hard"], "w", w, "h", h)


def emit_verify(p):
    placed = gl.place_edge_labels(edges, p, kinds, labels, met, w, h)
    cand = gl._emit(p, kinds, edges, placed, w, h, "desktop")
    return cand, gl.verify_geometry(cand, labels)


def clean(trial, nid):
    nx, ny = trial[nid]
    r = met["core_r"][kinds[nid]]
    b = gl.combined_box(nid, nx, ny, kinds[nid], labels, met)
    if b[0] < 0 or b[1] < 0 or b[2] > w or b[3] > h:
        return False
    if nx - r < 0 or ny - r < 0 or nx + r > w or ny + r > h:
        return False
    return not gl._label_violations(trial, kinds, labels, met, nid)


def edge_key(e):
    return (e[0], e[1], e[3])


def contrib_of(key, p, routed, infl):
    frm, to, _lbl, _dep = key[0], key[1], None, key[2]
    foreign = {n: b for n, b in infl.items() if n not in (frm, to)}
    return gl._edge_blockers(p[frm], routed[key], p[to], foreign)


routed, infl = gl._route_all(pos, kinds, edges, labels, met)
pairs, detail = gl._pairs_for(pos, routed, infl, edges)
print("start pairs", pairs, "detail", detail)
_cand, rep = emit_verify(pos)
print("start emit hard", rep["hard"], rep["counts"])


def trial_total(trial, movers):
    """Full-routing total pairs after moving `movers`."""
    boxes = dict(infl)
    for nid in movers:
        b = gl.combined_box(nid, trial[nid][0], trial[nid][1],
                            kinds[nid], labels, met)
        boxes[nid] = gl.inflate(b)
    affected = []
    for e in edges:
        frm, to = e[0], e[1]
        if frm in movers or to in movers:
            affected.append(e)
            continue
        c = routed[edge_key(e)]
        p0, p1 = pos[frm], pos[to]
        bb = (min(p0[0], c[0], p1[0]) - 4, min(p0[1], c[1], p1[1]) - 4,
              max(p0[0], c[0], p1[0]) + 4, max(p0[1], c[1], p1[1]) + 4)
        for nid in movers:
            for b in (infl[nid], boxes[nid]):
                if not (b[2] < bb[0] or bb[2] < b[0]
                        or b[3] < bb[1] or bb[3] < b[1]):
                    affected.append(e)
                    break
            else:
                continue
            break
    old_c = sum(len(contrib_of(edge_key(e), pos, routed, infl))
                for e in affected)
    new_routed = {}
    for e in affected:
        new_routed[edge_key(e)] = gl.route_edge(
            trial[e[0]], trial[e[1]], trial, {e[0], e[1]}, boxes)
    new_c = sum(len(contrib_of(edge_key(e), trial, new_routed, boxes))
                for e in affected)
    return pairs - old_c + new_c, new_routed, boxes


def apply_move(trial, movers, new_routed, boxes):
    global pos, routed, infl, pairs, detail
    pos = trial
    routed = dict(routed)
    routed.update(new_routed)
    infl = boxes
    pairs, detail = gl._pairs_for(pos, routed, infl, edges)
    print("applied move -> pairs", pairs, "detail", detail, flush=True)


MICRO = [(dx, dy) for dx in range(-72, 73, 4)
         for dy in range(-56, 57, 4) if (dx, dy) != (0, 0)]
MICRO.sort(key=lambda s: (abs(s[0]) + abs(s[1]), s))
FINE2 = [(dx, dy) for dx in range(-160, 161, 8)
         for dy in range(-96, 97, 8) if (dx, dy) != (0, 0)]
FINE2.sort(key=lambda s: (abs(s[0]) + abs(s[1]), s))


def movers_for(detail):
    mv = []
    for (frm, to, _dep, blk) in detail:
        for n in (blk, frm, to):
            if n not in mv:
                mv.append(n)
    # same-column neighbours of blockers (channel widening)
    for (frm, to, _dep, blk) in detail:
        bx, by = pos[blk]
        near = sorted(
            (abs(pos[n][1] - by), n) for n in pos
            if n not in mv and abs(pos[n][0] - bx) <= 90
            and abs(pos[n][1] - by) <= 260)
        for _d, n in near[:3]:
            mv.append(n)
    return mv


def search_single(shifts, label):
    best = None  # (total, manhattan, trial, movers, nr, boxes)
    for nid in movers_for(detail):
        ox, oy = pos[nid]
        for dx, dy in shifts:
            trial = dict(pos)
            trial[nid] = (ox + dx, oy + dy)
            if not clean(trial, nid):
                continue
            tot, nr, boxes = trial_total(trial, {nid})
            cand = (tot, abs(dx) + abs(dy))
            if best is None or cand < best[0]:
                best = (cand, trial, {nid}, nr, boxes, nid, (dx, dy))
                print(label, "best so far", cand, "mover", nid,
                      (dx, dy), flush=True)
                if tot == 0:
                    return best
    return best


def search_pair(label):
    best = None
    triples = []
    for (frm, to, _dep, blk) in detail:
        triples += [(blk, frm), (blk, to), (frm, to)]
    shifts = [(dx, dy) for dx in (-96, -64, -40, -24, -12, 12, 24, 40, 64, 96)
              for dy in (-48, -24, 0, 24, 48)]
    for a, b in triples:
        ax, ay = pos[a]
        bx, by = pos[b]
        for dxa, dya in shifts:
            for dxb, dyb in shifts:
                trial = dict(pos)
                trial[a] = (ax + dxa, ay + dya)
                trial[b] = (bx + dxb, by + dyb)
                if not clean(trial, a) or not clean(trial, b):
                    continue
                tot, nr, boxes = trial_total(trial, {a, b})
                cand = (tot, abs(dxa) + abs(dya) + abs(dxb) + abs(dyb))
                if best is None or cand < best[0]:
                    best = (cand, trial, {a, b}, nr, boxes, (a, b),
                            ((dxa, dya), (dxb, dyb)))
                    print(label, "best so far", cand, (a, b),
                          ((dxa, dya), (dxb, dyb)), flush=True)
                    if tot == 0:
                        return best
    return best


for rnd in range(6):
    if pairs == 0:
        break
    print("round", rnd, "pairs", pairs, "detail", detail, flush=True)
    best = search_single(MICRO, f"r{rnd}-micro")
    if best is None or best[0][0] >= pairs:
        b2 = search_single(FINE2, f"r{rnd}-wide")
        if b2 is not None and (best is None or b2[0] < best[0]):
            best = b2
    if best is None or best[0][0] >= pairs:
        b3 = search_pair(f"r{rnd}-pair")
        if b3 is not None and (best is None or b3[0] < best[0]):
            best = b3
    if best is None or best[0][0] >= pairs:
        print("NO IMPROVING MOVE in round", rnd)
        break
    _cand_key, trial, movers, nr, boxes, who, shift = best
    print("applying", who, shift, "-> total", _cand_key[0], flush=True)
    apply_move(trial, movers, nr, boxes)

_cand, rep = emit_verify(pos)
print("final emit hard", rep["hard"], rep["counts"])
print("final pairs", pairs, "detail", detail)
if rep["hard"] == 0:
    ck_path.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in pos.items()},
         "w": w, "h": h, "hard": rep["hard"],
         "counts": rep["counts"]}, ensure_ascii=False),
        encoding="utf-8")
    print("checkpoint rewritten with hard=0 layout")
else:
    print("NOT CLEAN — checkpoint left untouched")

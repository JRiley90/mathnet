"""Narrow-layout solver for Increment 3 (48 nodes, 560 wide).

The stage repair loop scores trials with coarse routing and
crawls at f~26. This solver mirrors the canonical Cycle 23
narrow repair (full route_edge re-routing, first-improvement,
confirmed by full verify_geometry) and adds two start
improvements the canonical _narrow_once lacks at 40 theorems:
barycenter reordering within the two field columns and a
row-pitch stretch. Writes layout-checkpoint-narrow.json on
every verified improvement; the staging run resumes from it.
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
print("staged in memory:", len(m["theorems"]), "theorems", flush=True)

labels = gl.resolve_labels(m, None)
kinds = gl.node_kinds(m)
depths = gl.compute_depths(m)
edges = gl.model_edges(m, narrow=True)
met = gl.METRICS["narrow"]
W = gl.N_W
CKPT = ROOT / "cycle24-work" / "layout-checkpoint-narrow.json"


def score(rep):
    return (rep["hard"] - rep["counts"]["f_curve_crossings"],
            rep["hard"])


def emit_verify(pos, h):
    placed = gl.place_edge_labels(edges, pos, kinds, labels, met, W, h)
    cand = gl._emit(pos, kinds, edges, placed, W, h, "narrow")
    return cand, gl.verify_geometry(cand, labels)


def clamp(pos, h):
    out = {}
    for nid, (x, y) in pos.items():
        b = gl.combined_box(nid, x, y, kinds[nid], labels, met)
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


def clean(trial, nid, h):
    nx, ny = trial[nid]
    r = met["core_r"][kinds[nid]]
    b = gl.combined_box(nid, nx, ny, kinds[nid], labels, met)
    if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > h:
        return False
    if nx - r < 0 or ny - r < 0 or nx + r > W or ny + r > h:
        return False
    return not gl._label_violations(trial, kinds, labels, met, nid)


def pairs_of(pos):
    routed, infl = gl._route_all(pos, kinds, edges, labels, met)
    p, d = gl._pairs_for(pos, routed, infl, edges)
    return p, d, routed, infl


def save_ckpt(pos, h, rep):
    CKPT.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in pos.items()},
         "w": W, "h": h, "hard": rep["hard"],
         "counts": rep["counts"]}, ensure_ascii=False),
        encoding="utf-8")
    print("checkpoint narrow hard=", rep["hard"], rep["counts"],
          flush=True)


# ---------- starts: canonical narrow + barycenter + stretch ----------
base = gl._narrow_once(m, labels, depths, kinds)
base_pos = {nid: (n["x"], n["y"]) for nid, n in base["nodes"].items()}
base_h = base["h"]
print("canon narrow h", base_h, flush=True)

thm_ids = [t["legacy_id"] for t in m["theorems"]]
col_x = sorted({base_pos[t][0] for t in thm_ids})
print("column x:", col_x, flush=True)
cols = {x: [t for t in thm_ids if base_pos[t][0] == x] for x in col_x}
y0 = min(base_pos[t][1] for t in thm_ids)
# row pitch from consecutive same-column ys
_ys = sorted(base_pos[t][1] for t in cols[col_x[0]])
pitch = min(b - a for a, b in zip(_ys, _ys[1:]) if b > a)
print("y0", y0, "pitch", pitch, flush=True)

nbrs = {nid: set() for nid in kinds}
for (frm, to, _lbl, _dep) in edges:
    nbrs[frm].add(to)
    nbrs[to].add(frm)


def barycenter(pos, stretch, sweeps=14):
    pos = dict(pos)
    order = {x: sorted(cols[x], key=lambda t: pos[t][1])
             for x in col_x}
    stagger = {col_x[0]: 0.0}
    if len(col_x) > 1:
        stagger[col_x[1]] = (min(pos[t][1] for t in cols[col_x[1]])
                             - y0)
    best = None
    for sweep in range(sweeps):
        for x in col_x:
            def bc(t, pos=pos):
                ns = [pos[n][1] for n in nbrs[t] if n in pos]
                return (sum(ns) / len(ns)) if ns else pos[t][1]
            order[x] = sorted(order[x],
                              key=lambda t: (bc(t), pos[t][1]))
            for i, t in enumerate(order[x]):
                pos[t] = (x, y0 + stagger[x] + i * pitch * stretch)
        p, _d, _r, _i = pairs_of(pos)
        print(f"barycenter stretch={stretch} sweep={sweep} "
              f"pairs={p}", flush=True)
        if best is None or p < best[0]:
            best = (p, dict(pos))
        if p == 0:
            break
    return best


starts = []
for stretch in (1.0, 1.25, 1.5):
    p, pos = barycenter(base_pos, stretch)
    max_y = max(pos[t][1] for t in thm_ids)
    h = max_y + met["thm_box"][1] + gl.N_BOTTOM_MARGIN + 200
    starts.append((p, pos, h, f"bary{stretch}"))
starts.sort(key=lambda s: s[0])
print("starts:", [(s[3], s[0]) for s in starts], flush=True)

# ---------- full-routing per-crossing repair ----------
SHIFTS = sorted(
    [(dx, dy) for dx in range(-240, 241, 10)
     for dy in range(-160, 161, 8) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
MICRO = sorted(
    [(dx, dy) for dx in range(-72, 73, 4)
     for dy in range(-56, 57, 4) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))


def seg_bbox(p0, p1, pad=80):
    return (min(p0[0], p1[0]) - pad, min(p0[1], p1[1]) - pad,
            max(p0[0], p1[0]) + pad, max(p0[1], p1[1]) + pad)


def inter(a, b):
    return not (a[2] < b[0] or b[2] < a[0]
                or a[3] < b[1] or b[3] < a[1])


def repair(pos, h, max_rounds=60):
    pos = clamp(pos, h)
    pos = gl._resolve_collisions(pos, kinds, labels, met, W, h)
    pos = clamp(pos, h)
    pos = gl._descent(pos, kinds, edges, labels, met, W, h,
                      max_iter=48, shifts=(-24, -16, -10, 10, 16, 24),
                      yshifts=(0, -16, 16, -32, 32),
                      pair_moves=False)
    pos = clamp(pos, h)
    _cand, rep = emit_verify(pos, h)
    print("repair start hard=", rep["hard"], rep["counts"], flush=True)
    if score(rep)[0] > 0:
        print("a-e not clean at repair start; aborting start")
        return pos, rep
    best = score(rep)
    save_ckpt(pos, h, rep)
    pairs, detail, routed, infl = pairs_of(pos)
    for rnd in range(max_rounds):
        if pairs == 0:
            break
        improved = False
        shifts = MICRO if pairs <= 3 else SHIFTS
        for (frm, to, _dep, blocker) in detail:
            for nid in (blocker, frm, to):
                x0, y0n = pos[nid]
                old_box = infl[nid]
                for dx, dy in shifts:
                    trial = dict(pos)
                    trial[nid] = (x0 + dx, y0n + dy)
                    if not clean(trial, nid, h):
                        continue
                    new_box = gl.inflate(gl.combined_box(
                        nid, x0 + dx, y0n + dy, kinds[nid],
                        labels, met))
                    tinfl = dict(infl)
                    tinfl[nid] = new_box
                    trouted = dict(routed)
                    for (f2, t2, _l2, d2) in edges:
                        bb = seg_bbox(trial[f2], trial[t2])
                        if nid in (f2, t2) or inter(bb, old_box) \
                                or inter(bb, new_box):
                            trouted[(f2, t2, d2)] = gl.route_edge(
                                trial[f2], trial[t2], trial,
                                {f2, t2}, tinfl)
                    tp, _td = gl._pairs_for(trial, trouted, tinfl,
                                            edges)
                    if tp >= pairs:
                        continue
                    _c, crep = emit_verify(trial, h)
                    if score(crep)[0] == 0 and score(crep) < best:
                        best = score(crep)
                        pos = trial
                        pairs = tp
                        improved = True
                        print(f"round {rnd}: {nid} ({dx},{dy}) "
                              f"pairs->{tp} hard={crep['hard']}",
                              flush=True)
                        save_ckpt(pos, h, crep)
                        break
                if improved:
                    break
            if improved:
                break
        if not improved:
            print(f"round {rnd}: no improving move at pairs={pairs}")
            break
        pairs, detail, routed, infl = pairs_of(pos)
    _cand, rep = emit_verify(pos, h)
    print("repair end hard=", rep["hard"], rep["counts"], flush=True)
    return pos, rep


best_overall = None
for _p, pos, h, name in starts:
    print("=== start", name, "pairs", _p, "h", h, flush=True)
    pos, rep = repair(pos, h)
    if best_overall is None or score(rep) < score(best_overall[1]):
        best_overall = (pos, rep, h)
    if rep["hard"] == 0:
        break

pos, rep, h = best_overall
print("BEST narrow hard=", rep["hard"], rep["counts"], "h", h)
if rep["hard"] == 0:
    save_ckpt(pos, h, rep)
    print("narrow solved: checkpoint hard=0")
else:
    print("narrow NOT solved; best checkpoint retained")

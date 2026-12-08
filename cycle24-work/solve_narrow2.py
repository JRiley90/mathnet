"""Narrow escalation: pair moves, column y-swaps, column
shifts and full-routing anneal from the narrow checkpoint.
Used when single-move full-routing repair stalls."""
import json
import random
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

labels = gl.resolve_labels(m, None)
kinds = gl.node_kinds(m)
edges = gl.model_edges(m, narrow=True)
met = gl.METRICS["narrow"]
W = gl.N_W
CKPT = ROOT / "cycle24-work" / "layout-checkpoint-narrow.json"
ck = json.loads(CKPT.read_text(encoding="utf-8"))
pos = {k: tuple(v) for k, v in ck["pos"].items()}
h = ck["h"]
print("checkpoint hard", ck["hard"], "h", h, flush=True)


def score(rep):
    return (rep["hard"] - rep["counts"]["f_curve_crossings"],
            rep["hard"])


def emit_verify(p):
    placed = gl.place_edge_labels(edges, p, kinds, labels, met, W, h)
    cand = gl._emit(p, kinds, edges, placed, W, h, "narrow")
    return cand, gl.verify_geometry(cand, labels)


def clean(trial, nid):
    nx, ny = trial[nid]
    r = met["core_r"][kinds[nid]]
    b = gl.combined_box(nid, nx, ny, kinds[nid], labels, met)
    if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > h:
        return False
    if nx - r < 0 or ny - r < 0 or nx + r > W or ny + r > h:
        return False
    return not gl._label_violations(trial, kinds, labels, met, nid)


def save_ckpt(p, rep):
    CKPT.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in p.items()},
         "w": W, "h": h, "hard": rep["hard"],
         "counts": rep["counts"]}, ensure_ascii=False),
        encoding="utf-8")
    print("checkpoint narrow hard=", rep["hard"], rep["counts"],
          flush=True)


routed, infl = gl._route_all(pos, kinds, edges, labels, met)
pairs, detail = gl._pairs_for(pos, routed, infl, edges)
_c, rep = emit_verify(pos)
best = score(rep)
print("start pairs", pairs, "detail", detail, "hard", rep["hard"],
      flush=True)


def seg_bbox(p0, p1, pad=80):
    return (min(p0[0], p1[0]) - pad, min(p0[1], p1[1]) - pad,
            max(p0[0], p1[0]) + pad, max(p0[1], p1[1]) + pad)


def inter(a, b):
    return not (a[2] < b[0] or b[2] < a[0]
                or a[3] < b[1] or b[3] < a[1])


def _contrib(key, p, rt, inf):
    frm, to = key[0], key[1]
    foreign = {n: b for n, b in inf.items()
               if n not in (frm, to)}
    return gl._edge_blockers(p[frm], rt[key], p[to], foreign)


def _affected(trial, movers, tinfl):
    out = []
    for (f2, t2, _l2, d2) in edges:
        if f2 in movers or t2 in movers:
            out.append((f2, t2, d2))
            continue
        c = routed[(f2, t2, d2)]
        p0, p1 = pos[f2], pos[t2]
        bb = (min(p0[0], c[0], p1[0]) - 4,
              min(p0[1], c[1], p1[1]) - 4,
              max(p0[0], c[0], p1[0]) + 4,
              max(p0[1], c[1], p1[1]) + 4)
        for nid in movers:
            if inter(bb, infl[nid]) or inter(bb, tinfl[nid]):
                out.append((f2, t2, d2))
                break
    return out


def trial_pairs(trial, movers):
    tinfl = dict(infl)
    for nid in movers:
        tinfl[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, met))
    aff = _affected(trial, movers, tinfl)
    old_c = sum(len(_contrib(k, pos, routed, infl)) for k in aff)
    trouted = dict(routed)
    for (f2, t2, d2) in aff:
        trouted[(f2, t2, d2)] = gl.route_edge(
            trial[f2], trial[t2], trial, {f2, t2}, tinfl)
    new_c = sum(len(_contrib(k, trial, trouted, tinfl))
                for k in aff)
    tp = pairs - old_c + new_c
    td = None
    if tp < pairs:
        tp, td = gl._pairs_for(trial, trouted, tinfl, edges)
    return tp, td, trouted, tinfl


def try_apply(trial, movers, label):
    global pos, routed, infl, pairs, detail, best
    for nid in movers:
        if not clean(trial, nid):
            return False
    # Phase A: re-route incident edges only, keep old controls
    # elsewhere. Cheap upper-bound screen; full confirm below.
    tinfl = dict(infl)
    for nid in movers:
        tinfl[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, met))
    aff = _affected(trial, movers, tinfl)
    old_c = sum(len(_contrib(k, pos, routed, infl)) for k in aff)
    trouted = dict(routed)
    for (f2, t2, d2) in aff:
        if f2 in movers or t2 in movers:
            trouted[(f2, t2, d2)] = gl.route_edge(
                trial[f2], trial[t2], trial, {f2, t2}, tinfl)
    new_c = sum(len(_contrib(k, trial, trouted, tinfl))
                for k in aff)
    tp_a = pairs - old_c + new_c
    if tp_a >= pairs:
        return False
    tp, td, tr, ti = trial_pairs(trial, movers)
    if tp >= pairs:
        return False
    _c, crep = emit_verify(trial)
    if score(crep)[0] == 0 and score(crep) < best:
        best = score(crep)
        pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
        print(label, "pairs->", tp, "hard=", crep["hard"],
              flush=True)
        save_ckpt(pos, crep)
        return True
    return False


_deg = {}
for (_f, _t, _l, _d) in edges:
    _deg[_f] = _deg.get(_f, 0) + 1
    _deg[_t] = _deg.get(_t, 0) + 1


def movers_of(detail):
    mv = []
    for (frm, to, _dep, blk) in detail:
        for n in (blk, frm, to):
            if n not in mv:
                mv.append(n)
    # cheapest (fewest incident edges) first: hub moves are
    # the most expensive trials and the most disruptive
    return sorted(mv, key=lambda n: _deg.get(n, 0))


SINGLE = sorted(
    [(dx, dy) for dx in range(-240, 241, 20)
     for dy in range(-160, 161, 16) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
FINE = sorted(
    [(dx, dy) for dx in range(-240, 241, 10)
     for dy in range(-160, 161, 8) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
MICRO = sorted(
    [(dx, dy) for dx in range(-72, 73, 4)
     for dy in range(-56, 57, 4) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
PAIRSH = [(dx, dy) for dx in (-120, -80, -50, -30, -15, 15, 30, 50, 80, 120)
          for dy in (-64, -32, -16, 0, 16, 32, 64)]


def single_phase(shifts, label):
    for nid in movers_of(detail):
        print(label, "mover", nid, flush=True)
        x0, y0 = pos[nid]
        for dx, dy in shifts:
            trial = dict(pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if try_apply(trial, {nid}, f"{label} {nid} ({dx},{dy})"):
                return True
    return False


def pair_phase(label):
    triples = []
    for (frm, to, _dep, blk) in detail:
        triples += [(blk, frm), (blk, to), (frm, to)]
    seen = set()
    for a, b in triples:
        if (a, b) in seen or a == b:
            continue
        seen.add((a, b))
        ax, ay = pos[a]
        bx, by = pos[b]
        for dxa, dya in PAIRSH:
            for dxb, dyb in PAIRSH:
                trial = dict(pos)
                trial[a] = (ax + dxa, ay + dya)
                trial[b] = (bx + dxb, by + dyb)
                if try_apply(trial, {a, b},
                             f"{label} {a}({dxa},{dya}) "
                             f"{b}({dxb},{dyb})"):
                    return True
    return False


def swap_phase(label):
    # swap y (order slots) of same-column theorem pairs
    thms = [t["legacy_id"] for t in m["theorems"]]
    by_x = {}
    for t in thms:
        by_x.setdefault(round(pos[t][0]), []).append(t)
    cands = []
    mv = set(movers_of(detail))
    for x, ts in by_x.items():
        ts = sorted(ts, key=lambda t: pos[t][1])
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                if ts[i] in mv or ts[j] in mv:
                    cands.append((j - i, ts[i], ts[j]))
    cands.sort()
    for _gap, a, b in cands:
        trial = dict(pos)
        trial[a] = (pos[a][0], pos[b][1])
        trial[b] = (pos[b][0], pos[a][1])
        if try_apply(trial, {a, b}, f"{label} swap {a}<->{b}"):
            return True
    return False


def column_phase(label):
    thms = [t["legacy_id"] for t in m["theorems"]]
    xs = sorted({round(pos[t][0]) for t in thms})
    for x in xs:
        members = [t for t in thms if round(pos[t][0]) == x]
        for dx in (-30, -20, -10, 10, 20, 30):
            trial = dict(pos)
            for t in members:
                trial[t] = (pos[t][0] + dx, pos[t][1])
            if try_apply(trial, set(members),
                         f"{label} col{x} dx={dx}"):
                return True
    return False


def anneal_phase(label, seed):
    global pos, routed, infl, pairs, detail
    rng = random.Random(seed)
    start_pairs = pairs
    best_state = (dict(pos), routed, infl, pairs, detail)
    tabu = set()
    cur = start_pairs
    for step in range(300):
        if cur == 0 or not detail:
            break
        frm, to, _dep, blk = rng.choice(detail)
        nid = rng.choice([blk, frm, to])
        x0, y0 = pos[nid]
        dx, dy = rng.choice(SINGLE)
        key = (nid, round(x0 + dx), round(y0 + dy))
        if key in tabu:
            continue
        tabu.add(key)
        trial = dict(pos)
        trial[nid] = (x0 + dx, y0 + dy)
        if not clean(trial, nid):
            continue
        tp, td, tr, ti = trial_pairs(trial, {nid})
        if tp <= cur or (tp == cur + 1 and rng.random() < 0.2):
            pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
            cur = tp
            if tp < best_state[3]:
                best_state = (dict(pos), routed, infl, pairs, detail)
    pos, routed, infl, pairs, detail = best_state
    print(label, "anneal", start_pairs, "->", pairs, flush=True)
    if pairs < start_pairs:
        _c, crep = emit_verify(pos)
        if score(crep)[0] == 0:
            globals()["best"] = score(crep)
            save_ckpt(pos, crep)
            return True
    return False


for rnd in range(30):
    if pairs == 0:
        break
    print("esc round", rnd, "pairs", pairs, "detail", detail,
          flush=True)
    if single_phase(MICRO if pairs <= 3 else SINGLE, f"e{rnd}-single"):
        continue
    if pairs > 3 and single_phase(FINE, f"e{rnd}-fine"):
        continue
    if swap_phase(f"e{rnd}-swap"):
        continue
    if pair_phase(f"e{rnd}-pair"):
        continue
    if column_phase(f"e{rnd}-col"):
        continue
    if anneal_phase(f"e{rnd}-anneal", 20261208 + rnd * 104729):
        continue
    print("esc round", rnd, ": no improvement; stopping")
    break

_c, rep = emit_verify(pos)
print("esc end pairs", pairs, "hard", rep["hard"], rep["counts"])
if rep["hard"] == 0:
    save_ckpt(pos, rep)
    print("narrow solved by escalation")

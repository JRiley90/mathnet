"""Narrow structural escalation from the pairs=5 checkpoint.

Single moves, swaps, pairs and column shifts all stall: the
five remaining crossings are theorem->concept edges blocked
by intervening theorems. Structural move classes:
  - relocate: exchange a theorem's position with one in the
    other column;
  - concept: move a concept node (band reposition or into
    the middle channel near its users);
  - gap: insert vertical space below a blocker's row;
  - anneal2: mixed-move anneal with sideways acceptance.
All trials scored incrementally with full route_edge
re-routing of affected edges, confirmed by verify_geometry.
"""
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

THMS = [t["legacy_id"] for t in m["theorems"]]
CONCEPTS = [c["id"] for c in m["concepts"]]
_deg = {}
for (_f, _t, _l, _d) in edges:
    _deg[_f] = _deg.get(_f, 0) + 1
    _deg[_t] = _deg.get(_t, 0) + 1
users = {c: [] for c in CONCEPTS}
for (_f, _t, _l, _d) in edges:
    if _t in users:
        users[_t].append(_f)


def score(rep):
    return (rep["hard"] - rep["counts"]["f_curve_crossings"],
            rep["hard"])


def emit_verify(p, hh=None):
    hh = h if hh is None else hh
    placed = gl.place_edge_labels(edges, p, kinds, labels, met, W, hh)
    cand = gl._emit(p, kinds, edges, placed, W, hh, "narrow")
    return cand, gl.verify_geometry(cand, labels)


def clean(trial, nid, hh=None):
    hh = h if hh is None else hh
    nx, ny = trial[nid]
    r = met["core_r"][kinds[nid]]
    b = gl.combined_box(nid, nx, ny, kinds[nid], labels, met)
    if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > hh:
        return False
    if nx - r < 0 or ny - r < 0 or nx + r > W or ny + r > hh:
        return False
    return not gl._label_violations(trial, kinds, labels, met, nid)


def save_ckpt(p, rep):
    CKPT.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in p.items()},
         "w": W, "h": h, "hard": rep["hard"],
         "counts": rep["counts"]}, ensure_ascii=False),
        encoding="utf-8")
    print("checkpoint narrow hard=", rep["hard"], rep["counts"],
          "h", h, flush=True)


routed, infl = gl._route_all(pos, kinds, edges, labels, met)
pairs, detail = gl._pairs_for(pos, routed, infl, edges)
_c, rep = emit_verify(pos)
best = score(rep)
print("start pairs", pairs, "detail", detail, flush=True)


def inter(a, b):
    return not (a[2] < b[0] or b[2] < a[0]
                or a[3] < b[1] or b[3] < a[1])


def _contrib(key, p, rt, inf):
    frm, to = key[0], key[1]
    foreign = {n: b for n, b in inf.items()
               if n not in (frm, to)}
    return gl._edge_blockers(p[frm], rt[key], p[to], foreign)


def _affected(movers, tinfl):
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
    aff = _affected(movers, tinfl)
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


def try_apply(trial, movers, label, hh=None):
    global pos, routed, infl, pairs, detail, best, h
    for nid in movers:
        if not clean(trial, nid, hh):
            return False
    tp, td, tr, ti = trial_pairs(trial, movers)
    if tp >= pairs:
        return False
    _c, crep = emit_verify(trial, hh)
    if score(crep)[0] == 0 and score(crep) < best:
        best = score(crep)
        pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
        if hh is not None:
            h = hh
        print(label, "pairs->", tp, "hard=", crep["hard"],
              flush=True)
        save_ckpt(pos, crep)
        return True
    return False


def movers_of(detail):
    mv = []
    for (frm, to, _dep, blk) in detail:
        for n in (blk, frm, to):
            if n not in mv:
                mv.append(n)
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


def single_phase(shifts, label):
    for nid in movers_of(detail):
        x0, y0 = pos[nid]
        for dx, dy in shifts:
            trial = dict(pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if try_apply(trial, {nid}, f"{label} {nid} ({dx},{dy})"):
                return True
    return False


def relocate_phase(label):
    mv = [n for n in movers_of(detail) if n in THMS]
    for a in mv:
        ax = round(pos[a][0])
        others = [t for t in THMS if round(pos[t][0]) != ax]
        others.sort(key=lambda t: abs(pos[t][1] - pos[a][1]))
        for b in others:
            trial = dict(pos)
            trial[a], trial[b] = pos[b], pos[a]
            if try_apply(trial, {a, b},
                         f"{label} xswap {a}<->{b}"):
                return True
    return False


def concept_phase(label):
    mv = [n for n in movers_of(detail) if n in CONCEPTS]
    # also concepts whose edges are crossed: endpoints in detail
    for (frm, to, _dep, _blk) in detail:
        if to in CONCEPTS and to not in mv:
            mv.append(to)
    xs = [120, 150, 175, 205, 240, 280, 320, 355, 385, 415, 445]
    for c in mv:
        us = users.get(c, [])
        uys = [pos[u][1] for u in us if u in pos]
        cy = sum(uys) / len(uys) if uys else pos[c][1]
        ys = sorted({pos[c][1], cy, cy - 120, cy + 120,
                     cy - 240, cy + 240, 120, 200, 280, 360})
        for x in xs:
            for y in ys:
                if (x, y) == pos[c]:
                    continue
                trial = dict(pos)
                trial[c] = (x, y)
                if try_apply(trial, {c},
                             f"{label} {c}->({x},{y:.0f})"):
                    return True
    return False


def gap_phase(label):
    ys = sorted({pos[blk][1] for (_f, _t, _d, blk) in detail})
    for gy in ys:
        for gap in (40, 80, 120):
            trial = dict(pos)
            movers = set()
            for t in THMS:
                if pos[t][1] > gy:
                    trial[t] = (pos[t][0], pos[t][1] + gap)
                    movers.add(t)
            if try_apply(trial, movers,
                         f"{label} gap{gap}@{gy:.0f}",
                         hh=h + gap):
                return True
    return False


def anneal2(label, seed, steps=1500):
    global pos, routed, infl, pairs, detail, best
    rng = random.Random(seed)
    start_pairs = pairs
    best_state = (dict(pos), routed, infl, pairs, detail, h)
    cur = pairs
    tabu = set()
    for step in range(steps):
        if cur == 0 or not detail:
            break
        frm, to, _dep, blk = rng.choice(detail)
        kind = rng.random()
        trial = dict(pos)
        movers = set()
        hh = None
        if kind < 0.55:
            nid = rng.choice([blk, frm, to])
            dx, dy = rng.choice(FINE)
            key = (nid, round(pos[nid][0] + dx),
                   round(pos[nid][1] + dy))
            if key in tabu:
                continue
            tabu.add(key)
            trial[nid] = (pos[nid][0] + dx, pos[nid][1] + dy)
            movers = {nid}
        elif kind < 0.75:
            thms = [n for n in (blk, frm, to) if n in THMS]
            if not thms:
                continue
            a = rng.choice(thms)
            same = [t for t in THMS
                    if round(pos[t][0]) == round(pos[a][0])
                    and t != a]
            if not same:
                continue
            b = rng.choice(same)
            trial[a] = (pos[a][0], pos[b][1])
            trial[b] = (pos[b][0], pos[a][1])
            movers = {a, b}
        elif kind < 0.9:
            thms = [n for n in (blk, frm, to) if n in THMS]
            if not thms:
                continue
            a = rng.choice(thms)
            other = [t for t in THMS
                     if round(pos[t][0]) != round(pos[a][0])]
            if not other:
                continue
            b = rng.choice(other)
            trial[a], trial[b] = pos[b], pos[a]
            movers = {a, b}
        else:
            cs = [n for n in (frm, to) if n in CONCEPTS]
            if not cs:
                continue
            c = rng.choice(cs)
            trial[c] = (rng.choice([150, 205, 240, 280, 320, 355]),
                        pos[c][1] + rng.choice(
                            [-160, -80, -40, 40, 80, 160]))
            movers = {c}
        if any(not clean(trial, n) for n in movers):
            continue
        tp, td, tr, ti = trial_pairs(trial, movers)
        if tp <= cur or (tp == cur + 1 and rng.random() < 0.25) \
                or (tp == cur + 2 and rng.random() < 0.05):
            pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
            cur = tp
            if tp < best_state[3]:
                _c, crep = emit_verify(pos)
                if score(crep)[0] == 0:
                    best_state = (dict(pos), routed, infl, pairs,
                                  detail, h)
                    best = score(crep)
                    save_ckpt(pos, crep)
    pos, routed, infl, pairs, detail, _hh = best_state
    print(label, "anneal2", start_pairs, "->", pairs, flush=True)
    return pairs < start_pairs


for rnd in range(20):
    if pairs == 0:
        break
    print("s3 round", rnd, "pairs", pairs, "detail", detail,
          flush=True)
    if single_phase(MICRO if pairs <= 3 else SINGLE,
                    f"s{rnd}-single"):
        continue
    if pairs > 3 and single_phase(FINE, f"s{rnd}-fine"):
        continue
    if relocate_phase(f"s{rnd}-reloc"):
        continue
    if concept_phase(f"s{rnd}-concept"):
        continue
    if gap_phase(f"s{rnd}-gap"):
        continue
    if anneal2(f"s{rnd}-anneal", 20261208 + rnd * 104729):
        continue
    print("s3 round", rnd, ": no improvement; stopping")
    break

_c, rep = emit_verify(pos)
print("s3 end pairs", pairs, "hard", rep["hard"], rep["counts"])
if rep["hard"] == 0:
    save_ckpt(pos, rep)
    print("narrow solved by structural escalation")

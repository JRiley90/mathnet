"""Narrow solver 5: lexicographic (pairs, seg_hits) descent.

At pairs=5 every single move is sideways in pairs but moves
differ in how many curve segments clip the blocking box.
Optimising (pairs, total seg_hits on crossing edges) gives a
gradient through the sideways plateau. Micro shifts (step 4)
run at any pairs count. Checkpoint saved on any objective
improvement with a-e clean emit.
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
          flush=True)


def edge_stats(key, p, rt, inf):
    frm, to = key[0], key[1]
    foreign = {n: b for n, b in inf.items()
               if n not in (frm, to)}
    return gl.curve_crossings(p[frm], rt[key], p[to], foreign)


routed, infl = gl._route_all(pos, kinds, edges, labels, met)
pairs, detail = gl._pairs_for(pos, routed, infl, edges)
estats = {(f, t, d): edge_stats((f, t, d), pos, routed, infl)
          for (f, t, _l, d) in edges}
seg_total = sum(s for (_p, s) in estats.values())
_c, rep = emit_verify(pos)
best = score(rep)
print("start pairs", pairs, "seg", seg_total, "detail", detail,
      flush=True)


def inter(a, b):
    return not (a[2] < b[0] or b[2] < a[0]
                or a[3] < b[1] or b[3] < a[1])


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


def trial_obj(trial, movers):
    tinfl = dict(infl)
    for nid in movers:
        tinfl[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, met))
    aff = _affected(movers, tinfl)
    trouted = dict(routed)
    for (f2, t2, d2) in aff:
        trouted[(f2, t2, d2)] = gl.route_edge(
            trial[f2], trial[t2], trial, {f2, t2}, tinfl)
    tp = pairs
    ts = seg_total
    nstats = {}
    for k in aff:
        op, os_ = estats[k]
        np_, ns = edge_stats(k, trial, trouted, tinfl)
        nstats[k] = (np_, ns)
        tp += np_ - op
        ts += ns - os_
    return (tp, ts), trouted, tinfl, nstats


def try_apply(trial, movers, label, hh=None):
    global pos, routed, infl, pairs, detail, best, h, estats, seg_total
    for nid in movers:
        if not clean(trial, nid, hh):
            return False
    # Phase A screen: incident re-route only.
    tinfl = dict(infl)
    for nid in movers:
        tinfl[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, met))
    aff = _affected(movers, tinfl)
    trouted = dict(routed)
    for (f2, t2, d2) in aff:
        if f2 in movers or t2 in movers:
            trouted[(f2, t2, d2)] = gl.route_edge(
                trial[f2], trial[t2], trial, {f2, t2}, tinfl)
    tp_a, ts_a = pairs, seg_total
    for k in aff:
        op, os_ = estats[k]
        np_, ns = edge_stats(k, trial, trouted, tinfl)
        tp_a += np_ - op
        ts_a += ns - os_
    if (tp_a, ts_a) >= (pairs, seg_total):
        return False
    obj, tr, ti, nstats = trial_obj(trial, movers)
    if obj >= (pairs, seg_total):
        return False
    tp, td = gl._pairs_for(trial, tr, ti, edges)
    if tp != obj[0]:
        obj = (tp, obj[1])
        if obj >= (pairs, seg_total):
            return False
    _c, crep = emit_verify(trial, hh)
    if score(crep)[0] != 0:
        return False
    if tp < pairs and score(crep) >= best:
        return False
    pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
    estats.update(nstats)
    seg_total = obj[1]
    if tp < best[1]:
        best = score(crep)
    if hh is not None:
        h = hh
    print(label, "obj->", obj, "hard=", crep["hard"], flush=True)
    save_ckpt(pos, crep)
    return True


def movers_of(detail):
    mv = []
    for (frm, to, _dep, blk) in detail:
        for n in (blk, frm, to):
            if n not in mv:
                mv.append(n)
    return sorted(mv, key=lambda n: _deg.get(n, 0))


MICRO = sorted(
    [(dx, dy) for dx in range(-72, 73, 4)
     for dy in range(-56, 57, 4) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
FINE = sorted(
    [(dx, dy) for dx in range(-240, 241, 10)
     for dy in range(-160, 161, 8) if (dx, dy) != (0, 0)],
    key=lambda s: (abs(s[0]) + abs(s[1]), s))
PAIRSH = [(dx, dy)
          for dx in (-80, -40, -20, 20, 40, 80)
          for dy in (-32, 0, 32)]


def single_phase(shifts, label):
    for nid in movers_of(detail):
        x0, y0 = pos[nid]
        for dx, dy in shifts:
            trial = dict(pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if try_apply(trial, {nid}, f"{label} {nid} ({dx},{dy})"):
                return True
    return False


def swap_phase(label):
    by_x = {}
    for t in THMS:
        by_x.setdefault(round(pos[t][0]), []).append(t)
    mv = set(movers_of(detail))
    cands = []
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


def pair_phase(label):
    triples = []
    for (frm, to, _dep, blk) in detail:
        triples += [(blk, frm), (blk, to), (frm, to)]
    seen = set()
    for a, b in triples:
        if (a, b) in seen or a == b:
            continue
        seen.add((a, b))
        print(label, "pair", a, b, flush=True)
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


def concept_phase(label):
    mv = [n for n in movers_of(detail) if n in CONCEPTS]
    for (frm, to, _dep, _blk) in detail:
        if to in CONCEPTS and to not in mv:
            mv.append(to)
    xs = [100, 120, 150, 175, 205, 240, 280, 320, 355, 385,
          415, 445, 470]
    for c in mv:
        us = users.get(c, [])
        uys = [pos[u][1] for u in us if u in pos]
        cy = sum(uys) / len(uys) if uys else pos[c][1]
        ys = sorted({pos[c][1], cy, cy - 120, cy + 120,
                     cy - 240, cy + 240, 60, 120, 180, 240,
                     300, 360})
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



def gap_phase(label):
    ys = sorted({pos[blk][1] for (_f, _t, _d, blk) in detail})
    for gy in ys:
        for gap in (40, 80, -40):
            if gap < 0 and h + gap < 3000:
                continue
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


def anneal_seg(label, seed, steps=2500):
    global pos, routed, infl, pairs, detail, estats, seg_total, best
    rng = random.Random(seed)
    start_obj = (pairs, seg_total)
    best_state = (dict(pos), routed, infl, pairs, detail,
                  dict(estats), seg_total)
    cur = start_obj
    tabu = set()
    for step in range(steps):
        if cur[0] == 0 or not detail:
            break
        frm, to, _dep, blk = rng.choice(detail)
        kind = rng.random()
        trial = dict(pos)
        movers = set()
        if kind < 0.5:
            nid = rng.choice([blk, frm, to])
            dx, dy = rng.choice(MICRO + FINE)
            key = (nid, round(pos[nid][0] + dx),
                   round(pos[nid][1] + dy))
            if key in tabu:
                continue
            tabu.add(key)
            trial[nid] = (pos[nid][0] + dx, pos[nid][1] + dy)
            movers = {nid}
        elif kind < 0.7:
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
        elif kind < 0.85:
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
            trial[c] = (pos[c][0] + rng.choice(
                [-60, -40, -20, 20, 40, 60]),
                pos[c][1] + rng.choice([-40, -20, 20, 40]))
            movers = {c}
        if any(not clean(trial, n) for n in movers):
            continue
        obj, tr, ti, nstats = trial_obj(trial, movers)
        accept = obj <= cur
        if not accept and obj[0] == cur[0] \
                and obj[1] <= cur[1] + 2 and rng.random() < 0.15:
            accept = True
        if not accept and obj[0] == cur[0] + 1 \
                and rng.random() < 0.03:
            accept = True
        if not accept:
            continue
        tp, td = gl._pairs_for(trial, tr, ti, edges)
        pos, routed, infl, pairs, detail = trial, tr, ti, tp, td
        estats.update(nstats)
        seg_total = obj[1]
        cur = (pairs, seg_total)
        if cur < (best_state[3], best_state[6]):
            _c, crep = emit_verify(pos)
            if score(crep)[0] == 0:
                best_state = (dict(pos), routed, infl, pairs,
                              detail, dict(estats), seg_total)
                if pairs < best[1]:
                    best = score(crep)
                save_ckpt(pos, crep)
                print(label, "step", step, "obj->", cur,
                      flush=True)
    pos, routed, infl, pairs, detail, estats, seg_total = \
        best_state
    print(label, "anneal", start_obj, "->",
          (pairs, seg_total), flush=True)
    return (pairs, seg_total) < start_obj


_anneals = 0
for rnd in range(60):
    if pairs == 0:
        break
    print("s5 round", rnd, "obj", (pairs, seg_total),
          "detail", detail, flush=True)
    print("phase micro", flush=True)
    if single_phase(MICRO, f"s{rnd}-micro"):
        continue
    print("phase fine", flush=True)
    if single_phase(FINE, f"s{rnd}-fine"):
        continue
    print("phase swap", flush=True)
    if swap_phase(f"s{rnd}-swap"):
        continue
    print("phase concept", flush=True)
    if concept_phase(f"s{rnd}-concept"):
        continue
    print("phase reloc", flush=True)
    if relocate_phase(f"s{rnd}-reloc"):
        continue
    print("phase pair", flush=True)
    if pair_phase(f"s{rnd}-pair"):
        continue
    print("phase gap", flush=True)
    if gap_phase(f"s{rnd}-gap"):
        continue
    if _anneals < 4:
        _anneals += 1
        print("phase anneal", _anneals, flush=True)
        anneal_seg(f"s{rnd}-anneal{_anneals}",
                   20261208 + _anneals * 104729)
        continue
    print("s5 round", rnd, ": no objective improvement; stopping")
    break

_c, rep = emit_verify(pos)
print("s5 end obj", (pairs, seg_total), "hard", rep["hard"],
      rep["counts"])
if rep["hard"] == 0:
    save_ckpt(pos, rep)
    print("narrow solved by seg-gradient descent")

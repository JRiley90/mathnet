#!/usr/bin/env python3
"""Cycle 18b — diagnose the search's stuck hard=2 state.

Re-runs phase 1 (deterministic, fast with precomputation), then
prints every residual hard violation by name and, for each stuck
edge, the minimum achievable (static + pair) hard over the FULL
coarse candidate set given the others fixed — i.e. whether a
single-edge move can fix it at all.
"""
import ast
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util
spec = importlib.util.spec_from_file_location(
    "search", Path(__file__).parent / "search_narrow_edge_pos.py")
# Reuse the search module's machinery without running its main body:
src = (Path(__file__).parent / "search_narrow_edge_pos.py").read_text()
head = src.split("DEFAULT = (0.5, 0, -10)")[0]
ns = {"__file__": str(Path(__file__).parent / "search_narrow_edge_pos.py")}
exec(head, ns)

edges = ns["edges"]
static_hard = ns["static_hard"]
pair_terms = ns["pair_terms"]
edge_soft = ns["edge_soft"]
boxes_for = ns["boxes_for"]
total = ns["total"]
edge_box = ns["edge_box"]
W_R, W_P = ns["W_R"], ns["W_P"]
pos = ns["pos"]

FRACS = [round(0.05 + 0.05 * i, 2) for i in range(19)]
OXS = list(range(-160, 161, 5))
OYS = list(range(-50, 51, 5))
COARSE = [(f, x, y) for f in FRACS for x in OXS for y in OYS]
DEFAULT = (0.5, 0, -10)
state = {(e["frm"], e["to"]): DEFAULT for e in edges}
static_cache = {}
for e in edges:
    for cand in COARSE:
        static_cache[(e["id"], cand)] = static_hard(e, cand)
    static_cache[(e["id"], DEFAULT)] = static_hard(e, DEFAULT)

# phase-1 descent (same as the search)
for it in range(30):
    improved = False
    br, bp_ = boxes_for(state)
    for e in edges:
        key = (e["frm"], e["to"])
        cur_e = state[key]
        base_h = static_cache[(e["id"], cur_e)] + pair_terms(e, cur_e, br, bp_, state)[0]
        base_s = edge_soft(e, cur_e) + pair_terms(e, cur_e, br, bp_, state)[1]
        best, best_key = cur_e, (base_h, base_s)
        for cand in COARSE:
            if cand == cur_e:
                continue
            sh = static_cache[(e["id"], cand)]
            if sh > best_key[0]:
                continue
            h = sh + pair_terms(e, cand, br, bp_, state)[0]
            s = edge_soft(e, cand) + pair_terms(e, cand, br, bp_, state)[1]
            if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                best, best_key = cand, (h, s)
        if best != cur_e:
            state[key] = best
            br[e["id"]] = edge_box(e, *best, W_R)
            bp_[e["id"]] = edge_box(e, *best, W_P)
            improved = True
    cur = total(state, static_cache)
    print(f"iter {it}: hard={cur[0]} soft={cur[1]:.2f}")
    if not improved:
        break

print("\nRESIDUAL VIOLATIONS (named):")
br, bp_ = boxes_for(state)
for e in edges:
    cand = state[(e["frm"], e["to"])]
    det = []
    sh = static_hard(e, cand, det)
    ph, _ = pair_terms(e, cand, br, bp_, state)
    if sh or ph:
        print(f"{e['id']} {e['frm']}->{e['to']} {e['label']!r} at {cand}: "
              f"static={sh} pair={ph}")
        for d in det:
            print("   " + d)
        # best achievable single-edge move (full coarse set)
        best_h, best_c = None, None
        for c2 in COARSE:
            h = static_cache[(e["id"], c2)] + pair_terms(e, c2, br, bp_, state)[0]
            if best_h is None or h < best_h:
                best_h, best_c = h, c2
        print(f"   best single-edge move: hard={best_h} at {best_c}")
        a, b = pos[e["frm"]], pos[e["to"]]
        lx = a["x"] + (b["x"] - a["x"]) * cand[0] + cand[1]
        ly = a["y"] + (b["y"] - a["y"]) * cand[0] + cand[2]
        print(f"   label centre now ({lx:.0f},{ly:.0f}); line "
              f"({a['x']},{a['y']})->({b['x']},{b['y']})")
print("\nstate:")
for e in edges:
    print(f'    {(e["frm"], e["to"])!r}: {state[(e["frm"], e["to"])]!r},')

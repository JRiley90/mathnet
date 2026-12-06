#!/usr/bin/env python3
"""Cycle 19: write the final desktop layout into the model.

Reads cycle19-work/desktop_layout.json (the search result),
verifies hard=0 under the strengthened R13 metric at the rounded
coordinates, then writes theorem graph_positions + concept x/y
into model/mathnet-model-v1.json. Chain regeneration is the
next step (this script never touches revision_history)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geometry as G

ROOT = Path(__file__).resolve().parent.parent
lay = json.loads((ROOT / "cycle19-work" / "desktop_layout.json")
                 .read_text(encoding="utf-8"))
assert lay["hard"] == 0, f"layout hard={lay['hard']}, refusing to apply"

m = G.load_model()
short = G.short_labels(m)
pos = {k: {"x": v["x"], "y": v["y"]} for k, v in lay["pos"].items()}
for c in m["concepts"]:
    c["x"], c["y"] = lay["cpos"][c["id"]]["x"], lay["cpos"][c["id"]]["y"]
ep = {tuple(k.split("->")): tuple(v) for k, v in lay["edge_pos"].items()}
hard, soft = G.desktop_violations(m, pos, ep, short)
assert not hard, "re-verification failed: " + "; ".join(hard)
print(f"verified: hard=0, line-circle={soft['line_circle_crossings']}")

for t in m["theorems"]:
    # Positions live in the TOP-LEVEL graph_positions dict keyed
    # by MN id (the generator's step 4 reads it from there) —
    # NOT a per-theorem field.
    m["graph_positions"][t["id"]] = {"x": pos[t["legacy_id"]]["x"],
                                     "y": pos[t["legacy_id"]]["y"]}
    print(f"  {t['legacy_id']}: {pos[t['legacy_id']]}")
for c in m["concepts"]:
    print(f"  {c['id']}: ({c['x']}, {c['y']})")
(ROOT / "model" / "mathnet-model-v1.json").write_text(
    json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("model written (chain regeneration is the next step)")

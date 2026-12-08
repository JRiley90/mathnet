#!/usr/bin/env python3
"""Cycle 24 Inc 3 fix-pass re-stage (Gemini verdict B1-B4).

Runs stage_inc3.py phase 1 from the restored v25 base model
with set_positions replaced by a cache-reuse verification:
the B1-B4 fixes touch no layout-relevant field (theorem
ids/titles/fields, concepts, dependency endpoints), so the
audited layout-cache.json stays valid and NO layout solver
re-runs (verdict procedure). The replacement asserts the
cache projection SHA matches the staged model and that
verify_geometry recomputes hard == 0 on both layouts, then
returns the report shape main() prints.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cycle24-work"))
sys.path.insert(0, str(ROOT / "model"))

import graph_layout as gl
import stage_inc3


def set_positions_cache_reuse(m):
    cache_path = ROOT / "model" / "layout-cache.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8"))
    proj = {
        "theorems": [[t["id"], t.get("legacy_id"),
                      t["title"], t["field"]]
                     for t in m["theorems"]],
        "concepts": [[c["id"], c["label"], c["sub"]]
                     for c in m["concepts"]],
        "dependencies": [[d["id"], d["from_id"], d["to_id"],
                          d["from_kind"], d["to_kind"]]
                         for d in m["dependencies"]],
    }
    sha = hashlib.sha256(json.dumps(
        proj, sort_keys=True,
        ensure_ascii=False).encode()).hexdigest()
    assert cache.get("model_sha256") == sha, (
        "layout projection changed — cache reuse unsafe: "
        f"{cache.get('model_sha256')} != {sha}")
    labels = gl.resolve_labels(m, None)
    report = {}
    for which in ("desktop", "narrow"):
        rep = gl.verify_geometry(cache["layout"][which], labels)
        assert rep["hard"] == 0, (which, rep)
        report[which] = rep
        print(f"layout cache reuse ({which}): hard=0 "
              f"{rep['counts']}", flush=True)
    # Same graph_positions write set_positions performs
    # (desktop nodes by legacy_id) — positions come from
    # the untouched cache, never from a solver re-run.
    nodes = cache["layout"]["desktop"]["nodes"]
    for t in m["theorems"]:
        p = nodes[t["legacy_id"]]
        m["graph_positions"][t["id"]] = {"x": p["x"],
                                         "y": p["y"]}
    return report


stage_inc3.set_positions = set_positions_cache_reuse

if __name__ == "__main__":
    stage_inc3.main()

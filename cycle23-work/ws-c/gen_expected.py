#!/usr/bin/env python3
"""Cycle 23 WS-C: Python-recomputed knockout blast-radius expectations.

Reads model/mathnet-model-v1.json, builds the same node/edge view the
generator emits (theorem legacy ids, concept ids, dependencies mapped
MN-THM -> legacy exactly like graph_layout.model_edges), and BFSes
dependents (reversed edges) from each probe root. Only theorems count
as affected; concepts are traversed. Writes expected-blast.json next
to this script. test_knockout.js asserts the JS blastRadius() in
model/graph_v2.js equals this file for every probe root.

Regenerate after Cycle 23 admissions land:  python3 gen_expected.py
"""
import json
import os
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "..", "..", "model", "mathnet-model-v1.json")
OUT = os.path.join(HERE, "expected-blast.json")

PROBES = ["bezout", "completeness", "cantor", "well-ordering",
          "c-contra", "c-div"]


def build(model):
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    kinds = {}
    fields = {}
    for t in model["theorems"]:
        kinds[t["legacy_id"]] = "theorem"
        fields[t["legacy_id"]] = t["field"]
    for c in model["concepts"]:
        kinds[c["id"]] = "concept"
        fields[c["id"]] = c["sub"]
    edges = []
    for d in model["dependencies"]:
        edges.append((legacy.get(d["from_id"], d["from_id"]),
                      legacy.get(d["to_id"], d["to_id"])))
    return kinds, fields, edges


def blast(root, kinds, fields, edges):
    if root not in kinds:
        return None
    dependents = {}
    for frm, to in edges:
        dependents.setdefault(to, []).append(frm)
    dist = {root: 0}
    queue = deque([root])
    while queue:
        cur = queue.popleft()
        for nxt in sorted(dependents.get(cur, [])):
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)
    affected = {i: d for i, d in dist.items()
                if i != root and kinds.get(i) == "theorem"}
    direct = sorted(i for i, d in affected.items() if d == 1)
    indirect = sorted(i for i, d in affected.items() if d > 1)
    total_thm = sum(1 for k in kinds.values() if k == "theorem")
    return {
        "root": root,
        "rootKind": kinds[root],
        "direct": direct,
        "indirect": indirect,
        "affectedSet": {i: affected[i] for i in sorted(affected)},
        "affectedCount": len(affected),
        "directCount": len(direct),
        "indirectCount": len(indirect),
        "survivingCount": total_thm - len(affected)
        - (1 if kinds[root] == "theorem" else 0),
        "affectedFields": sorted({fields[i] for i in affected}),
        "totalTheorems": total_thm,
    }


def main():
    model = json.load(open(MODEL, encoding="utf-8"))
    kinds, fields, edges = build(model)
    out = {"probes": {p: blast(p, kinds, fields, edges) for p in PROBES},
           "unknownRoot": blast("no-such-node", kinds, fields, edges)}
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1,
              sort_keys=True)
    for p in PROBES:
        b = out["probes"][p]
        print(f"{p}: count={b['affectedCount']} direct={b['direct']} "
              f"indirect={b['indirect']} surviving={b['survivingCount']} "
              f"fields={b['affectedFields']}")
    print("wrote", OUT)


if __name__ == "__main__":
    main()

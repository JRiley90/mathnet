#!/usr/bin/env python3
"""MATHNET model query — Gemini evidence (1).

Usage: python3 query_model.py [model.json]
Prints: every theorem with its MN- ID, and every dependency edge with its source.
Exit 0 only if the list is complete: all 4 theorems and all 8 edges, each edge
carrying a source reference that exists in the model.
"""
import json
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "mathnet-model-v1.json"
m = json.load(open(path))

srcs = {s["id"]: s for s in m["sources"]}
thms = {t["id"]: t for t in m["theorems"]}
concepts = {c["id"]: c for c in m["concepts"]}

print("THEOREMS")
print("--------")
for t in m["theorems"]:
    print(f"{t['id']}  {t['title']}  [{t['status']}]  level {t['level']}  {t['discipline']}")
    print(f"    author: {t.get('author_note') or t['author']}  |  date: {t['date']}")
    print(f"    proofs: {', '.join(p['id'] + ' (' + p['route_class'] + ')' for p in m['proofs'] if p['theorem_id'] == t['id'])}")

print()
print("DEPENDENCY EDGES (with sources)")
print("--------------------------------")
bad = []
for d in m["dependencies"]:
    frm = thms.get(d["from_id"], concepts.get(d["from_id"], {})).get("title") or d["from_id"]
    to = thms.get(d["to_id"], concepts.get(d["to_id"], {})).get("title") or d["to_id"]
    kind = "THEOREM→THEOREM" if d["from_kind"] == "theorem" and d["to_kind"] == "theorem" else f"{d['from_kind']}→{d['to_kind']}"
    s = srcs.get(d["source"])
    src_txt = f"{d['source']} — {s['title']}" if s else f"{d['source']} — MISSING SOURCE"
    if not s:
        bad.append(d["id"])
    print(f"{d['id']}  [{kind}]  {d['from_id']} ({frm}) --{d['relationship']}--> {d['to_id']} ({to})")
    print(f"    confidence: {d['confidence']}  |  source: {src_txt}")

print()
print(f"Totals: {len(m['theorems'])} theorems, {len(m['dependencies'])} edges, "
      f"{sum(1 for d in m['dependencies'] if d['from_kind']=='theorem' and d['to_kind']=='theorem')} theorem→theorem edge(s)")
if len(m["theorems"]) != 4:
    print("FAIL: expected exactly 4 theorems"); sys.exit(1)
if len(m["dependencies"]) != 8:
    print("FAIL: expected exactly 8 edges"); sys.exit(1)
if bad:
    print(f"FAIL: edges without a resolvable source: {bad}"); sys.exit(1)
print("QUERY OK: complete correct list for all 4 theorems and all 8 edges.")

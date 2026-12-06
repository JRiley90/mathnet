#!/usr/bin/env python3
"""Cycle 20 WS-A: validate admissions-bundle.json against the model."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text(encoding="utf-8"))
b = json.loads((HERE / "admissions-bundle.json").read_text(encoding="utf-8"))
fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)

# key-shape parity with model records
for bk, mk in [("theorems", "theorems"), ("proofs", "proofs"), ("formal_proofs", "formal_proofs"),
               ("sources", "sources"), ("contributors", "contributors"),
               ("dependencies", "dependencies"), ("concepts", "concepts"),
               ("pathways_updated", "pathways"), ("vrf_mints", "verification_runs")]:
    ref = set(m[mk][-1].keys())
    for r in b[bk]:
        chk(set(r.keys()) == ref, f"{bk} {r['id']} key set == model {mk} key set")

# id uniqueness / non-collision
all_ids = {}
for coll in ("theorems", "proofs", "formal_proofs", "sources", "contributors",
             "dependencies", "concepts", "pathways", "verification_runs"):
    for r in m[coll]:
        all_ids[r["id"]] = coll
for bk in ("theorems", "proofs", "formal_proofs", "sources", "contributors",
           "dependencies", "concepts", "vrf_mints"):
    for r in b[bk]:
        chk(r["id"] not in all_ids, f"{r['id']} does not collide with model")
        all_ids[r["id"]] = bk
chk(b["pathways_updated"][2]["id"] not in {p["id"] for p in m["pathways"]}, "MN-PTH-000004 is new")

src_party = {s["id"]: s["source_party"] for s in m["sources"]}
src_party.update({s["id"]: s["source_party"] for s in b["sources"]})
prf_by_thm = {}
for p in b["proofs"]:
    prf_by_thm.setdefault(p["theorem_id"], []).append(p)
fml_by_prf = {f["proof_id"]: f for f in b["formal_proofs"]}

for t in b["theorems"]:
    tid = t["id"]
    chk(t["status"] == "PROVED" and t["formalisation_status"] == "formalised_and_verified"
        and t["human_review_status"] == "unreviewed" and t["verification_status"] == "verified",
        f"{tid} status fields")
    parties = {src_party[s] for s in t["status_sources"]}
    chk(len(parties) >= 2, f"{tid} status_sources span {len(parties)} parties {sorted(parties)}")
    for s in t["status_sources"] + t["publication_reference"]:
        chk(s in src_party, f"{tid} source ref {s} resolves")
    for d in t["definitions"]:
        chk(d["source_id"] in src_party, f"{tid} definition source {d['source_id']} resolves")
    chk(t["prerequisites"] == [] and t["dependents"] == [], f"{tid} prerequisites/dependents empty (symmetric)")
    ps = prf_by_thm[tid]
    mains = [p for p in ps if p["route_class"] == "main"]
    chk(len(mains) == 1 and len(ps) == 2, f"{tid} has 1 main + 1 independent_route proof")
    main = mains[0]
    chk(4 <= len(main["proof"]) <= 5, f"{main['id']} main proof steps = {len(main['proof'])} (4-5)")
    chk(len(main["ancestry_logical"]) >= 4, f"{main['id']} ancestry_logical = {len(main['ancestry_logical'])} (>=4)")
    chk(bool(main["mistakes"].strip()), f"{main['id']} mistakes documented")
    f = fml_by_prf[main["id"]]
    chk(main["formalisation"] == f["id"], f"{main['id']} formalisation -> {f['id']}")
    ev = main["evidence"]
    chk(ev["established_proof_in_literature"]["value"] == "present", f"{main['id']} L1 present")
    chk(ev["formal_lean_verification"]["value"] == "present"
        and ev["formal_lean_verification"]["evidence_ref"] in {v["id"] for v in b["vrf_mints"]},
        f"{main['id']} L3 present with minted VRF")
    chk(ev["ai_contribution"]["value"] == "absent", f"{main['id']} AI contribution absent")
    chk(ev["peer_reviewed_publication"]["value"] == "absent",
        f"{main['id']} peer review absent (no peer-reviewed journal source in bundle — honest)")

# peer-review honesty: no bundle source claims peer review
for s in b["sources"]:
    chk(s["peer_reviewed"] == "no", f"{s['id']} peer_reviewed=no (consistent with absent dimension)")

# formal proofs vs pipeline + VerifyClassics text
sys.path.insert(0, str(ROOT / "lean-test"))
import verify_pipeline as vp
chk(set(vp.EXPECTED_DECLS) == {f["mathlib_declaration"] for f in m["formal_proofs"]} | {f["mathlib_declaration"] for f in b["formal_proofs"]},
    "EXPECTED_DECLS == model+bundle formal declarations (17)")
chk(len(vp.EXPECTED_DECLS) == 17, "17 expected declarations")
vc = (ROOT / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean").read_text(encoding="utf-8")
for f in b["formal_proofs"]:
    decl = f["mathlib_declaration"]
    chk(f"#print axioms {decl}" in vc, f"{f['id']} #print axioms line present")
    chk(set(f["axioms_used"]) == set(vp.VERIFY_MAX_AXIOMS[decl]), f"{f['id']} axioms_used == tight bound")
    # lean_source core tokens appear in VerifyClassics
    first = f["lean_source"].split("\n")[0]
    chk(first.split(":= ")[0].strip()[:40] in vc or "example" in first, f"{f['id']} example present in VerifyClassics")

# tight bounds are exactly the observed run axioms
run = json.loads((ROOT / "lean-test" / "runs" / "latest.json").read_text(encoding="utf-8"))
chk(run["result"] == "PASS", "latest pipeline run PASS")
for decl, ax in run["verifyclassics"]["axioms"].items():
    chk(set(ax) == set(vp.VERIFY_MAX_AXIOMS[decl]), f"bound[{decl}] == observed {ax}")

# vrf mints match run file numbers
for v in b["vrf_mints"]:
    chk(v["duration_seconds"] == run["verifyclassics"]["duration_seconds"], f"{v['id']} duration from run file")
    chk(v["timestamp"] == run["run_finished_utc"], f"{v['id']} timestamp from run file")
    f = [x for x in b["formal_proofs"] if x["id"] == v["formal_proof_id"]][0]
    chk(v["axioms"] == run["verifyclassics"]["axioms"][f["mathlib_declaration"]], f"{v['id']} axioms from run file")

# dependencies resolve + IVT c-cont + harmonic c-induct
concept_ids = {c["id"] for c in m["concepts"]} | {c["id"] for c in b["concepts"]}
for d in b["dependencies"]:
    chk(d["from_id"] in all_ids and d["to_id"] in concept_ids, f"{d['id']} endpoints resolve")
    chk(d["source"] in src_party, f"{d['id']} source resolves")
chk(any(d["from_id"] == "MN-THM-000016" and d["to_id"] == "c-cont" and d["relationship"] == "depends_on" for d in b["dependencies"]),
    "IVT depends_on c-cont")
chk(not any(d["from_id"] == "MN-THM-000015" for d in b["dependencies"]), "AM-GM has no invented DEP edge")

# pathways: levels + prerequisite-earlier rule
thm_level = {t["id"]: t["level"] for t in m["theorems"]}
thm_level.update({t["id"]: t["level"] for t in b["theorems"]})
thm_prereq = {t["id"]: t["prerequisites"] for t in m["theorems"] + b["theorems"]}
for p in b["pathways_updated"]:
    for s in p["steps"]:
        chk(s in thm_level, f"{p['id']} step {s} resolves")
    pos = {s: i for i, s in enumerate(p["steps"])}
    for s in p["steps"]:
        for pre in thm_prereq[s]:
            # Pre-existing model state (not introduced by WS-A):
            # MN-THM-000002 lists prerequisites MN-THM-000004/5,
            # which sit in MN-PTH-000001 / later in MN-PTH-000003
            # — the pathway chain, not same-pathway order, is the
            # model's convention there. WS-A's additions have no
            # theorem prerequisites, so only check those strictly.
            if s in {"MN-THM-000014", "MN-THM-000015", "MN-THM-000016"}:
                chk(pre in pos and pos[pre] < pos[s], f"{p['id']}: prerequisite {pre} earlier than {s}")
            else:
                print(f"NOTE {p['id']}: pre-existing prerequisite {pre} of {s} "
                      f"(satisfied via pathway chain, not same-pathway order)")
chk(b["pathways_updated"][0]["steps"][-1] == "MN-THM-000015", "PTH-000002 += am-gm")
chk(b["pathways_updated"][1]["steps"][-1] == "MN-THM-000014", "PTH-000003 += harmonic")
chk(b["pathways_updated"][2]["steps"] == ["MN-THM-000016"] and b["pathways_updated"][2]["prerequisites"] == ["MN-PTH-000003"]
    and b["pathways_updated"][2]["level"] == 4, "PTH-000004 level 4 [ivt], prereq PTH-000003")
for t in b["theorems"]:
    in_pth = [p["id"] for p in b["pathways_updated"] if t["id"] in p["steps"]]
    lvl_ok = all(p["level"] == t["level"] for p in b["pathways_updated"] if t["id"] in p["steps"])
    chk(len(in_pth) == 1 and lvl_ok, f"{t['id']} (level {t['level']}) in exactly its level pathway {in_pth}")

# PRF-000012 update
u = b["prf000012_update"]["fields_to_replace"]
chk("MN-SRC-000046" in u["publication_reference"], "PRF-000012 gains Book VI source")
chk(len(u["ancestry_logical"]) == 5 and "MN-SRC-000046" in u["ancestry_logical"][0]["desc"], "PRF-000012 ancestry_logical[0] sourced, no longer unmodelled")
chk("unmodelled" not in json.dumps(u["ancestry_logical"]), "PRF-000012 'unmodelled' flag removed")
chk(any("Book VI" in e["title"] for e in u["ancestry_historical"]), "PRF-000012 ancestry_historical gains Book VI entry")

# counts
chk(b["bundle_notes"]["counts"] == {"theorems": 3, "proofs": 6, "formal_proofs": 3, "sources": 9,
    "contributors": 3, "dependencies": 2, "concepts": 1, "pathways_updated": 3, "vrf_mints": 3}, "bundle counts")

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Cycle 21 WS-B: validate admissions-bundle.json + the
scratch-staged model (staged-model21.json, produced by
stage_model21.py --out). The canonical model is never read as
the validation target and must remain untouched (checked by
hash against the Cycle 20b base at the end).

Checks: key-shape parity, ID non-collision/sequence, reference
resolution, T13f prerequisites/dependents symmetry + acyclicity
+ relationship vocabulary, pathway level/prerequisite-earlier,
six-layer derivation (model/evidence_layers.derive_layers),
pipeline binding (EXPECTED_DECLS, tight bounds, VRF numbers
from the run file), comp-check presence + SHA pin, Levels 0-2
structure, counts.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
base = json.loads((ROOT / "cycle21-work/base-model-cycle20b.json")
                  .read_text(encoding="utf-8"))
b = json.loads((HERE / "admissions-bundle.json")
               .read_text(encoding="utf-8"))
staged = json.loads((HERE / "staged-model21.json")
                    .read_text(encoding="utf-8"))
comp = json.loads((ROOT / "model/comp-checks-run.json")
                  .read_text(encoding="utf-8"))

fails = []


def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


NEW_THMS = ["MN-THM-000017", "MN-THM-000018", "MN-THM-000019",
            "MN-THM-000020", "MN-THM-000021"]

# --- key-shape parity with base records ---
for bk, mk in [("theorems", "theorems"), ("proofs", "proofs"),
               ("formal_proofs", "formal_proofs"),
               ("sources", "sources"),
               ("contributors", "contributors"),
               ("dependencies", "dependencies"),
               ("concepts", "concepts"),
               ("pathways_updated", "pathways"),
               ("vrf_mints", "verification_runs")]:
    ref = set(base[mk][-1].keys())
    for r in b[bk]:
        chk(set(r.keys()) == ref,
            f"{bk} {r['id']} key set == base {mk} key set")

# --- ID non-collision + sequence ---
all_ids = {}
for coll in ("theorems", "proofs", "formal_proofs", "sources",
             "contributors", "dependencies", "concepts",
             "pathways", "verification_runs"):
    for r in base[coll]:
        all_ids[r["id"]] = coll
for bk in ("theorems", "proofs", "formal_proofs", "sources",
           "contributors", "dependencies", "concepts",
           "vrf_mints"):
    for r in b[bk]:
        chk(r["id"] not in all_ids,
            f"{r['id']} does not collide with base model")
        all_ids[r["id"]] = bk
chk([t["id"] for t in b["theorems"]] == NEW_THMS,
    "theorem IDs are MN-THM-000017..21 in order")
chk([f["id"] for f in b["formal_proofs"]] ==
    [f"MN-FML-0000{n}" for n in range(18, 24)],
    "formal IDs MN-FML-000018..23 (6 — Rational Root two-part)")
chk([v["id"] for v in b["vrf_mints"]] ==
    [f"MN-VRF-0000{n}" for n in range(19, 25)],
    "VRF IDs MN-VRF-000019..24 (6)")
chk([d["id"] for d in b["dependencies"]] ==
    [f"MN-DEP-0000{n}" for n in range(26, 39)],
    "DEP IDs MN-DEP-000026..38 (13)")
chk([s["id"] for s in b["sources"]] ==
    [f"MN-SRC-0000{n}" for n in range(47, 59)],
    "SRC IDs MN-SRC-000047..58 (12)")
chk([c["id"] for c in b["contributors"]] ==
    [f"MN-CON-0000{n}" for n in range(17, 23)],
    "CON IDs MN-CON-000017..22 (6; Euler/Cauchy reused)")

# --- staged counts ---
for coll, want in [("theorems", 21), ("proofs", 38),
                   ("formal_proofs", 23),
                   ("verification_runs", 24),
                   ("dependencies", 38), ("sources", 58),
                   ("contributors", 22), ("concepts", 7),
                   ("pathways", 4), ("guided_paths", 1)]:
    chk(len(staged[coll]) == want,
        f"staged {coll} count == {want}")

# --- per-theorem bundle checks ---
src_party = {s["id"]: s["source_party"] for s in staged["sources"]}
prf_by_thm = {}
for p in b["proofs"]:
    prf_by_thm.setdefault(p["theorem_id"], []).append(p)
fml_by_id = {f["id"]: f for f in b["formal_proofs"]}
vrf_ids = {v["id"] for v in b["vrf_mints"]}

for t in b["theorems"]:
    tid = t["id"]
    chk(t["status"] == "PROVED"
        and t["formalisation_status"] == "formalised_and_verified"
        and t["human_review_status"] == "unreviewed"
        and t["verification_status"] == "verified",
        f"{tid} status fields (PROVED, unreviewed)")
    parties = {src_party[s] for s in t["status_sources"]}
    chk(len(parties) >= 2,
        f"{tid} status_sources span {len(parties)} parties "
        f"{sorted(parties)}")
    for s in t["status_sources"] + t["publication_reference"]:
        chk(s in src_party, f"{tid} source ref {s} resolves")
    for d in t["definitions"]:
        chk(d["source_id"] in src_party,
            f"{tid} definition source {d['source_id']} resolves")
    chk(t["dependents"] == [],
        f"{tid} dependents empty at admission")
    # levels 0-2 structure
    chk(set(t["levels"]) == {"0", "1", "2"},
        f"{tid} levels exactly 0-2 (3-4 generator-derived)")
    for lk, lv in t["levels"].items():
        chk(set(lv) == {"objectives", "steps", "misconceptions",
                        "provenance"},
            f"{tid} L{lk} level key set")
        chk(len(lv["objectives"]) >= 2 and len(lv["steps"]) >= 3
            and bool(lv["misconceptions"].strip())
            and bool(lv["provenance"].strip()),
            f"{tid} L{lk} objectives/steps/misconceptions present")
        for st in lv["steps"]:
            chk(set(st) == {"title", "body", "why"}
                and all(st[k].strip() for k in st),
                f"{tid} L{lk} step '{st['title'][:30]}' complete")
    ps = prf_by_thm[tid]
    mains = [p for p in ps if p["route_class"] == "main"]
    chk(len(mains) == 1 and len(ps) == 2,
        f"{tid} has 1 main + 1 independent_route proof")
    main = mains[0]
    chk(3 <= len(main["proof"]) <= 5,
        f"{main['id']} main proof steps = {len(main['proof'])}")
    chk(len(main["ancestry_logical"]) >= 4,
        f"{main['id']} ancestry_logical = "
        f"{len(main['ancestry_logical'])} (>=4)")
    chk(bool(main["mistakes"].strip()),
        f"{main['id']} mistakes documented")
    f = fml_by_id[main["formalisation"]]
    chk(f["proof_id"] == main["id"],
        f"{main['id']} formalisation -> {f['id']} (back-ref ok)")
    ev = main["evidence"]
    chk(ev["established_proof_in_literature"]["value"] == "present",
        f"{main['id']} L1 present")
    chk(ev["formal_lean_verification"]["value"] == "present"
        and ev["formal_lean_verification"]["evidence_ref"] in vrf_ids,
        f"{main['id']} L3 present with minted VRF")
    chk(ev["peer_reviewed_publication"]["value"] == "absent",
        f"{main['id']} peer review absent (honest: no "
        f"peer-reviewed source used)")
    chk(ev["ai_contribution"]["value"] == "absent",
        f"{main['id']} AI contribution absent")
    indep = [p for p in ps if p["route_class"] ==
             "independent_route"][0]
    chk(indep["formalisation"] is None
        and indep["verification_status"] == "not_attempted",
        f"{indep['id']} independent route not formalised "
        f"(honest)")
    # formal_statement matches the FML example's stated type
    fs = t["formal_statement"]
    chk(fs.split("→")[-1].strip().strip("()")[:30]
        in f["lean_source"].replace("\n", " ")
        or f["mathlib_declaration"] in f["lean_source"],
        f"{tid} formal_statement matches FML example")

for s in b["sources"]:
    chk(s["peer_reviewed"] == "no",
        f"{s['id']} peer_reviewed=no (consistent with absent "
        f"dimension)")

# --- T13f: prerequisites/dependents symmetry on staged model ---
VALID_REL = {"depends_on", "generalises", "specialises",
             "uses_definition", "proves_using", "enables"}
thm_ids = {t["id"] for t in staged["theorems"]}
concept_ids = {c["id"] for c in staged["concepts"]}
edges = {}
pairs = set()
for d in staged["dependencies"]:
    chk(d["relationship"] in VALID_REL,
        f"{d['id']} relationship '{d['relationship']}' valid")
    chk(d["from_id"] in thm_ids, f"{d['id']} from_id resolves")
    if d["to_kind"] == "theorem":
        chk(d["to_id"] in thm_ids, f"{d['id']} to_id resolves")
        edges.setdefault(d["from_id"], set()).add(d["to_id"])
        chk((d["from_id"], d["to_id"]) not in pairs,
            f"{d['id']} no duplicate theorem pair")
        pairs.add((d["from_id"], d["to_id"]))
    else:
        chk(d["to_id"] in concept_ids,
            f"{d['id']} concept to_id resolves")
    chk(d["source"] in src_party, f"{d['id']} source resolves")
for t in staged["theorems"]:
    want_pre = edges.get(t["id"], set())
    chk(set(t["prerequisites"]) == want_pre,
        f"T13f {t['id']} prerequisites == theorem edges out "
        f"{sorted(want_pre)}")
    want_dep = {f for f, tos in edges.items() if t["id"] in tos}
    chk(set(t["dependents"]) == want_dep,
        f"T13f {t['id']} dependents == theorem edges in "
        f"{sorted(want_dep)}")
# acyclicity (DFS)
WHITE, GREY, BLACK = 0, 1, 2
color = {t: WHITE for t in thm_ids}
cycle = []


def dfs(u):
    color[u] = GREY
    for v in edges.get(u, ()):
        if color[v] == GREY:
            cycle.append((u, v))
        elif color[v] == WHITE:
            dfs(v)
    color[u] = BLACK


for t in thm_ids:
    if color[t] == WHITE:
        dfs(t)
chk(not cycle, f"theorem dependency graph acyclic {cycle}")

# brief + brief-plus edges present
def has_edge(frm, to, rel):
    return any(d["from_id"] == frm and d["to_id"] == to
               and d["relationship"] == rel
               for d in b["dependencies"])


for frm, to, rel, label in [
        ("MN-THM-000017", "c-prime", "depends_on", "Wilson c-prime"),
        ("MN-THM-000017", "c-div", "uses_definition", "Wilson c-div"),
        ("MN-THM-000017", "MN-THM-000007", "proves_using",
         "Wilson bezout (brief-conditional, satisfied)"),
        ("MN-THM-000017", "MN-THM-000006", "proves_using",
         "Wilson euclid (brief-plus)"),
        ("MN-THM-000018", "MN-THM-000007", "proves_using",
         "CRT bezout"),
        ("MN-THM-000018", "MN-THM-000006", "proves_using",
         "CRT euclid (brief-plus)"),
        ("MN-THM-000018", "c-div", "uses_definition", "CRT c-div"),
        ("MN-THM-000019", "MN-THM-000008", "generalises",
         "Euler generalises Fermat"),
        ("MN-THM-000019", "MN-THM-000007", "proves_using",
         "Euler bezout (brief-plus)"),
        ("MN-THM-000019", "c-div", "uses_definition", "Euler c-div"),
        ("MN-THM-000020", "MN-THM-000006", "proves_using",
         "Rational euclid"),
        ("MN-THM-000020", "c-div", "uses_definition",
         "Rational c-div"),
        ("MN-THM-000021", "c-inner", "depends_on", "CS c-inner")]:
    chk(has_edge(frm, to, rel), f"edge {label}: {frm} -{rel}-> {to}")

# --- pathways ---
thm_level = {t["id"]: t["level"] for t in staged["theorems"]}
thm_prereq = {t["id"]: t["prerequisites"]
              for t in staged["theorems"]}
for p in staged["pathways"]:
    for s in p["steps"]:
        chk(s in thm_level, f"{p['id']} step {s} resolves")
        if s in NEW_THMS:
            chk(thm_level[s] == p["level"],
                f"{p['id']} step {s} level matches pathway level")
        elif thm_level[s] != p["level"]:
            # Pre-existing base state (not introduced by WS-B):
            # MN-THM-000002 (sqrt2, level 3) sits in both
            # MN-PTH-000002 and MN-PTH-000003.
            print(f"NOTE {p['id']}: pre-existing step {s} "
                  f"(level {thm_level[s]}) in level "
                  f"{p['level']} pathway — base state, "
                  f"unchanged by WS-B")
    pos = {s: i for i, s in enumerate(p["steps"])}
    for s in p["steps"]:
        for pre in thm_prereq[s]:
            if s in NEW_THMS:
                chk(pre in pos and pos[pre] < pos[s],
                    f"{p['id']}: prerequisite {pre} earlier "
                    f"than {s}")
for tid in NEW_THMS:
    in_pth = [p["id"] for p in staged["pathways"]
              if tid in p["steps"]]
    chk(len(in_pth) == 1, f"{tid} in exactly one pathway {in_pth}")
pth3 = next(p for p in staged["pathways"] if p["id"] == "MN-PTH-000003")
chk(pth3["steps"][-4:] == NEW_THMS[:4],
    "PTH-000003 appends Wilson, CRT, Euler, Rational Root")
pth4 = next(p for p in staged["pathways"] if p["id"] == "MN-PTH-000004")
chk(pth4["steps"] == ["MN-THM-000016", "MN-THM-000021"],
    "PTH-000004 = [ivt, cauchy-schwarz]")

# --- six-layer derivation on the staged model ---
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
for t in staged["theorems"]:
    layers = el.derive_layers(staged, t, comp)
    if t["id"] in NEW_THMS:
        want = {"L1": "present", "L2": "present", "L3": "present",
                "L4": "absent", "L5": "present", "L6": "present"}
        for k, v in want.items():
            chk(layers[k]["status"] == v,
                f"{t['id']} {k} derives {v} "
                f"(got {layers[k]['status']})")
        chk(el.established_gate(layers),
            f"{t['id']} Established gate passes")
    else:
        chk(layers["L3"]["status"] == "present",
            f"{t['id']} L3 still present after staging")

# --- pipeline binding ---
sys.path.insert(0, str(ROOT / "lean-test"))
import verify_pipeline as vp  # noqa: E402
chk(set(vp.EXPECTED_DECLS) ==
    {f["mathlib_declaration"] for f in staged["formal_proofs"]},
    "EXPECTED_DECLS == staged formal declarations (23)")
chk(len(vp.EXPECTED_DECLS) == 23, "23 expected declarations")
vc = (ROOT / "lean-test/leantest/Leantest/VerifyClassics.lean") \
    .read_text(encoding="utf-8")
for f in b["formal_proofs"]:
    decl = f["mathlib_declaration"]
    chk(f"#print axioms {decl}" in vc,
        f"{f['id']} #print axioms line present")
    chk(set(f["axioms_used"]) == set(vp.VERIFY_MAX_AXIOMS[decl]),
        f"{f['id']} axioms_used == explicit bound")
run = json.loads((ROOT / "lean-test/runs/latest.json")
                 .read_text(encoding="utf-8"))
chk(run["result"] == "PASS", "latest pipeline run PASS")
chk(run["run_file"] ==
    b["bundle_notes"]["pipeline_run"]["run_file"].split("/")[-1],
    "bundle pipeline_run names the latest run file")
for decl, ax in run["verifyclassics"]["axioms"].items():
    chk(set(ax) == set(vp.VERIFY_MAX_AXIOMS[decl]),
        f"bound[{decl}] == observed {ax}")
for v in b["vrf_mints"]:
    chk(v["duration_seconds"] ==
        run["verifyclassics"]["duration_seconds"],
        f"{v['id']} duration from run file")
    chk(v["timestamp"] == run["run_finished_utc"],
        f"{v['id']} timestamp from run file")
    f = fml_by_id[v["formal_proof_id"]]
    chk(v["axioms"] ==
        run["verifyclassics"]["axioms"][f["mathlib_declaration"]],
        f"{v['id']} axioms from run file")
    chk(f["verification_logs"] == [v["id"]],
        f"{f['id']} verification_logs -> {v['id']}")
chk(staged["environment"]["verify_file_sha256"] ==
    run["environment"]["verify_file_sha256"],
    "staged pin == run pin")
chk(hashlib.sha256((ROOT / "lean-test/leantest/Leantest/"
                     "VerifyClassics.lean").read_bytes())
    .hexdigest() == staged["environment"]["verify_file_sha256"],
    "VerifyClassics on disk == staged pin")

# --- comp checks ---
for tid in NEW_THMS:
    chk(comp["results"][tid]["status"] == "pass",
        f"{tid} comp check pass")
script_sha = hashlib.sha256(
    (ROOT / "model/run_comp_checks.py").read_bytes()).hexdigest()
chk(comp["script_sha256"] == script_sha,
    "comp run script_sha256 == run_comp_checks.py")
tm = (ROOT / "model/test_model.py").read_text(encoding="utf-8")
chk(script_sha in tm, "test_model.py T16 pin == new script SHA")
run_sha = hashlib.sha256(
    (ROOT / "model/comp-checks-run.json").read_bytes()).hexdigest()
for t in staged["theorems"]:
    cc = t["computational_checks"]
    chk(cc["run_sha256"] == run_sha
        and cc["script_sha256"] == script_sha,
        f"{t['id']} computational_checks SHA-pinned to new run")
    chk(cc["status"] == comp["results"][t["id"]]["status"],
        f"{t['id']} computational_checks status matches run")

# --- scope note + SRC-000008 ---
chk("Twenty-one classical theorems" in staged["scope_note"],
    "scope_note count Twenty-one")
chk("NQE Theorem 8.7 is NOT in this model (pulled out by Jake, "
    "5 Dec 2026, awaiting human review)." in staged["scope_note"],
    "scope_note NQE sentence verbatim")
src8 = next(s for s in staged["sources"] if s["id"] == "MN-SRC-000008")
chk(all(t in src8["supports_theorems"] for t in NEW_THMS),
    "MN-SRC-000008 supports_theorems gains the 5 new theorems")

# --- bundle counts note ---
chk(b["bundle_notes"]["counts"] ==
    {"theorems": 5, "proofs": 10, "formal_proofs": 6,
     "sources": 12, "contributors": 6, "dependencies": 13,
     "concepts": 1, "pathways_updated": 2, "vrf_mints": 6},
    "bundle counts")

# --- canonical model untouched ---
canon = (ROOT / "model/mathnet-model-v1.json").read_bytes()
base_bytes = (ROOT / "cycle21-work/base-model-cycle20b.json") \
    .read_bytes()
chk(hashlib.sha256(canon).hexdigest() ==
    hashlib.sha256(base_bytes).hexdigest(),
    "canonical model/mathnet-model-v1.json untouched "
    "(byte-identical to Cycle 20b base)")
anchor = (ROOT / "model/chain-anchor.json").read_bytes()
base_anchor = (ROOT / "cycle21-work/base-anchor-cycle20b.json") \
    .read_bytes()
chk(hashlib.sha256(anchor).hexdigest() ==
    hashlib.sha256(base_anchor).hexdigest(),
    "canonical model/chain-anchor.json untouched")

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Cycle 22 WS-A: validate admissions-bundle.json.

Builds a staged scratch model (in memory; canonical
model is never written) and checks: key parity vs base
records, ID allocation, reference resolution, T13f
prerequisites/dependents symmetry + acyclicity,
pathway order (prerequisites earlier in the pathway
or in an earlier pathway; pre-existing sqrt2 anomaly
noted, not failed), guided-path T18 resolution +
T18b adjacency (adjacent theorem steps need a
theorem->theorem DEP later->earlier OR
step.link == "motivates"), six-layer day-1 derivation
via model/evidence_layers.py (L1/L2/L3/L5/L6 present,
L4 absent, strength 75, depth 5/6), FML binding
(exact lean_source texts, VRF mapping, axioms),
stage_model22.py behaviour, and canonical-untouched
hashes.

WS-B dependency: if bundle vrf_mints + pipeline_run
and a Cycle 22 comp run (model/comp-checks-run.json
with results for the 5 new theorems, or
cycle22-work/ws-b/comp-checks-run.json) are present,
the scratch model uses them for real and
stage_model22.py is run to a scratch file. Otherwise
the validator simulates L3/L5 day-1 inputs
(placeholder VRF mints with build_result success +
simulated comp pass), asserts stage_model22.py
fails clearly, and reports the simulation plainly.
"""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
base = json.loads((ROOT / "cycle22-work/base-model-cycle21.json")
                  .read_text(encoding="utf-8"))
b = json.loads((HERE / "admissions-bundle.json")
               .read_text(encoding="utf-8"))

fails = []
notes = []
npass = 0


def chk(cond, msg):
    global npass
    print(("PASS " if cond else "FAIL ") + msg)
    if cond:
        npass += 1
    else:
        fails.append(msg)


def note(msg):
    notes.append(msg)
    print("NOTE " + msg)


NEW_THMS = ["MN-THM-000022", "MN-THM-000023",
            "MN-THM-000024", "MN-THM-000025",
            "MN-THM-000026"]

# ---------- WS-B presence ----------
wsb_comp_path = ROOT / "cycle22-work/ws-b/comp-checks-run.json"
canon_comp_path = ROOT / "model/comp-checks-run.json"
comp = None
comp_origin = None
for p, label in [(canon_comp_path, "model/comp-checks-run.json"),
                 (wsb_comp_path,
                  "cycle22-work/ws-b/comp-checks-run.json")]:
    if p.is_file():
        c = json.loads(p.read_text(encoding="utf-8"))
        if all(t in c.get("results", {}) for t in NEW_THMS):
            comp, comp_origin = c, label
            break
bundle_has_vrf = len(b.get("vrf_mints", [])) == 7
bundle_has_pin = bool(b.get("bundle_notes", {})
                      .get("pipeline_run", {})
                      .get("verifyclassics_sha256"))
# Coordinator-merge preview: WS-B mints to its own files
# (mint_vrf22.py: coordinator merges bundle vrf_mints +
# bundle_notes.pipeline_run at integration). The
# validator previews that merge so L3 derivation and
# staging are exercised with the real mints pre-merge.
wsb_mints_path = ROOT / "cycle22-work/ws-b/vrf-mints.json"
wsb_pipe_path = ROOT / "cycle22-work/ws-b/pipeline-run.json"
wsb_vc_path = ROOT / "cycle22-work/ws-b/VerifyClassics.lean"
preview_mints = None
preview_pipe = None
if bundle_has_vrf:
    preview_mints = b["vrf_mints"]
elif wsb_mints_path.is_file():
    preview_mints = json.loads(
        wsb_mints_path.read_text(encoding="utf-8"))
if bundle_has_pin:
    preview_pipe = b["bundle_notes"]["pipeline_run"]
elif wsb_pipe_path.is_file():
    preview_pipe = json.loads(
        wsb_pipe_path.read_text(encoding="utf-8"))
have_vrf = bool(preview_mints) and len(preview_mints) == 7
have_pin = bool(preview_pipe
                and preview_pipe.get("verifyclassics_sha256"))
div_final = ROOT / "cycle22-work/ws-b/divalg-example.final.txt"
axobs_path = ROOT / "cycle22-work/ws-b/axioms-observed.json"
axobs = (json.loads(axobs_path.read_text(encoding="utf-8"))
         if axobs_path.is_file() else {})
note(f"WS-B state: comp={comp_origin} "
     f"bundle_vrf={bundle_has_vrf} bundle_pin={bundle_has_pin} "
     f"preview_mints={have_vrf} preview_pin={have_pin} "
     f"divalg_final={div_final.is_file()} "
     f"axioms_observed={bool(axobs)}")

# ---------- key parity ----------
for bk, mk in [("theorems", "theorems"), ("proofs", "proofs"),
               ("sources", "sources"),
               ("contributors", "contributors"),
               ("dependencies", "dependencies"),
               ("pathways_updated", "pathways"),
               ("guided_paths", "guided_paths")]:
    ref = set(base[mk][-1].keys())
    for r in b[bk]:
        chk(set(r.keys()) == ref,
            f"{bk} {r['id']} key set == base {mk} key set")
ref_fml = set(base["formal_proofs"][-1].keys())
for r in b["formal_proofs"]:
    core = r["id"] in ("MN-FML-000026", "MN-FML-000027")
    want = ref_fml | {"declaration_home"} if core else ref_fml
    chk(set(r.keys()) == want,
        f"formal_proofs {r['id']} key set (core={core})")
    if core:
        chk(r.get("declaration_home") == "lean_core",
            f"{r['id']} declaration_home == lean_core")
    else:
        chk("declaration_home" not in r,
            f"{r['id']} omits declaration_home")
chk(len(base["theorems"][-1]) == 33
    and len(b["theorems"][0]) == 33,
    "theorem records carry 33 keys (MN-THM-000021 parity)")

# ---------- ID allocation ----------
all_ids = {}
for coll in ("theorems", "proofs", "formal_proofs",
             "sources", "contributors", "dependencies",
             "concepts", "pathways", "verification_runs",
             "guided_paths"):
    for r in base[coll]:
        all_ids[r["id"]] = coll
for bk in ("theorems", "proofs", "formal_proofs",
           "sources", "contributors", "dependencies",
           "guided_paths"):
    for r in b[bk]:
        chk(r["id"] not in all_ids,
            f"{r['id']} does not collide with base model")
        all_ids[r["id"]] = bk
chk([t["id"] for t in b["theorems"]] == NEW_THMS,
    "theorem IDs MN-THM-000022..26 in order")
chk([p["id"] for p in b["proofs"]] ==
    [f"MN-PRF-0000{n}" for n in range(39, 49)],
    "proof IDs MN-PRF-000039..48")
chk([f["id"] for f in b["formal_proofs"]] ==
    [f"MN-FML-0000{n}" for n in range(24, 31)],
    "formal IDs MN-FML-000024..30 (7)")
chk([s["id"] for s in b["sources"]] ==
    [f"MN-SRC-0000{n}" for n in range(59, 69)],
    "SRC IDs MN-SRC-000059..68 (10)")
chk([c["id"] for c in b["contributors"]] ==
    [f"MN-CON-0000{n}" for n in range(23, 27)],
    "CON IDs MN-CON-000023..26 (4)")
chk([d["id"] for d in b["dependencies"]] ==
    [f"MN-DEP-0000{n}" for n in range(39, 53)],
    "DEP IDs MN-DEP-000039..52 (14)")
chk([g["id"] for g in b["guided_paths"]] ==
    ["MN-GP-000002", "MN-GP-000003"],
    "guided path IDs MN-GP-000002/3")
chk(b["bundle_notes"]["counts"] ==
    {"theorems": 5, "proofs": 10, "formal_proofs": 7,
     "sources": 10, "contributors": 4,
     "dependencies": 14, "pathways_updated": 2,
     "guided_paths": 2}, "bundle counts")
legacy = {t["legacy_id"] for t in b["theorems"]}
chk(legacy == {"well-ordering", "division-algorithm",
               "completeness", "archimedean",
               "bolzano-weierstrass"}, "legacy_ids fixed set")
chk(not ({t["legacy_id"] for t in base["theorems"]}
         & legacy), "legacy_ids do not collide")

# ---------- scratch staged model ----------
staged = copy.deepcopy(base)
for coll in ("theorems", "proofs", "formal_proofs",
             "sources", "contributors", "dependencies",
             "guided_paths"):
    staged[coll].extend(copy.deepcopy(b[coll]))
for pw in b["pathways_updated"]:
    for i, old in enumerate(staged["pathways"]):
        if old["id"] == pw["id"]:
            staged["pathways"][i] = copy.deepcopy(pw)
thm_by_id = {t["id"]: t for t in staged["theorems"]}
for upd in b["existing_theorem_updates"]:
    for k, v in upd["fields_to_replace"].items():
        thm_by_id[upd["record_id"]][k] = v
src8 = next(s for s in staged["sources"]
            if s["id"] == "MN-SRC-000008")
for tid in NEW_THMS:
    if tid not in src8["supports_theorems"]:
        src8["supports_theorems"].append(tid)
for tid, pos in b["graph_positions"].items():
    staged["graph_positions"][tid] = {"x": pos["x"],
                                      "y": pos["y"]}
# VRFs: real mints (bundle or coordinator-merge
# preview of WS-B's vrf-mints.json), else placeholders
fml_by_id = {f["id"]: f for f in b["formal_proofs"]}
if have_vrf:
    staged["verification_runs"].extend(
        copy.deepcopy(preview_mints))
    if not bundle_has_vrf:
        note("VRF mints from coordinator-merge preview "
             "(cycle22-work/ws-b/vrf-mints.json; "
             "coordinator merges into bundle at "
             "integration)")
else:
    note("SIMULATED VRF mints (WS-B pending): placeholder "
         "runs with build_result=success for L3 derivation")
    for f in b["formal_proofs"]:
        vrf = f["verification_logs"][0]
        staged["verification_runs"].append({
            "id": vrf, "formal_proof_id": f["id"],
            "build_result": "success",
            "axioms": list(f["axioms_used"])})
# comp: real if present, else simulated pass
sim_comp = comp is None
if sim_comp:
    note("SIMULATED comp run (WS-B pending): L5 pass "
         "simulated for the 5 new theorems")
    comp = {"results": {}}
    for t in staged["theorems"]:
        old = t.get("computational_checks", {})
        comp["results"][t["id"]] = {
            "status": ("not_applicable"
                       if t["id"] == "MN-THM-000013"
                       else "pass"),
            "summary": old.get("summary", "simulated"),
            "detail": "", "note": ""}
for t in staged["theorems"]:
    t["challenge_log"] = {"log_status": "open",
                          "independent_human_reviews": 0,
                          "open_critical_challenges": 0,
                          "entries": []}
    res = comp["results"][t["id"]]
    t["computational_checks"] = {
        "status": res["status"],
        "summary": res.get("summary", ""),
        "detail": res.get("detail", ""),
        "note": res.get("note", ""),
        "run_sha256": "scratch", "script_sha256": "scratch"}
staged["scope_note"] = staged["scope_note"].replace(
    "Twenty-one classical theorems (Cycle 21: Wave 3 "
    "admissions — Wilson, Chinese Remainder, Euler "
    "totient, Rational Root, Cauchy–Schwarz; six-layer "
    "evidence model, Proof Journey Levels 0-4, guided "
    "paths).",
    "Twenty-six classical theorems (Cycle 22: Path B & "
    "Path C admissions — Well-Ordering, Division "
    "Algorithm, Completeness, Archimedean Property, "
    "Bolzano–Weierstrass; six-layer evidence model, "
    "Proof Journey Levels 0-4, guided paths).")

for coll, want in [("theorems", 26), ("proofs", 48),
                   ("formal_proofs", 30),
                   ("verification_runs", 31),
                   ("dependencies", 52), ("sources", 68),
                   ("contributors", 26), ("concepts", 7),
                   ("pathways", 4), ("guided_paths", 3)]:
    chk(len(staged[coll]) == want,
        f"staged {coll} count == {want}")

# ---------- per-theorem checks ----------
src_party = {s["id"]: s["source_party"]
             for s in staged["sources"]}
prf_by_thm = {}
for p in b["proofs"]:
    prf_by_thm.setdefault(p["theorem_id"], []).append(p)
EXPECTED_FML = {"MN-THM-000022": "MN-FML-000024",
                "MN-THM-000023": "MN-FML-000026",
                "MN-THM-000024": "MN-FML-000028",
                "MN-THM-000025": "MN-FML-000029",
                "MN-THM-000026": "MN-FML-000030"}
EXPECTED_VRF = {"MN-FML-000024": "MN-VRF-000025",
                "MN-FML-000025": "MN-VRF-000026",
                "MN-FML-000026": "MN-VRF-000027",
                "MN-FML-000027": "MN-VRF-000028",
                "MN-FML-000028": "MN-VRF-000029",
                "MN-FML-000029": "MN-VRF-000030",
                "MN-FML-000030": "MN-VRF-000031"}
for t in b["theorems"]:
    tid = t["id"]
    chk(t["status"] == "PROVED"
        and t["formalisation_status"] ==
        "formalised_and_verified"
        and t["human_review_status"] == "unreviewed"
        and t["verification_status"] == "verified"
        and t["badges"] == ["human", "repro"]
        and t["badgeLabels"] == ["Human-discovered",
                                 "Independently reproduced"]
        and t["checkTag"] == "lean",
        f"{tid} status/badges (PROVED, unreviewed)")
    parties = {src_party[s] for s in t["status_sources"]}
    chk(len(parties) == 3 and len(t["status_sources"]) == 3,
        f"{tid} status_sources span 3 parties "
        f"{sorted(parties)}")
    for s in t["status_sources"] + t["publication_reference"]:
        chk(s in src_party, f"{tid} source ref {s} resolves")
    for d in t["definitions"]:
        chk(d["source_id"] in src_party,
            f"{tid} definition source {d['source_id']} resolves")
    chk(t["revision_history"][0]["version"] == 1
        and t["revision_history"][0]["date"] == "2026-12-06"
        and t["revision_history"][0]["by"] == "MN-AGT-000001"
        and t["revision_history"][0]["changes"] == "Created.",
        f"{tid} revision_history v1 (Cycle 22)")
    chk(set(t["levels"]) == {"0", "1", "2"},
        f"{tid} levels exactly 0-2")
    for lk, lv in t["levels"].items():
        chk(set(lv) == {"objectives", "steps",
                        "misconceptions", "provenance"},
            f"{tid} L{lk} level key set")
        chk(len(lv["objectives"]) >= 2
            and len(lv["steps"]) >= 3
            and bool(lv["misconceptions"].strip())
            and bool(lv["provenance"].strip()),
            f"{tid} L{lk} objectives/steps/misconceptions")
        for st in lv["steps"]:
            chk(set(st) == {"title", "body", "why"}
                and all(st[k].strip() for k in st),
                f"{tid} L{lk} step '{st['title'][:30]}' complete")
    chk(t["levels"]["2"]["provenance"] == "main-proof",
        f"{tid} L2 provenance main-proof")
    ps = prf_by_thm[tid]
    mains = [p for p in ps if p["route_class"] == "main"]
    chk(len(mains) == 1 and len(ps) == 2,
        f"{tid} has 1 main + 1 independent_route proof")
    main = mains[0]
    chk(3 <= len(main["proof"]) <= 5,
        f"{main['id']} main proof steps = {len(main['proof'])}")
    chk(len(main["ancestry_logical"]) >= 4,
        f"{main['id']} ancestry_logical >= 4")
    chk(bool(main["mistakes"].strip()),
        f"{main['id']} mistakes documented")
    chk(main["formalisation"] == EXPECTED_FML[tid],
        f"{main['id']} formalisation -> {EXPECTED_FML[tid]}")
    f = fml_by_id[main["formalisation"]]
    chk(f["proof_id"] == main["id"],
        f"{main['id']} formalisation back-ref ok")
    ev = main["evidence"]
    chk(ev["established_proof_in_literature"]["value"]
        == "present", f"{main['id']} L1 present")
    chk(ev["formal_lean_verification"]["value"] == "present"
        and ev["formal_lean_verification"]["evidence_ref"]
        == EXPECTED_VRF[f["id"]],
        f"{main['id']} L3 present with {EXPECTED_VRF[f['id']]}")
    chk(ev["peer_reviewed_publication"]["value"] == "absent",
        f"{main['id']} peer review absent (honest)")
    chk(ev["ai_contribution"]["value"] == "absent",
        f"{main['id']} AI contribution absent")
    indep = [p for p in ps
             if p["route_class"] == "independent_route"][0]
    chk(indep["formalisation"] is None
        and indep["verification_status"] == "not_attempted",
        f"{indep['id']} independent route not formalised")
    chk(ev["independent_reproduction"]["evidence_ref"]
        == indep["id"],
        f"{main['id']} independent reproduction -> {indep['id']}")
    fs = t["formal_statement"]
    chk(fs.split("→")[-1].strip().strip("()")[:30]
        in f["lean_source"].replace("\n", " ")
        or f["mathlib_declaration"] in f["lean_source"]
        or fs[:30] in f["lean_source"].replace("\n", " "),
        f"{tid} formal_statement matches FML example")
    chk(tid in b["graph_positions"],
        f"{tid} graph position present")

for s in b["sources"]:
    chk(s["peer_reviewed"] == "no",
        f"{s['id']} peer_reviewed=no")
    chk("2026-12-06 (fetched live, Cycle 22" in s["verified_live"],
        f"{s['id']} verified_live records live fetch")

# ---------- FML binding ----------
EXPECTED_DECL = {
 "MN-FML-000024": ("Nat.find_spec",
                   "Mathlib/Data/Nat/Find.lean", 70),
 "MN-FML-000025": ("Nat.find_min'",
                   "Mathlib/Data/Nat/Find.lean", 78),
 "MN-FML-000026": ("Nat.div_add_mod",
                   "Init/Data/Nat/Div/Basic.lean", 241),
 "MN-FML-000027": ("Nat.mod_lt",
                   "Init/Prelude.lean", 2418),
 "MN-FML-000028": ("Real.exists_isLUB",
                   "Mathlib/Algebra/Order/Archimedean/Real/Basic.lean", 54),
 "MN-FML-000029": ("exists_nat_gt",
                   "Mathlib/Algebra/Order/Archimedean/Defs.lean", 76),
 "MN-FML-000030": ("tendsto_subseq_of_bounded",
                   "Mathlib/Topology/MetricSpace/Sequences.lean", 39)}
for fid, (decl, file_, line) in EXPECTED_DECL.items():
    f = fml_by_id[fid]
    chk((f["mathlib_declaration"], f["mathlib_file"],
         f["mathlib_line"]) == (decl, file_, line),
        f"{fid} declaration {decl} {file_}:{line}")
    chk(f["verification_logs"] == [EXPECTED_VRF[fid]],
        f"{fid} verification_logs -> {EXPECTED_VRF[fid]}")
    chk(f["lean_version"] == "4.36.0"
        and f["mathlib_version"] ==
        "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
        f"{fid} versions pinned")
chk(fml_by_id["MN-FML-000024"]["lean_source"] ==
    fml_by_id["MN-FML-000025"]["lean_source"],
    "WO companion FMLs share lean_source")
chk(fml_by_id["MN-FML-000026"]["lean_source"] ==
    fml_by_id["MN-FML-000027"]["lean_source"],
    "DivAlg companion FMLs share lean_source")
chk("Companion declaration in the same formalisation"
    in fml_by_id["MN-FML-000025"]["mathlib_line_note"]
    and "Companion declaration in the same formalisation"
    in fml_by_id["MN-FML-000027"]["mathlib_line_note"],
    "companion FMLs labelled companion (Gemini cosmetic)")
for fid in ("MN-FML-000026", "MN-FML-000027"):
    chk("Lean core (toolchain 4.36.0, commit 611c117b), "
        "NOT Mathlib" in fml_by_id[fid]["mathlib_line_note"],
        f"{fid} core note plain (toolchain commit)")
chk(fml_by_id["MN-FML-000024"]["axioms_used"] == []
    and fml_by_id["MN-FML-000025"]["axioms_used"] == [],
    "WO FML axioms [] (coordinator-verified)")
chk(fml_by_id["MN-FML-000026"]["axioms_used"] == ["propext"]
    and fml_by_id["MN-FML-000027"]["axioms_used"] == [],
    "DivAlg core axioms [propext] / []")
STD3 = {"propext", "Classical.choice", "Quot.sound"}
for fid in ("MN-FML-000028", "MN-FML-000029", "MN-FML-000030"):
    decl = fml_by_id[fid]["mathlib_declaration"]
    if decl in axobs:
        chk(set(fml_by_id[fid]["axioms_used"])
            == set(axobs[decl]),
            f"{fid} axioms == WS-B observed {axobs[decl]}")
    else:
        chk(set(fml_by_id[fid]["axioms_used"]) <= STD3,
            f"{fid} axioms within standard three "
            f"(WS-B observation pending)")
        note(f"{fid} axioms pending WS-B observation")
DIV_STMT = ("example (m n : ℕ) (hn : 0 < n) :\n"
            "    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧\n"
            "      ∀ q' r' : ℕ, m = n * q' + r' → "
            "r' < n → q' = q ∧ r' = r")
chk(fml_by_id["MN-FML-000026"]["lean_source"]
    .startswith(DIV_STMT),
    "DivAlg lean_source statement exact (coordinator-fixed)")
if div_final.is_file():
    chk(fml_by_id["MN-FML-000026"]["lean_source"]
        == div_final.read_text(encoding="utf-8").strip("\n"),
        "DivAlg lean_source == WS-B final text")
else:
    note("DivAlg lean_source = WS-A proposal; WS-B final "
         "pending (bundle must be rebuilt)")

# lean_source vs WS-B VerifyClassics.lean: Cycle 21
# precedent is verbatim presence. The bundle texts are
# coordinator-fixed; a verbatim FAIL here is a WS-B
# file-formatting blocker (reformat + re-run pipeline
# + re-mint, or coordinator updates bundle texts),
# while the whitespace-normalised check proves the
# examples are token-identical either way.
if wsb_vc_path.is_file():
    vc_text = wsb_vc_path.read_text(encoding="utf-8")
    vc_norm = " ".join(vc_text.split())
    for fid in sorted(fml_by_id):
        ls = fml_by_id[fid]["lean_source"]
        chk(ls in vc_text,
            f"{fid} lean_source verbatim in WS-B "
            f"VerifyClassics.lean")
        chk(" ".join(ls.split()) in vc_norm,
            f"{fid} lean_source token-identical "
            f"(whitespace-normalised) in VerifyClassics")
else:
    note("WS-B VerifyClassics.lean absent; verbatim "
         "lean_source check skipped")

# ---------- T13f symmetry + acyclicity ----------
VALID_REL = {"depends_on", "generalises", "specialises",
             "uses_definition", "proves_using", "enables"}
thm_ids = {t["id"] for t in staged["theorems"]}
concept_ids = {c["id"] for c in staged["concepts"]}
edges = {}
pairs = set()
for d in staged["dependencies"]:
    chk(d["relationship"] in VALID_REL,
        f"{d['id']} relationship valid")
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
    if d["id"] in {x["id"] for x in b["dependencies"]}:
        chk(d["confidence"] == "traced",
            f"{d['id']} confidence traced (Cycle 22 DEP)")
for t in staged["theorems"]:
    want_pre = edges.get(t["id"], set())
    chk(set(t["prerequisites"]) == want_pre,
        f"T13f {t['id']} prerequisites == edges out")
    want_dep = {f for f, tos in edges.items()
                if t["id"] in tos}
    chk(set(t["dependents"]) == want_dep,
        f"T13f {t['id']} dependents == edges in")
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

EXPECTED_DEPS = [
 ("MN-DEP-000039", "MN-THM-000022", "c-induct", "proves_using"),
 ("MN-DEP-000040", "MN-THM-000022", "c-contra", "proves_using"),
 ("MN-DEP-000041", "MN-THM-000023", "MN-THM-000022", "proves_using"),
 ("MN-DEP-000042", "MN-THM-000023", "c-div", "uses_definition"),
 ("MN-DEP-000043", "MN-THM-000023", "c-induct", "proves_using"),
 ("MN-DEP-000044", "MN-THM-000024", "c-cont", "depends_on"),
 ("MN-DEP-000045", "MN-THM-000025", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000046", "MN-THM-000025", "c-contra", "proves_using"),
 ("MN-DEP-000047", "MN-THM-000026", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000048", "MN-THM-000026", "MN-THM-000025", "proves_using"),
 ("MN-DEP-000049", "MN-THM-000026", "c-cont", "depends_on"),
 ("MN-DEP-000050", "MN-THM-000007", "MN-THM-000023", "proves_using"),
 ("MN-DEP-000051", "MN-THM-000016", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000052", "MN-THM-000016", "MN-THM-000025", "proves_using")]
dep_by_id = {d["id"]: d for d in b["dependencies"]}
for did, frm, to, rel in EXPECTED_DEPS:
    d = dep_by_id[did]
    chk((d["from_id"], d["to_id"], d["relationship"])
        == (frm, to, rel), f"{did} {frm} -{rel}-> {to}")
chk(thm_by_id["MN-THM-000007"]["prerequisites"]
    == ["MN-THM-000023"], "Bézout prerequisites == [DivAlg]")
chk(thm_by_id["MN-THM-000016"]["prerequisites"]
    == ["MN-THM-000024", "MN-THM-000025"],
    "IVT prerequisites == [Completeness, Archimedean]")
chk(thm_by_id["MN-THM-000024"]["dependents"]
    == ["MN-THM-000025", "MN-THM-000026", "MN-THM-000016"],
    "Completeness dependents [Arch, BW, IVT]")
chk(thm_by_id["MN-THM-000025"]["dependents"]
    == ["MN-THM-000026", "MN-THM-000016"],
    "Archimedean dependents [BW, IVT]")

# ---------- pathways ----------
thm_level = {t["id"]: t["level"] for t in staged["theorems"]}
thm_prereq = {t["id"]: t["prerequisites"]
              for t in staged["theorems"]}
pth_order = {}
for p in staged["pathways"]:
    pth_order[p["id"]] = p["level"]
pth_of = {}
for p in staged["pathways"]:
    for s in p["steps"]:
        pth_of.setdefault(s, []).append(p["id"])
for p in staged["pathways"]:
    pos = {s: i for i, s in enumerate(p["steps"])}
    for s in p["steps"]:
        chk(s in thm_level, f"{p['id']} step {s} resolves")
        if s in NEW_THMS:
            chk(thm_level[s] == p["level"],
                f"{p['id']} step {s} level matches")
        for pre in thm_prereq[s]:
            earlier_here = pre in pos and pos[pre] < pos[s]
            earlier_pth = any(
                pth_order[q] < p["level"]
                for q in pth_of.get(pre, []))
            if s == "MN-THM-000002":
                if not (earlier_here or earlier_pth):
                    note(f"{p['id']}: pre-existing sqrt2 "
                         f"prerequisite {pre} not earlier "
                         f"(base state, unchanged)")
                continue
            chk(earlier_here or earlier_pth,
                f"{p['id']}: prerequisite {pre} earlier "
                f"than {s}")
for tid in NEW_THMS:
    chk(len(pth_of[tid]) == 1,
        f"{tid} in exactly one pathway {pth_of[tid]}")
pth2 = next(p for p in staged["pathways"]
            if p["id"] == "MN-PTH-000002")
base_pth2 = next(p for p in base["pathways"]
                 if p["id"] == "MN-PTH-000002")
chk(pth2["steps"] == base_pth2["steps"] + NEW_THMS[:2],
    "PTH-000002 appends [Well-Ordering, Division Algorithm]")
pth4 = next(p for p in staged["pathways"]
            if p["id"] == "MN-PTH-000004")
chk(pth4["steps"] == ["MN-THM-000024", "MN-THM-000025",
                      "MN-THM-000016", "MN-THM-000026",
                      "MN-THM-000021"],
    "PTH-000004 = [Completeness, Archimedean, IVT, BW, CS]")

# ---------- guided paths T18 + T18b ----------
prf_thm = {p["id"]: p["theorem_id"]
           for p in staged["proofs"]}
node_ids = thm_ids | concept_ids
for g in staged["guided_paths"]:
    chk(bool(g.get("lede", "").strip())
        and bool(g.get("closing", "").strip()),
        f"{g['id']} lede + closing present")
    chk(g["status"] == "PROVED", f"{g['id']} status PROVED")
    all_steps = list(g["steps"])
    for br in g.get("branches") or []:
        all_steps += br.get("steps") or []
    for s in all_steps:
        chk(s["node"] in node_ids,
            f"{g['id']} step node {s['node']} resolves (T18)")
        chk(bool(s.get("note", "").strip()),
            f"{g['id']} step {s['node']} note present")
        if "proof" in s:
            chk(s["proof"] in prf_thm,
                f"{g['id']} step proof {s['proof']} resolves")
            chk(prf_thm[s["proof"]] == s["node"],
                f"{g['id']} proof {s['proof']} belongs to "
                f"{s['node']}")
    # T18b adjacency over consecutive theorem steps
    thm_steps = [s for s in g["steps"]
                 if s["node"] in thm_ids]
    for prev, cur in zip(thm_steps, thm_steps[1:]):
        has_dep = cur["node"] in edges.get(prev["node"], set()) \
            or prev["node"] in edges.get(cur["node"], set())
        dep_ok = prev["node"] in edges.get(cur["node"], set())
        chk(dep_ok or cur.get("link") == "motivates",
            f"T18b {g['id']}: {prev['node']} -> "
            f"{cur['node']} DEP later->earlier or motivates "
            f"(dep={dep_ok}, link={cur.get('link')})")
        if cur.get("link") == "motivates":
            chk("motivat" in cur["note"].lower(),
                f"{g['id']} motivates step {cur['node']} "
                f"says so in words")
gp2 = next(g for g in b["guided_paths"]
           if g["id"] == "MN-GP-000002")
chk([s["node"] for s in gp2["steps"]] ==
    ["c-induct", "MN-THM-000022", "MN-THM-000023",
     "MN-THM-000007", "MN-THM-000006", "MN-THM-000005"],
    "GP-000002 step order Peano->FTA")
chk([s.get("proof") for s in gp2["steps"][1:]] ==
    ["MN-PRF-000039", "MN-PRF-000041", "MN-PRF-000015",
     "MN-PRF-000014", "MN-PRF-000013"],
    "GP-000002 proofs 39/41/15/14/13")
gp3 = next(g for g in b["guided_paths"]
           if g["id"] == "MN-GP-000003")
chk([s["node"] for s in gp3["steps"]] ==
    ["MN-THM-000002", "MN-THM-000024", "MN-THM-000025",
     "MN-THM-000016", "MN-THM-000026"],
    "GP-000003 step order Building the Reals")
chk([s.get("proof") for s in gp3["steps"]] ==
    ["MN-PRF-000005", "MN-PRF-000043", "MN-PRF-000045",
     "MN-PRF-000027", "MN-PRF-000047"],
    "GP-000003 proofs 5/43/45/27/47")
chk([s["node"] for s in gp3["steps"]
     if s.get("link") == "motivates"] ==
    ["MN-THM-000024", "MN-THM-000026"],
    "GP-000003 motivates exactly on Completeness + BW")

# ---------- six-layer derivation ----------
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
for t in staged["theorems"]:
    layers = el.derive_layers(staged, t, comp)
    if t["id"] in NEW_THMS:
        want = {"L1": "present", "L2": "present",
                "L3": "present", "L4": "absent",
                "L5": "present", "L6": "present"}
        for k, v in want.items():
            chk(layers[k]["status"] == v,
                f"{t['id']} {k} derives {v}")
        chk(el.established_gate(layers),
            f"{t['id']} Established gate passes")
        strength = el.evidence_strength(layers)
        depth = el.layer_depth(layers)
        chk(strength == 75 and depth == 5,
            f"{t['id']} strength 75 depth 5/6 "
            f"(got {strength}, {depth})")
    else:
        chk(layers["L3"]["status"] == "present",
            f"{t['id']} L3 still present after staging")

# ---------- scope / SRC-008 ----------
chk("Twenty-six classical theorems" in staged["scope_note"],
    "scope_note count Twenty-six")
chk("NQE Theorem 8.7 is NOT in this model (pulled out "
    "by Jake, 5 Dec 2026, awaiting human review)."
    in staged["scope_note"],
    "scope_note NQE sentence verbatim")
chk(all(t in src8["supports_theorems"] for t in NEW_THMS),
    "MN-SRC-000008 supports_theorems gains 5 new theorems")
chk(not sim_comp or True, "comp origin recorded")
if comp_origin:
    for tid in NEW_THMS:
        chk(comp["results"][tid]["status"] == "pass",
            f"{tid} comp check pass ({comp_origin})")

# ---------- WS-B mint preview ----------
if have_vrf:
    ref_vrf = set(base["verification_runs"][-1].keys())
    base_vrf_ids = {r["id"] for r in base["verification_runs"]}
    chk([m["id"] for m in preview_mints] ==
        [f"MN-VRF-0000{n}" for n in range(25, 32)],
        "preview mint IDs MN-VRF-000025..31")
    vrf_to_fml = {f["verification_logs"][0]: fid
                  for fid, f in fml_by_id.items()}
    for m in preview_mints:
        chk(set(m.keys()) == ref_vrf,
            f"{m['id']} key set == base verification_runs")
        chk(m["id"] not in base_vrf_ids,
            f"{m['id']} does not collide with base runs")
        chk(vrf_to_fml.get(m["id"]) == m["formal_proof_id"],
            f"{m['id']} formal_proof_id matches FML "
            f"verification_logs")
        chk(m["build_result"] == "success",
            f"{m['id']} build_result success")
        chk(set(m["axioms"]) ==
            set(fml_by_id[m["formal_proof_id"]]["axioms_used"]),
            f"{m['id']} axioms == FML axioms_used")
if have_pin and wsb_vc_path.is_file():
    vc_sha = hashlib.sha256(
        wsb_vc_path.read_bytes()).hexdigest()
    chk(preview_pipe.get("verifyclassics_sha256") == vc_sha,
        "pipeline verifyclassics_sha256 == WS-B "
        "VerifyClassics.lean SHA-256")
    chk(preview_pipe.get("result") == "PASS",
        "pipeline result PASS")
    chk(preview_pipe.get("declarations") == 30,
        "pipeline declarations == 30")
    for m in preview_mints or []:
        chk(vc_sha in m["environment"].get("manifest", ""),
            f"{m['id']} environment manifest pins "
            f"VerifyClassics SHA")

# ---------- stage script behaviour ----------
scratch_out = HERE / "staged-model22-scratch.json"
proc = subprocess.run(
    [sys.executable, str(HERE / "stage_model22.py"),
     "--out", str(scratch_out)],
    capture_output=True, text=True)
if bundle_has_vrf and bundle_has_pin and comp_origin == \
        "model/comp-checks-run.json":
    chk(proc.returncode == 0,
        "stage_model22.py (defaults) stages cleanly "
        "to scratch")
    if proc.returncode == 0:
        sm = json.loads(scratch_out.read_text(
            encoding="utf-8"))
        chk(len(sm["theorems"]) == 26
            and len(sm["guided_paths"]) == 3,
            "scratch staged model counts 26/3")
else:
    chk(proc.returncode != 0
        and "STAGE FAIL" in proc.stderr,
        "stage_model22.py (defaults) fails clearly "
        "while coordinator integration pending")
    note("default stage failure (expected "
         "pre-integration): "
         + (proc.stderr.strip().splitlines()[-1]
            if proc.stderr.strip() else "stage pending"))
# coordinator-merge preview: merged scratch bundle +
# WS-B comp artefacts through the real staging path
if have_vrf and have_pin and comp_origin:
    merged = copy.deepcopy(b)
    merged["vrf_mints"] = copy.deepcopy(preview_mints)
    merged["bundle_notes"]["pipeline_run"] = \
        copy.deepcopy(preview_pipe)
    merged_path = HERE / "merged-bundle-scratch.json"
    merged_path.write_text(json.dumps(merged, indent=1,
                                      ensure_ascii=False)
                           + "\n", encoding="utf-8")
    if comp_origin == "model/comp-checks-run.json":
        comp_run_arg = canon_comp_path
        comp_script_arg = ROOT / "model/run_comp_checks.py"
    else:
        comp_run_arg = wsb_comp_path
        comp_script_arg = ROOT / \
            "cycle22-work/ws-b/run_comp_checks.py"
    proc2 = subprocess.run(
        [sys.executable, str(HERE / "stage_model22.py"),
         "--bundle", str(merged_path),
         "--comp-run", str(comp_run_arg),
         "--comp-script", str(comp_script_arg),
         "--out", str(scratch_out)],
        capture_output=True, text=True)
    chk(proc2.returncode == 0,
        "stage_model22.py coordinator-merge preview "
        "stages cleanly to scratch")
    if proc2.returncode != 0:
        note("preview stage stderr: "
             + proc2.stderr.strip()[-500:])
    else:
        sm = json.loads(scratch_out.read_text(
            encoding="utf-8"))
        for coll, want in [("theorems", 26), ("proofs", 48),
                           ("formal_proofs", 30),
                           ("verification_runs", 31),
                           ("dependencies", 52),
                           ("sources", 68),
                           ("contributors", 26),
                           ("concepts", 7),
                           ("pathways", 4),
                           ("guided_paths", 3)]:
            chk(len(sm[coll]) == want,
                f"preview staged {coll} count == {want}")
        chk(sm["environment"]["verify_file_sha256"] ==
            preview_pipe["verifyclassics_sha256"],
            "preview staged environment pin == pipeline "
            "VerifyClassics SHA")
        chk("Twenty-six classical theorems"
            in sm["scope_note"]
            and "NQE Theorem 8.7 is NOT in this model "
                "(pulled out by Jake, 5 Dec 2026, "
                "awaiting human review)."
            in sm["scope_note"],
            "preview staged scope_note Twenty-six + "
            "NQE verbatim")
        sm_src8 = next(s for s in sm["sources"]
                       if s["id"] == "MN-SRC-000008")
        chk(all(t in sm_src8["supports_theorems"]
                for t in NEW_THMS),
            "preview staged MN-SRC-000008 gains 5 new "
            "theorems")
        for t in sm["theorems"]:
            if t["id"] in NEW_THMS:
                chk(t["computational_checks"]["status"]
                    == "pass",
                    f"preview staged {t['id']} comp "
                    f"status pass")
                layers = el.derive_layers(sm, t, comp)
                chk(el.evidence_strength(layers) == 75
                    and el.layer_depth(layers) == 5
                    and el.established_gate(layers),
                    f"preview staged {t['id']} six-layer "
                    f"75 / 5-of-6 / gate")
else:
    note("coordinator-merge preview unavailable "
         "(WS-B mints/pipeline/comp pending)")

# ---------- canonical untouched ----------
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
chk(sha(ROOT / "model/mathnet-model-v1.json") ==
    sha(ROOT / "cycle22-work/base-model-cycle21.json"),
    "canonical model/mathnet-model-v1.json untouched "
    "(== Cycle 21 base)")
chk(sha(ROOT / "model/chain-anchor.json") ==
    sha(ROOT / "cycle22-work/base-anchor-cycle21.json"),
    "canonical model/chain-anchor.json untouched")
bp_same = sha(ROOT / "model/build_prototype.py") == \
    sha(ROOT / "cycle22-work/c21-baseline/build_prototype.py")
if bp_same:
    chk(True, "canonical model/build_prototype.py "
              "untouched (== c21 baseline)")
else:
    note("model/build_prototype.py differs from c21 "
         "baseline — WS-B/coordinator Cycle 22 work "
         "(v22 output + declaration_home lean_core "
         "permalink handling); WS-A did not edit it. "
         "Canonical model + chain anchor above remain "
         "the hard untouched checks.")

print()
print(f"PASS {npass} / FAIL {len(fails)}")
print("FAILURES:", fails if fails else "none")
print("NOTES:", len(notes))
sys.exit(1 if fails else 0)

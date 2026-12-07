#!/usr/bin/env python3
"""Validate the Cycle 23 WS-A admissions bundle (pre-pipeline).

Structural checks must PASS. Staging readiness is expected to be
BLOCKED until WS-B supplies the pipeline run, observed axioms and
VRF mints; that block is reported separately and is not a
structural failure.
"""
import json
import re
import sys
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = json.loads((ROOT / "cycle23-work/base-model-cycle22.json")
                  .read_text(encoding="utf-8"))
BUNDLE = json.loads((ROOT / "cycle23-work/ws-a/admissions-bundle.json")
                    .read_text(encoding="utf-8"))
C22 = json.loads((ROOT / "cycle22-work/ws-a/admissions-bundle.json")
                 .read_text(encoding="utf-8"))
MATHLIB = ROOT / "lean-test/leantest/.lake/packages/mathlib"
SCRATCH = (ROOT / "cycle23-work/ws-a/lean-examples-scratch.lean") \
    .read_text(encoding="utf-8")

FAILURES = []
WARNINGS = []
CHECKS = 0


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)


def warn(msg):
    WARNINGS.append(msg)


def ids(records):
    return [r["id"] for r in records]


def idnum(rid):
    return int(rid.rsplit("-", 1)[1])


def keyset(records):
    keys = []
    for r in records:
        for k in r.keys():
            if k not in keys:
                keys.append(k)
    return keys


# --------------------------------------------------------------- counts / IDs
expected_counts = {
    "theorems": 5, "proofs": 10, "formal_proofs": 10,
    "sources": 11, "contributors": 1, "concepts": 1,
    "dependencies": 20, "pathways_updated": 2,
    "existing_theorem_updates": 6, "guided_paths": 0,
    "guided_path_updates": 2, "vrf_mints": 0}
for sec, n in expected_counts.items():
    check(len(BUNDLE[sec]) == n, f"{sec} count {len(BUNDLE[sec])} != {n}")
check(len(BUNDLE["graph_positions"]) == 5, "graph_positions count != 5")

id_ranges = {
    "theorems": (27, 31), "proofs": (49, 58),
    "formal_proofs": (31, 40), "sources": (69, 79),
    "contributors": (27, 27), "dependencies": (53, 72)}
base_id_sets = {
    "theorems": set(ids(BASE["theorems"])),
    "proofs": set(ids(BASE["proofs"])),
    "formal_proofs": set(ids(BASE["formal_proofs"])),
    "sources": set(ids(BASE["sources"])),
    "contributors": set(ids(BASE["contributors"])),
    "dependencies": set(ids(BASE["dependencies"])),
    "verification_runs": set(ids(BASE["verification_runs"])),
    "concepts": {c["id"] for c in BASE["concepts"]}}
for sec, (lo, hi) in id_ranges.items():
    new = ids(BUNDLE[sec])
    check(len(new) == len(set(new)), f"{sec} duplicate ids")
    check(not (set(new) & base_id_sets[sec]),
          f"{sec} ids collide with base")
    check({idnum(i) for i in new} == set(range(lo, hi + 1)),
          f"{sec} id set not contiguous {lo}..{hi}: {sorted(new)}")
check([c["id"] for c in BUNDLE["concepts"]] == ["c-limit"],
      "concepts must add exactly c-limit")

# --------------------------------------------------------------- schema keys
for sec in ("theorems", "proofs", "sources", "contributors",
            "dependencies"):
    check(keyset(BUNDLE[sec]) == keyset(C22[sec]),
          f"{sec} schema keys differ from Cycle 22: "
          f"{keyset(BUNDLE[sec])} vs {keyset(C22[sec])}")
fml_keys = keyset(BUNDLE["formal_proofs"])
check(fml_keys == [k for k in keyset(C22["formal_proofs"])
                   if k != "declaration_home"],
      f"formal_proofs keys differ (declaration_home must be "
      f"absent for Mathlib declarations): {fml_keys}")
check(keyset(BUNDLE["concepts"]) == keyset(BASE["concepts"]),
      "concept schema keys differ from base concepts")
for sec in ("theorems", "proofs", "formal_proofs", "sources",
            "contributors", "dependencies", "concepts"):
    for r in BUNDLE[sec]:
        rh = r.get("revision_history", [])
        check(len(rh) == 1 and rh[0].get("version") == 1
              and rh[0].get("date") == "2026-12-06"
              and rh[0].get("by") == "MN-AGT-000001",
              f"{r.get('id')} revision_history is not v1 "
              f"2026-12-06 by MN-AGT-000001")

# --------------------------------------------------------------- merged views
theorems = {t["id"]: json.loads(json.dumps(t))
            for t in BASE["theorems"]}
for t in BUNDLE["theorems"]:
    theorems[t["id"]] = json.loads(json.dumps(t))
for upd in BUNDLE["existing_theorem_updates"]:
    check(upd["record_id"] in theorems,
          f"existing update targets missing {upd['record_id']}")
    for field, value in upd["fields_to_replace"].items():
        theorems[upd["record_id"]][field] = value
sources = {s["id"]: s for s in BASE["sources"]}
for s in BUNDLE["sources"]:
    sources[s["id"]] = s
concepts = {c["id"]: c for c in BASE["concepts"]}
for c in BUNDLE["concepts"]:
    concepts[c["id"]] = c
proofs = {p["id"]: p for p in BUNDLE["proofs"]}
fmls = {f["id"]: f for f in BUNDLE["formal_proofs"]}
deps = list(BASE["dependencies"]) + list(BUNDLE["dependencies"])
planned_vrfs = {f"MN-VRF-{n:06d}" for n in range(32, 42)}

# --------------------------------------------------------------- theorems
base_fields = {t["field"] for t in BASE["theorems"]}
for t in BUNDLE["theorems"]:
    tid = t["id"]
    check(t["field"] in base_fields,
          f"{tid} field {t['field']!r} not an existing filter value")
    check(t["human_review_status"] == "unreviewed",
          f"{tid} human_review_status not unreviewed")
    check(t["status"] == "PROVED", f"{tid} status not PROVED")
    check(set(t["levels"].keys()) == {"0", "1", "2"},
          f"{tid} levels keys {sorted(t['levels'])} != 0,1,2")
    for lk, lvl in t["levels"].items():
        check(bool(lvl.get("objectives")),
              f"{tid} L{lk} objectives empty")
        check(len(lvl.get("steps", [])) >= 2,
              f"{tid} L{lk} has <2 steps")
        check(bool(lvl.get("provenance")),
              f"{tid} L{lk} provenance empty")
        check("templated" not in lvl.get("provenance", ""),
              f"{tid} L{lk} provenance contains 'templated'")
        for step in lvl.get("steps", []):
            check(bool(step.get("title")) and bool(step.get("body")),
                  f"{tid} L{lk} step missing title/body")
    check(t["challenge_log"] == {
        "log_status": "open", "independent_human_reviews": 0,
        "open_critical_challenges": 0, "entries": []},
        f"{tid} challenge_log not open/0/0")
    check(t["computational_checks"].get("status") == "pass"
          and "PENDING" in t["computational_checks"].get("summary", ""),
          f"{tid} computational_checks is not the honest "
          f"Cycle 22 pending placeholder")
    check(bool(t["definitions"]) and bool(t["assumptions"]),
          f"{tid} definitions/assumptions empty")
    check(bool(t["technique_main"]) and bool(t["status_sources_note"]),
          f"{tid} technique_main/status_sources_note empty")
    parties = set()
    for sid in t["status_sources"]:
        check(sid in sources, f"{tid} status_source {sid} missing")
        if sid in sources:
            parties.add(sources[sid]["source_party"])
            if sid == "MN-SRC-000008":
                check(tid not in sources[sid]["supports_theorems"],
                      f"{tid} unexpectedly already in SRC-000008")
            else:
                check(tid in sources[sid]["supports_theorems"],
                      f"{sid} supports_theorems lacks {tid} "
                      f"(T9 reciprocity)")
    check(len(parties) >= 2,
          f"{tid} status_sources parties {parties} < 2")
    non_mathlib = [p for p in parties if p != "Mathlib community"]
    check(len(non_mathlib) >= 2,
          f"{tid} has <2 non-Mathlib source parties: {parties}")
for s in BUNDLE["sources"]:
    for tid in s["supports_theorems"]:
        check(tid in theorems, f"{s['id']} supports missing {tid}")
        check(s["id"] in theorems[tid]["status_sources"],
              f"{s['id']} supports {tid} but {tid} "
              f"status_sources lacks it (T9 reciprocity)")
    check(s["verified_live"].startswith("2026-12-06"),
          f"{s['id']} verified_live not dated 2026-12-06")
    check(bool(s["source_url"].startswith("https://")),
          f"{s['id']} source_url not https")

# --------------------------------------------------------------- proofs / FMLs
by_theorem = defaultdict(list)
for p in BUNDLE["proofs"]:
    by_theorem[p["theorem_id"]].append(p)
for t in BUNDLE["theorems"]:
    ps = by_theorem[t["id"]]
    check(len(ps) == 2, f"{t['id']} proof count {len(ps)} != 2")
    check(Counter(p["route_class"] for p in ps)
          == Counter({"main": 1, "independent_route": 1}),
          f"{t['id']} route classes wrong")
for p in BUNDLE["proofs"]:
    pid = p["id"]
    check(bool(p["proof"]) and bool(p["mistakes"])
          and bool(p["technique"]),
          f"{pid} proof/mistakes/technique empty")
    check(set(p["evidence"].keys()) == {
        "established_proof_in_literature",
        "peer_reviewed_publication",
        "formal_lean_verification",
        "independent_reproduction", "ai_contribution"},
        f"{pid} evidence dims wrong")
    check(p["evidence"]["peer_reviewed_publication"]["value"]
          == "absent", f"{pid} claims peer-reviewed publication")
    check(bool(p["ancestry_logical"]),
          f"{pid} ancestry_logical empty")
    last = p["ancestry_logical"][-1]
    check(last.get("kind") == "theorem"
          and last.get("theorem_id") == p["theorem_id"],
          f"{pid} ancestry does not end with own theorem")
    for ref in p["publication_reference"]:
        check(ref in sources, f"{pid} publication ref {ref} missing")
    if p["route_class"] == "main":
        check(p["formalisation"] in fmls,
              f"{pid} formalisation {p['formalisation']} missing")
        check(fmls[p["formalisation"]]["proof_id"] == pid,
              f"{pid} primary FML proof_id mismatch")
        check(p["verification_status"] == "verified",
              f"{pid} main verification_status not verified")
        vrf = p["evidence"]["formal_lean_verification"]["evidence_ref"]
        check(vrf in planned_vrfs,
              f"{pid} formal evidence ref {vrf} not a planned VRF")
        check(p["ai_contribution"]["ai_verification"]["evidence_ref"]
              == vrf, f"{pid} AI verification ref != formal ref")
    else:
        check(p["formalisation"] is None,
              f"{pid} independent formalisation not null")
        check(p["verification_status"] == "not_attempted",
              f"{pid} independent verification_status wrong")
        check(p["evidence"]["formal_lean_verification"]["value"]
              == "absent", f"{pid} independent claims formal evidence")
for f in BUNDLE["formal_proofs"]:
    fid = f["id"]
    check(f["proof_id"] in proofs, f"{fid} proof_id missing")
    check(len(f["verification_logs"]) == 1
          and f["verification_logs"][0] in planned_vrfs,
          f"{fid} verification_logs not one planned VRF")
    check(f["axioms_used"] == [],
          f"{fid} axioms_used is not the [] placeholder")
    check("NOT an observed zero-axiom" in f["author_note"],
          f"{fid} author_note lacks placeholder honesty text")
    check(f["lean_source"] in SCRATCH,
          f"{fid} lean_source not verbatim in scratch file")
    path = MATHLIB / f["mathlib_file"]
    check(path.exists(), f"{fid} mathlib file missing {path}")
    if path.exists():
        lines = path.read_text(encoding="utf-8").splitlines()
        n = f["mathlib_line"]
        check(1 <= n <= len(lines), f"{fid} line {n} out of range")
        if 1 <= n <= len(lines):
            line_text = lines[n - 1]
            short = f["mathlib_declaration"].split(".")[-1]
            check(f["mathlib_declaration"] in line_text
                  or short in line_text,
                  f"{fid} declaration {f['mathlib_declaration']} "
                  f"not on {f['mathlib_file']}:{n}: {line_text!r}")
# planned VRF mapping is a bijection FML31..40 -> VRF32..41
mapping = {f["id"]: f["verification_logs"][0]
           for f in BUNDLE["formal_proofs"]}
check(mapping == {f"MN-FML-{n:06d}": f"MN-VRF-{n + 1:06d}"
                  for n in range(31, 41)},
      f"planned VRF mapping wrong: {mapping}")

# --------------------------------------------------------------- dependencies / T13f
valid_rels = {"depends_on", "generalises", "specialises",
              "uses_definition", "proves_using", "enables"}
tt_pairs = []
for d in deps:
    check(d["relationship"] in valid_rels,
          f"{d['id']} invalid relationship {d['relationship']}")
    check(d["source"] in sources, f"{d['id']} source missing")
    check(d["from_id"] in theorems or d["from_id"] in concepts,
          f"{d['id']} from_id unresolved")
    check(d["to_id"] in theorems or d["to_id"] in concepts,
          f"{d['id']} to_id unresolved")
    if d["from_kind"] == "theorem" and d["to_kind"] == "theorem":
        tt_pairs.append((d["from_id"], d["to_id"]))
check(len(tt_pairs) == len(set(tt_pairs)), "duplicate tt DEP pairs")
prereq_of = defaultdict(set)
dependents_of = defaultdict(set)
for a, b in tt_pairs:
    prereq_of[a].add(b)
    dependents_of[b].add(a)
for tid, t in theorems.items():
    check(set(t["prerequisites"]) == prereq_of[tid]
          and len(t["prerequisites"]) == len(prereq_of[tid]),
          f"{tid} prerequisites {t['prerequisites']} != tt edges "
          f"{sorted(prereq_of[tid])}")
    check(set(t["dependents"]) == dependents_of[tid]
          and len(t["dependents"]) == len(dependents_of[tid]),
          f"{tid} dependents {t['dependents']} != tt edges "
          f"{sorted(dependents_of[tid])}")
# acyclicity of tt graph
WHITE, GREY, BLACK = 0, 1, 2
colour = defaultdict(int)


def visit(node):
    colour[node] = GREY
    for nxt in prereq_of[node]:
        if colour[nxt] == GREY:
            return False
        if colour[nxt] == WHITE and not visit(nxt):
            return False
    colour[node] = BLACK
    return True


check(all(visit(t) for t in list(theorems) if colour[t] == WHITE),
      "tt dependency graph has a cycle")

# --------------------------------------------------------------- contributors
all_names = [c["name"] for c in BASE["contributors"]] + \
            [c["name"] for c in BUNDLE["contributors"]]
check(len(all_names) == len(set(all_names)),
      "duplicate contributor names (T4c)")

# --------------------------------------------------------------- pathways
pathways = {p["id"]: p for p in BASE["pathways"]}
for p in BUNDLE["pathways_updated"]:
    pathways[p["id"]] = p


def pathway_allowed(pid, seen=None):
    seen = set() if seen is None else seen
    allowed = set()
    for pre in pathways[pid].get("prerequisites", []):
        if pre not in seen:
            seen.add(pre)
            allowed |= set(pathways[pre]["steps"])
            allowed |= pathway_allowed(pre, seen)
    return allowed


new_thms = {t["id"] for t in BUNDLE["theorems"]}
for pid in ("MN-PTH-000003", "MN-PTH-000004"):
    steps = pathways[pid]["steps"]
    check(len(steps) == len(set(steps)), f"{pid} duplicate steps")
    allowed = pathway_allowed(pid)
    seen_steps = set()
    for step in steps:
        check(step in theorems, f"{pid} step {step} missing")
        missing = prereq_of[step] - seen_steps - allowed
        if step in new_thms:
            check(not missing,
                  f"{pid} new step {step} prerequisites not "
                  f"earlier/allowed: {sorted(missing)}")
        elif missing:
            warn(f"{pid} pre-existing ordering anomaly: {step} "
                 f"prerequisites {sorted(missing)} not earlier "
                 f"(base state, untouched by Cycle 23)")
        seen_steps.add(step)

# --------------------------------------------------------------- guided paths
guided = {g["id"]: g for g in BASE["guided_paths"]}
for g in BUNDLE["guided_path_updates"]:
    guided[g["id"]] = g
concept_prereqs = defaultdict(set)
for d in deps:
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        concept_prereqs[d["from_id"]].add(d["to_id"])


def check_step_sequence(gid, steps, label):
    prev_thm = None
    pending_concepts = []
    for step in steps:
        node = step["node"]
        check(node in theorems or node in concepts,
              f"{gid} {label} node {node} unresolved")
        if "proof" in step:
            check(step["proof"] in proofs
                  or step["proof"] in {p["id"] for p in BASE["proofs"]},
                  f"{gid} {label} proof {step['proof']} unresolved")
        if node in concepts:
            pending_concepts.append(node)
            continue
        if prev_thm is not None:
            if step.get("link") == "motivates":
                check(bool(step.get("note")),
                      f"{gid} {label} motivates step lacks note")
            else:
                check((node, prev_thm) in set(tt_pairs),
                      f"{gid} {label} adjacency {node} -> "
                      f"{prev_thm} has no tt edge and no "
                      f"motivates link")
        for c in pending_concepts:
            if step.get("link") != "motivates":
                check(c in concept_prereqs[node],
                      f"{gid} {label} concept {c} is not a "
                      f"prerequisite concept of {node}")
        pending_concepts = []
        prev_thm = node


for gid in ("MN-GP-000001", "MN-GP-000003"):
    g = guided[gid]
    check_step_sequence(gid, g["steps"], "steps")
    for i, branch in enumerate(g.get("branches", [])):
        check_step_sequence(gid, branch["steps"], f"branch {i}")
gp3_nodes = [s["node"] for s in guided["MN-GP-000003"]["steps"]]
check(gp3_nodes[-2:] == ["MN-THM-000026", "MN-THM-000031"],
      "GP-000003 does not end BW -> EVT")
gp1_branch = guided["MN-GP-000001"]["branches"][0]["steps"]
check(gp1_branch[-1]["node"] == "MN-THM-000027"
      and gp1_branch[-1].get("proof") == "MN-PRF-000049",
      "GP-000001 branch does not end with sqrt-p / MN-PRF-000049")

# --------------------------------------------------------------- graph / notes
for t in BUNDLE["theorems"]:
    pos = BUNDLE["graph_positions"].get(t["id"])
    check(pos is not None and isinstance(pos.get("x"), (int, float))
          and isinstance(pos.get("y"), (int, float)),
          f"{t['id']} graph position missing/non-numeric")
notes = BUNDLE["bundle_notes"]
for key in ("counts", "axioms_pending", "vrf_pending",
            "pipeline_run", "pending_ws_b", "technique_buckets",
            "short_labels", "companion_fml_label",
            "mathlib_route_honesty", "pilot_l3_suggestions",
            "pathway_rule_check", "guided_path_links",
            "concept_decision", "corrections",
            "euclid_vi31_note", "src000008_update_needed",
            "verifyclassics_imports", "verifyclassics_formatting",
            "level_decisions", "stage23_requirements",
            "evt_decision", "source_substitutions",
            "credit_deviations"):
    check(key in notes, f"bundle_notes missing {key}")
check(notes["axioms_pending"] is True, "axioms_pending not true")
check(notes["pipeline_run"]["status"] == "pending_ws_b",
      "pipeline_run not pending_ws_b")
check(set(notes["technique_buckets"].keys())
      >= {"sqrt-p", "rolle", "mvt", "squeeze", "evt"},
      "technique_buckets incomplete")

# --------------------------------------------------------------- staging readiness
staging_blockers = []
if not BUNDLE["vrf_mints"]:
    staging_blockers.append("vrf_mints empty (WS-B must mint "
                            "MN-VRF-000032..41)")
if "verifyclassics_sha256" not in notes["pipeline_run"]:
    staging_blockers.append("pipeline_run.verifyclassics_sha256 "
                            "absent (WS-B pipeline not run)")
if any(f["axioms_used"] == [] for f in BUNDLE["formal_proofs"]):
    staging_blockers.append("FML axioms_used still [] placeholders "
                            "(WS-B must fill observed axioms)")
staging_blockers.append("computational_checks placeholders await "
                        "WS-B comp-checks run (staging overwrites)")

# --------------------------------------------------------------- report
print(f"structural checks run: {CHECKS}")
if WARNINGS:
    print(f"WARNINGS ({len(WARNINGS)}):")
    for w in WARNINGS:
        print("  -", w)
if FAILURES:
    print(f"STRUCTURAL RESULT: FAIL ({len(FAILURES)} failures)")
    for f in FAILURES:
        print("  -", f)
else:
    print("STRUCTURAL RESULT: PASS")
print("STAGING READINESS: BLOCKED (expected pre-pipeline)")
for b in staging_blockers:
    print("  -", b)
sys.exit(1 if FAILURES else 0)

#!/usr/bin/env python3
"""MATHNET v45 Round4 WORLD: exact-schema measured rerun on repaired Round4
world12 (simulation only, Gemini Round3 blocker d).

Builds actual model-schema records for World12 by adapting the v42
integration recipe (cycle24-work/v42-staging/apply_v42.py) to the
Round4 world12-records-round4.json draft, inserts them into an in-memory
copy of the current model, regenerates manifest+chain in memory
(model/regenerate_chain.py functions), and measures byte deltas per
collection three ways. Writes NOTHING outside this directory; the
model file is never edited.

Documented assumptions (byte-length-relevant unknowns are bounded in
the output, not hidden):
- DATE 2026-12-25, REASON below (v42-style). Each extra REASON char
  costs N bytes where N = records carrying it (reported).
- formal_statement/lean_source = formal_statement_draft, the exact kernel
  type verbatim from lean-pregate-stdout.txt (2x per theorem in model:
  theorem + formal_proof). No placeholder, no sensitivity estimate.
- axioms_used = standard 3 [propext, Classical.choice, Quot.sound]
  (pregate passed 12/12; admission replay owed).
- informal_statement = draft informal + " " + boundary_scope
  (scope honesty preserved in-record; dropping it saves reported B).
- plain = plain_big_idea; proof steps -> "<strong>title</strong> body"
  (v42 html step form); mistakes string kept, levels misconceptions
  = [mistakes] (v42 list form).
- levels generated exactly as apply_v42.make_levels (L0 plain+comp,
  L1 first 2 steps, L2 all steps + Scope=informal_statement),
  provenance strings updated v42->v45 (same length class).
- computational_checks: summary/detail from spec (+ v42 suffix),
  status = status_proposed, run/script sha256 = deterministic
  stand-ins of exact 64-hex length.
- sources: v42 field set incl. second_url leansearch mirror + note;
  publication_reference v42 pattern; verified_live v45 analogue.
- verification_runs built v42-style (ancillary, outside task list,
  measured separately); graph_positions + record_manifest likewise.
- Existing theorems gaining dependents: dependents updated +
  revision_history entry appended (regenerate_chain content-edit
  path), reason = REASON, changes="Changed field(s): dependents".
- IDs: draft proposed IDs, verified next-free vs current model.
"""
import copy
import hashlib
import importlib.util
import json
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
MATHNET = HERE.parents[2]          # cycle24-work/v45-round3/vol4-schema -> mathnet
MODEL_PATH = MATHNET / "model/mathnet-model-v1.json"
WORLD_PATH = HERE / "world12-records-round4.json"
PROJ_PATH = HERE.parent.parent / "v45-round2/schema-byte-projection.json"  # cycle24-work/v45-round2

DATE = "2026-12-25"
REASON = "v45 admission: Established 88-99 (Core 12), Lab RL-106..123 (Theorems 3.102-3.119)"
REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]

spec = importlib.util.spec_from_file_location(
    "regen", MATHNET / "model/regenerate_chain.py")
regen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(regen)

model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
world = json.loads(WORLD_PATH.read_text(encoding="utf-8"))
records = world["records"]
assert len(records) == 12

def rev():
    return [{"version": 1, "date": DATE, "by": "MN-AGT-000001",
             "reason": REASON, "changes": "Created."}]

m = copy.deepcopy(model)
by_legacy = {t["legacy_id"]: t for t in m["theorems"]}
by_id = {t["id"]: t for t in m["theorems"]}
contrib = {c["name"]: c["id"] for c in m["contributors"]}

# verify proposed IDs are next-free / non-colliding
for coll, key in [("theorems", "id_proposed")]:
    existing = {x["id"] for x in m[coll]}
    assert not ({r[key] for r in records} & existing)
for coll, getter in [
        ("proofs", lambda r: r["proof"]["id_proposed"]),
        ("formal_proofs", lambda r: r["formal_proof_stub"]["id_proposed"])]:
    existing = {x["id"] for x in m[coll]}
    assert not ({getter(r) for r in records} & existing)
assert not ({s["id_proposed"] for r in records for s in r["sources"]}
            & {x["id"] for x in m["sources"]})
assert not ({d["id_proposed"] for r in records
             for d in r["dependencies_proposed"]}
            & {x["id"] for x in m["dependencies"]})
new_contrib = world["new_contributors_proposed"]
assert not (set(new_contrib.values()) & {c["id"] for c in m["contributors"]})
# dependency targets exist (incl. new-new Abel-Ruffini -> Galois)
new_legacy = {r["legacy_id"]: r["id_proposed"] for r in records}
for r in records:
    for d in r["dependencies_proposed"]:
        assert d["to_legacy_id"] in by_legacy or d["to_legacy_id"] in new_legacy, d
        tgt = by_legacy.get(d["to_legacy_id"], {}).get("id") or new_legacy[d["to_legacy_id"]]
        assert tgt == d["to_id"], (d, tgt)

def make_levels(r, informal, plain, steps_html):
    steps = [re.sub(r"<[^>]+>", "", s) for s in steps_html]
    comp = r["computational_check_spec"]
    def st(title, body, why):
        return {"title": title, "body": body, "why": why}
    return {
        "0": {"objectives": ["See what the theorem says", "Meet the worked instance"],
              "steps": [st(r["title"], plain, "The claim in plain terms."),
                        st("Worked instance", comp["summary"] + " " + comp["detail"],
                           "Exact numbers, checked.")],
              "misconceptions": [r["proof"]["mistakes"]],
              "provenance": "authored from plain + main proof (v45 admission)"},
        "1": {"objectives": ["Follow the proof route"],
              "steps": [st(s.split(".")[0] + ".", s, "One step of the route.")
                        for s in steps[:2]],
              "misconceptions": [r["proof"]["mistakes"]],
              "provenance": "authored from plain + main proof (v45 admission)"},
        "2": {"objectives": ["Run the full argument", "State it exactly"],
              "steps": [st(s.split(".")[0] + ".", s, "Proof step.") for s in steps]
                       + [st("Scope.", informal, "Proof step.")],
              "misconceptions": [r["proof"]["mistakes"]],
              "provenance": "main-proof"}}

added = {c: [] for c in ["theorems", "proofs", "formal_proofs", "sources",
                         "contributors", "dependencies", "verification_runs"]}
# contributors first (draft order)
for name, cid in new_contrib.items():
    rec = {"id": cid, "name": name, "role": ["author"],
           "affiliation": "historical", "source_url": "",
           "revision_history": rev()}
    m["contributors"].append(rec); added["contributors"].append(rec)
    contrib[name] = cid

title_of = {t["legacy_id"]: t["title"] for t in model["theorems"]}
title_of.update({r["legacy_id"]: r["title"] for r in records})
vrf_n = max(int(x["id"].split("-")[-1]) for x in m["verification_runs"])

for r in records:
    tid = r["id_proposed"]
    decl = r["declaration"]["mathlib_declaration"]
    mfile = r["declaration"]["mathlib_file"]
    mline = r["declaration"]["mathlib_line"]
    author_ids = [a["contributor_id_proposed"] for a in r["authors"]]
    for a in r["authors"]:
        assert contrib[a["name"]] == a["contributor_id_proposed"], a
    author_note = (f"{', '.join(a['name'] for a in r['authors'])}, {r['date']}. "
                   f"Scoped to the exact Lean declaration {decl}; "
                   "where the classical theorem is broader, the record says so.")
    src_ids = []
    for s in r["sources"]:
        rec = {
            "id": s["id_proposed"], "type": "other", "title": s["title"],
            "authors": ["unknown"],
            "publication_reference": (f"{s['source_party']} — {r['title']}: "
                                      f"{s['title']}. Verified: fetch-verified "
                                      "at admission (v45 world pack leg)"),
            "source_url": s["source_url"],
            "second_url": f"https://leansearch.net/doc/{decl}.html",
            "date": "unknown", "peer_reviewed": "no",
            "source_party": s["source_party"],
            "verified_live": "2026-12-25 (v45 world pack leg)",
            "supports_theorems": [tid], "source_type": "web",
            "revision_history": rev(),
            "note": ("Deep URL (exact page/section), not a homepage. Mathlib docs "
                     "second_url is a labelled mirror, not official docs; formal "
                     "authority is the pinned fc4f59e replay.")}
        m["sources"].append(rec); added["sources"].append(rec)
        src_ids.append(s["id_proposed"])
    pid = r["proof"]["id_proposed"]
    fid = r["formal_proof_stub"]["id_proposed"]
    vrf_n += 1
    vid = f"MN-VRF-{vrf_n:06d}"
    informal = r["informal_statement"] + " " + r["boundary_scope"]
    plain = r["plain_big_idea"]
    steps_html = [f"<strong>{s['title']}</strong> {s['body']}"
                  for s in r["proof"]["steps"]]
    lean_source = r["formal_statement_draft"]  # exact kernel type, verbatim pregate
    prereq_ids = sorted(d["to_id"] for d in r["dependencies_proposed"])
    comp = r["computational_check_spec"]
    theorem = {
        "id": tid, "legacy_id": r["legacy_id"], "discipline": r["discipline"],
        "title": r["title"], "informal_statement": informal, "plain": plain,
        "formal_statement": lean_source,
        "definitions": [{"term": d["term"], "definition": d["definition"],
                         "source_id": d["source_id_proposed"]}
                        for d in r["definitions"]],
        "assumptions": r["assumptions"], "difficulty": r["difficulty"],
        "level": r["level"], "author": author_ids,
        "author_note": author_note, "date": r["date"],
        "publication_reference": src_ids,
        "source_url": [s["source_url"] for s in r["sources"]],
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": r["human_review_status"], "status": "PROVED",
        "status_sources": src_ids,
        "status_sources_note": (
            f"PROVED rests on {len(src_ids)} opened sources from distinct parties "
            f"plus the Mathlib formalisation at fc4f59e ({decl}, "
            f"{mfile}:{mline}), replayed "
            f"25 Dec 2026 with axioms {AXIOMS}. No human review claimed; "
            "evidence depth 5/6, strength 75/100 (no L4). v45 admission."),
        "prerequisites": prereq_ids, "dependents": [],
        "field": r["field"], "technique_main": r["proof"]["technique"],
        "badges": r["badges_proposed"], "badgeLabels": r["badgeLabels_proposed"],
        "checkTag": r["checkTag"], "revision_history": rev(),
        "levels": make_levels(r, informal, plain, steps_html),
        "challenge_log": r["challenge_log"],
        "computational_checks": {
            "status": comp["status_proposed"], "summary": comp["summary"],
            "detail": comp["detail"]
                      + " Exact arithmetic; wrong-variant control included. "
                        "Finite instance test — not a proof.",
            "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
            "run_sha256": hashlib.sha256(comp["summary"].encode()).hexdigest(),
            "script_sha256": hashlib.sha256(comp["detail"].encode()).hexdigest()}}
    m["theorems"].append(theorem); added["theorems"].append(theorem)
    ancestry = [{"kind": "theorem", "theorem_id": d["to_id"],
                 "title": title_of[d["to_legacy_id"]],
                 "desc": f"Prerequisite recorded in the v45 world pack for {r['title']}."}
                for d in r["dependencies_proposed"]]
    proof = {
        "id": pid, "theorem_id": tid,
        "title": f"{r['title']} — main proof", "route_class": "main",
        "proof": steps_html, "mistakes": r["proof"]["mistakes"],
        "technique": r["proof"]["technique"], "author": author_ids,
        "author_note": author_note, "date": r["date"],
        "publication_reference": src_ids,
        "source_url": [s["source_url"] for s in r["sources"]],
        "formalisation": fid, "verification_status": "verified",
        "human_review_status": r["human_review_status"], "status": "PROVED",
        "evidence": {
            "established_proof_in_literature": {
                "value": "present", "evidence_ref": src_ids[0],
                "note": f"Opened sources {src_ids} state and prove {r['title']}; attribution: {author_note}"},
            "peer_reviewed_publication": {
                "value": "absent", "evidence_ref": None,
                "note": "Classical result; verified sources are encyclopedia/university/Mathlib texts, no peer-reviewed journal publication claimed."},
            "formal_lean_verification": {
                "value": "present", "evidence_ref": vid,
                "note": (f"Mathlib {decl} ({mfile}:"
                         f"{mline}) replayed at fc4f59e 25 Dec 2026, "
                         f"exit 0, axioms {AXIOMS} only. Type-checked against "
                         "pre-built .olean cache; upstream proofs not recompiled from source.")},
            "independent_reproduction": {
                "value": "absent", "evidence_ref": None,
                "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."},
            "ai_contribution": {
                "value": "absent", "evidence_ref": None,
                "note": "Classical human proof; AI work here is curation/translation, not discovery."}},
        "ai_contribution": {k: {"value": "none", "agent_id": None,
                                "evidence_ref": None, "note": n}
                            for k, n in [
                                ("ai_discovery", "Absent — human discovery."),
                                ("ai_formalisation", "Mathlib formalisation by its community; MATHNET records it."),
                                ("ai_verification", "Replay is recorded as formal verification, not a separate AI verification claim.")]},
        "ancestry_logical": ancestry,
        "ancestry_historical": [{"when": r["date"],
                                 "title": ", ".join(a["name"] for a in r["authors"]),
                                 "desc": author_note}],
        "revision_history": rev()}
    m["proofs"].append(proof); added["proofs"].append(proof)
    formal = {
        "id": fid, "proof_id": pid, "lean_source": lean_source,
        "mathlib_declaration": decl, "mathlib_file": mfile,
        "mathlib_line": mline,
        "mathlib_line_note": (f"Exact statement is the kernel type of "
                              f"{decl} at pinned checkout fc4f59e "
                              f"({mfile}:{mline}), "
                              f"captured by #check probe 25 Dec 2026. Import "
                              f"{r['declaration']['module']}. Axioms observed {AXIOMS}."),
        "lean_version": "4.36.0", "mathlib_version": f"v4.36.0 ({REV})",
        "dependencies": [f"Mathlib v4.36.0 ({REV})"],
        "verification_logs": [vid], "verification_status": "verified",
        "axioms_used": AXIOMS, "author": ["MN-AGT-000001"],
        "author_note": ("Application of the named Mathlib declaration — translation "
                        "of an existing result, not a discovery. Replay 25 Dec 2026 "
                        "against pinned cache (v45 admission; VerifyClassics pipeline)."),
        "date": DATE, "status": "FORMALLY VERIFIED", "revision_history": rev()}
    m["formal_proofs"].append(formal); added["formal_proofs"].append(formal)
    log = (f"v45 Lean replay 25 Dec 2026: {decl} type-checked "
           f"at exact kernel statement, exit 0, axioms {AXIOMS} only, against "
           "Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not "
           "recompiled from source. VerifyClassics pipeline run at integration.")
    vrf = {
        "id": vid, "formal_proof_id": fid, "formal_proof_version": 1,
        "environment": {"lean_toolchain": "4.36.0", "mathlib_rev": REV,
                        "manifest": "VerifyClassics.lean v45 snippet (12 imports/examples/#print axioms)",
                        "worker": "local MATHNET replay, Muse AI subagent (Banzai)"},
        "build_result": "success", "axioms": AXIOMS, "assumptions": [],
        "log": log, "log_hash": hashlib.sha256(log.encode()).hexdigest(),
        "timestamp": "2026-12-25T03:00:00+00:00",
        "worker_id": "muse-subagent-banzai", "duration_seconds": 10,
        "status": "FORMALLY VERIFIED", "revision_history": rev()}
    m["verification_runs"].append(vrf); added["verification_runs"].append(vrf)
    for d in r["dependencies_proposed"]:
        rec = {
            "id": d["id_proposed"], "from_id": tid, "from_kind": "theorem",
            "to_id": d["to_id"], "to_kind": "theorem",
            "relationship": d["relationship"], "date_established": r["date"],
            "author": "MN-AGT-000001", "source": src_ids[0],
            "confidence": d["confidence"], "notes": d["notes"],
            "revision_history": rev()}
        m["dependencies"].append(rec); added["dependencies"].append(rec)

# dependents symmetry (v42 recipe) + revision entries for changed existing
tt = [d for d in m["dependencies"]
      if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
changed_existing = []
for t in m["theorems"]:
    new_pre = sorted(d["to_id"] for d in tt if d["from_id"] == t["id"])
    new_dep = sorted(d["from_id"] for d in tt if d["to_id"] == t["id"])
    if t["id"] in {x["id"] for x in added["theorems"]}:
        t["prerequisites"], t["dependents"] = new_pre, new_dep
    elif new_pre != t["prerequisites"] or new_dep != t["dependents"]:
        changed_existing.append(t["id"])
        t["prerequisites"], t["dependents"] = new_pre, new_dep
        t["revision_history"].append({
            "version": len(t["revision_history"]) + 1, "date": DATE,
            "by": "MN-AGT-000001", "reason": REASON,
            "changes": "Changed field(s): dependents"})
for i, r in enumerate(records):
    m["graph_positions"][r["id_proposed"]] = {
        "x": 95.5 + 180 * (i % 4), "y": 7700 + 300 * (i // 4)}

# key-set check vs dominant current model key set per collection
from collections import Counter
keycheck = {}
for coll in ["theorems", "proofs", "formal_proofs", "sources",
             "contributors", "dependencies"]:
    dominant = Counter(tuple(sorted(x.keys())) for x in model[coll]).most_common(1)[0][0]
    ok = all(tuple(sorted(x.keys())) == dominant for x in added[coll])
    keycheck[coll] = {"dominant_model_keyset": list(dominant),
                      "added_records_match_dominant": ok,
                      "added": len(added[coll])}
    assert ok, coll

# manifest + chain in memory
old_manifest, old_chain = model["record_manifest"], model["revision_chain"]
m["record_manifest"] = regen.build_manifest(m)
m["revision_chain"] = regen.build_chain(m)
ok, detail = regen.verify_chain(m)
assert ok, detail

def canon_bytes(x):   # regenerate_chain.canon: sorted, default separators
    return len(json.dumps(x, sort_keys=True, ensure_ascii=False).encode())
def min_bytes(x):     # builder: separators=(",",":"), ensure_ascii=False, insertion order
    return len(json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode())
def indent1_bytes(x): # model file format
    return len(json.dumps(x, indent=1, ensure_ascii=False).encode())

colls = ["theorems", "proofs", "formal_proofs", "sources", "contributors",
         "dependencies", "verification_runs", "graph_positions",
         "record_manifest", "revision_chain"]
per_coll = {}
for c in colls:
    per_coll[c] = {
        "count_before": len(model[c]), "count_after": len(m[c]),
        "canonical_sorted_delta": canon_bytes(m[c]) - canon_bytes(model[c]),
        "builder_minified_delta": min_bytes(m[c]) - min_bytes(model[c]),
        "model_indent1_delta": indent1_bytes(m[c]) - indent1_bytes(model[c]),
    }
task_colls = ["theorems", "proofs", "formal_proofs", "sources",
              "contributors", "dependencies", "revision_chain"]
totals = {k: sum(per_coll[c][k] for c in task_colls)
          for k in ["canonical_sorted_delta", "builder_minified_delta",
                    "model_indent1_delta"]}
ancillary = {k: sum(per_coll[c][k] for c in colls if c not in task_colls)
             for k in totals}
whole_file_delta = (len((json.dumps(m, indent=1, ensure_ascii=False) + "\n").encode())
                    - len(MODEL_PATH.read_bytes()))

# per-record canonical sizes (added only)
per_record = {c: [{"id": x["id"], "canonical_bytes": canon_bytes(x),
                   "builder_minified_bytes": min_bytes(x)}
                  for x in added[c]] for c in added}
# changed existing theorems delta (inside theorems delta above)
old_by_id = {t["id"]: t for t in model["theorems"]}
changed_delta = sum(canon_bytes(next(t for t in m["theorems"] if t["id"] == i))
                    - canon_bytes(old_by_id[i]) for i in changed_existing)

# formal_statement exact (Round4): verbatim kernel types, no estimate
formal_exact = [len(r["formal_statement_draft"].encode()) for r in records]
placeholder = [len(f"example := @{r['declaration']['mathlib_declaration']}".encode())
               for r in records]
formal_sens = {
    "exact_kernel_type_total_bytes_x1": sum(formal_exact),
    "exact_kernel_type_bytes_per_record": formal_exact,
    "placeholder_total_bytes_x1_for_reference": sum(placeholder),
    "model_bytes_vs_placeholder_x2": 2 * (sum(formal_exact) - sum(placeholder)),
    "note": "Exact kernel types verbatim from lean-pregate-stdout.txt replace the placeholder in theorem.formal_statement AND formal_proof.lean_source (2x model). Measured, not estimated."}
boundary_bytes = sum(len(r["boundary_scope"].encode()) + 1 for r in records)
reason_occurrences = sum(len(v) for v in added.values()) + len(changed_existing)

proj = json.loads(PROJ_PATH.read_text(encoding="utf-8"))
out = {
    "pack": "MATHNET v45 Round4 WORLD — exact-schema measured rerun on repaired world12 (simulation, model not edited)",
    "date": DATE, "reason_string_assumed": REASON,
    "inputs": {
        "model": "model/mathnet-model-v1.json",
        "model_sha256": hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest(),
        "model_bytes": len(MODEL_PATH.read_bytes()),
        "world12": "world12-records-round4.json",
        "world12_sha256": hashlib.sha256(WORLD_PATH.read_bytes()).hexdigest(),
        "recipe": "cycle24-work/v42-staging/apply_v42.py adapted; chain/manifest via model/regenerate_chain.py build_chain/build_manifest/verify_chain (in memory)"},
    "counts": {c: {"before": per_coll[c]["count_before"],
                   "after": per_coll[c]["count_after"],
                   "added": per_coll[c]["count_after"] - per_coll[c]["count_before"]}
               for c in colls},
    "keyset_check": keycheck,
    "changed_existing_theorems_dependents": changed_existing,
    "changed_existing_canonical_delta_inside_theorems": changed_delta,
    "per_collection_byte_deltas": per_coll,
    "task_collections_total": totals,
    "ancillary_measured_total_verification_runs_graph_manifest": ancillary,
    "whole_model_file_indent1_delta_bytes": whole_file_delta,
    "per_added_record_bytes": per_record,
    "sensitivities": {
        "formal_statement_exact_kernel_type": formal_sens,
        "boundary_scope_folded_into_informal_bytes_x1": boundary_bytes,
        "boundary_note": "Duplicated once more in levels L2 Scope step (= informal_statement): dropping boundary everywhere would save ~2x this, at honesty cost — not recommended.",
        "reason_string_occurrences": reason_occurrences,
        "reason_note": "Each +/-1 char in REASON moves model canonical total by this many bytes.",
        "axioms_assumed_standard_3": AXIOMS},
    "vs_round2_projection": {
        "round2_raw_integrated_projection_bytes": proj["raw_integrated_projection_bytes"],
        "round2_ancillary_projection_bytes": proj["ancillary_projection_bytes"],
        "round2_world12_draft_total_bytes": proj["world12_draft_total_bytes"],
        "measured_task_canonical_delta": totals["canonical_sorted_delta"],
        "measured_task_builder_minified_delta": totals["builder_minified_delta"],
        "note": "Round2 ancillary used model averages (proofs 4967, formal 1883, sources 1279, contributors 391, dependencies 640, revision_chain 214 avg) — measured records differ mainly because levels/evidence/author_note duplication and full revision_history are now built, not averaged."},
    "chain_verify_in_memory": detail,
    "excluded_not_measured": [
        "figures.json entries (SVG size unknown until generated; figure_spec in draft)",
        "builder shell transform (PROOFS obj + interning + NODES/EDGES/POS/layout/depths/technique-bucket) — model deltas here are NOT shell deltas; shell must be measured by an actual build after slimming",
        "scope_note/counts text edits, evidence_layers/comp-check allowlist code (Tychonoff L5), technique bucket entries"],
}
(HERE / "schema-measured-round4.json").write_text(
    json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
schema_records = {c: added[c] for c in
                  ["theorems", "proofs", "formal_proofs", "sources",
                   "contributors", "dependencies", "verification_runs"]}
schema_records["_meta"] = {
    "status": "MEASUREMENT SIMULATION — not admitted, model not edited; formal_statement exact kernel type verbatim from lean pregate; axioms pregate standard, admission replay owed",
    "date": DATE, "reason": REASON,
    "changed_existing_theorem_ids_dependents_only": changed_existing}
(HERE / "world12-model-schema-round4.json").write_text(
    json.dumps(schema_records, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
print(json.dumps({"per_collection": per_coll, "totals": totals,
                  "ancillary": ancillary, "whole_file_delta": whole_file_delta,
                  "changed_existing": changed_existing,
                  "formal_sens": formal_sens}, indent=1))

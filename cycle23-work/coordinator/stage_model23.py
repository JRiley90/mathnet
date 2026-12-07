#!/usr/bin/env python3
"""Cycle 23 model staging (WS-A bundle + WS-B Lean/comp -> coordinator).

Applies cycle23-work/ws-a/admissions-bundle.json to a copy of the
Cycle 22 base model:
  - merges new theorems/proofs/formal proofs/sources/
    contributors/dependencies (and a new concept if the bundle
    carries one)
  - mints one MN-VRF per new formal proof from the pipeline run
    record in lean-test/runs/latest.json (WS-B's Cycle 23 run;
    the run file must be PASS and pin the CURRENT
    VerifyClassics.lean SHA — mint fields copied from the
    MN-VRF-000031 template shape)
  - replaces pathways from bundle pathways_updates and
    MN-GP-000003 from bundle guided_path_c_update (when present)
  - applies bundle existing_updates (prerequisites/dependents
    symmetry for T13f: sqrt2/fta gain sqrt-p as dependent,
    bolzano-weierstrass/completeness gain evt, rolle gains mvt)
  - MN-SRC-000008 (Mathlib) supports_theorems gains new theorems
  - refreshes EVERY theorem's computational_checks from
    model/comp-checks-run.json (WS-B) and sets day-1
    challenge_log
  - graph_positions for new theorems from
    graph_layout.compute_layout on the staged model
  - scope_note count Twenty-six -> Thirty-one (or Thirty if
    EVT deferred; NQE exclusion sentence kept verbatim)
  - environment VerifyClassics SHA pin from the run record

Writes WITHOUT hand-bumping revision_history
(regenerate_chain.py is the only writer). New records carry
revision_history v1 from the bundle. Coordinator then runs ONE
regeneration from the Cycle 22 base.

Refuses: duplicate IDs, missing inputs, non-PASS or
SHA-mismatched pipeline run, comp-run SHA mismatch, comp run
missing any staged theorem, bundle theorem count outside
{4, 5} new theorems.

Usage:
  python3 cycle23-work/coordinator/stage_model23.py [--out PATH]
Default --out is model/mathnet-model-v1.json.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = ROOT / "cycle23-work/base-model-cycle22.json"
BUNDLE = ROOT / "cycle23-work/ws-a/admissions-bundle.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"
LATEST = ROOT / "lean-test/runs/latest.json"
VERIFY = ROOT / "lean-test/leantest/Leantest/VerifyClassics.lean"

REASON = ("Cycle 23: square root of prime irrationality and "
          "Wave 4 analysis admissions (Rolle's Theorem, Mean "
          "Value Theorem, Squeeze Theorem, Extreme Value "
          "Theorem) with Lean verification; theorem-to-"
          "theorem edges from the square root of prime "
          "theorem to the Fundamental Theorem of Arithmetic "
          "and to the square root of two theorem, from the "
          "Mean Value Theorem to Rolle's Theorem, from "
          "Rolle's Theorem to the Extreme Value Theorem, "
          "and from the Extreme Value Theorem to "
          "Bolzano-Weierstrass and Completeness; Guided "
          "Path C extended with the Extreme Value Theorem; "
          "Level 3 and Level 4 pathway steps.")

BOUNDARY = ("Type-checked locally against Mathlib v4.36.0 "
            "pre-built .olean cache, upstream proofs not "
            "recompiled from source.")


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(
        ROOT / "model/mathnet-model-v1.json"))
    ap.add_argument("--bundle", default=str(BUNDLE))
    ap.add_argument("--rh", default=str(
        ROOT / "cycle23-work/ws-i/proposed-records.json"),
        help="RH admission records (merged when the file "
             "exists and --no-rh is not given)")
    ap.add_argument("--no-rh", action="store_true")
    ap.add_argument("--landmarks", nargs="*", default=[
        str(ROOT / "cycle23-work/ws-j/proposed-records-flt.json"),
        str(ROOT / "cycle23-work/ws-j/proposed-records-poincare.json")],
        help="landmark admission records (WS-J dossiers; "
             "merged when files exist)")
    args = ap.parse_args()
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path
    bundle_path = Path(args.bundle)
    if not bundle_path.is_absolute():
        bundle_path = ROOT / bundle_path

    for p in (BASE, bundle_path, COMP_RUN, COMP_SCRIPT,
              LATEST, VERIFY):
        if not p.is_file():
            fail(f"missing input {p}")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    comp = json.loads(COMP_RUN.read_text(encoding="utf-8"))
    latest = json.loads(LATEST.read_text(encoding="utf-8"))

    new_thms = bundle.get("theorems", [])
    if len(new_thms) not in (4, 5):
        fail(f"bundle theorems {len(new_thms)} not in "
             "{4, 5} (EVT admitted or deferred)")
    NEW_THMS = [t["id"] for t in new_thms]
    evt_admitted = len(new_thms) == 5

    # --- pipeline run integrity + VRF mint source ---
    vc_sha = hashlib.sha256(VERIFY.read_bytes()).hexdigest()
    if latest.get("result") != "PASS":
        fail(f"latest pipeline run result "
             f"{latest.get('result')!r} != PASS — WS-B "
             "Cycle 23 pipeline run not integrated")
    _env_sha = (latest.get("environment") or {}).get(
        "verify_file_sha256")
    if _env_sha != vc_sha:
        fail("latest.json environment.verify_file_sha256 "
             "!= current VerifyClassics.lean SHA — stale "
             "run")
    run_file = latest.get("run_file") or latest.get("file")
    run_name = Path(run_file).name if run_file else "latest.json"
    run_sha = hashlib.sha256(
        (ROOT / "lean-test/runs" / run_name).read_bytes()
    ).hexdigest() if run_file else ""
    checks_passed = sum(1 for c in latest.get("checks", [])
                        if c.get("ok"))
    _vc = latest.get("verifyclassics") or {}
    duration = _vc.get("duration_seconds")
    finished = latest.get("run_finished_utc") or ""
    decls = _vc.get("axioms") or {}
    n_decls = len(decls) if isinstance(decls, dict) else 0

    # --- comp run integrity ---
    script_sha = hashlib.sha256(
        COMP_SCRIPT.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does not "
             "match model/run_comp_checks.py")
    comp_run_sha = hashlib.sha256(
        COMP_RUN.read_bytes()).hexdigest()
    missing_comp = [t for t in NEW_THMS
                    if t not in comp.get("results", {})]
    if missing_comp:
        fail(f"comp-checks-run.json has no result for "
             f"{missing_comp}")

    # --- merge bundle records (refuse duplicates) ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll}")
            m[coll].append(r)
            ids.add(r["id"])

    merge("theorems", bundle["theorems"])
    merge("proofs", bundle["proofs"])
    merge("formal_proofs", bundle["formal_proofs"])
    merge("sources", bundle["sources"])
    merge("contributors", bundle["contributors"])
    merge("dependencies", bundle["dependencies"])
    if bundle.get("concepts"):
        merge("concepts", bundle["concepts"])
    if bundle.get("guided_paths"):
        merge("guided_paths", bundle["guided_paths"])

    # --- RH admission records (WS-I dossier; coordinator
    # merges only when the dossier checklist passed) ---
    rh = None
    rh_path = Path(args.rh)
    if not rh_path.is_absolute():
        rh_path = ROOT / rh_path
    if not args.no_rh and rh_path.is_file():
        rh = json.loads(rh_path.read_text(encoding="utf-8"))
        # WS-I proposed the RH VRF as MN-VRF-000032, which
        # collides with the bundle mint sequence (FML-000031
        # plans MN-VRF-000032 .. FML-000040 plans 000041).
        # Renumber the RH VRF after the bundle mints and
        # rewrite the FML verification_logs reference.
        _bundle_mints = len(bundle["formal_proofs"])
        _next_free = (max(int(v["id"].split("-")[-1])
                          for v in m["verification_runs"])
                      + 1 + _bundle_mints)
        for v in rh.get("verification_runs", []):
            old_id = v["id"]
            new_id = f"MN-VRF-{_next_free:06d}"
            _next_free += 1
            if old_id != new_id:
                v["id"] = new_id
                for f in rh.get("formal_proofs", []):
                    f["verification_logs"] = [
                        new_id if x == old_id else x
                        for x in f.get("verification_logs", [])]
                # Fix C1 (Gemini Cycle 23 verdict): proof dim3
                # evidence_ref and ai_verification evidence_ref
                # must follow the renumbering too, or the proof
                # points at another proof's run.
                for p in rh.get("proofs", []):
                    ev3 = (p.get("evidence") or {}).get(
                        "formal_lean_verification")
                    if ev3 and ev3.get("evidence_ref") == old_id:
                        ev3["evidence_ref"] = new_id
                    aiv = (p.get("ai_contribution") or {}).get(
                        "ai_verification")
                    if aiv and aiv.get("evidence_ref") == old_id:
                        aiv["evidence_ref"] = new_id
                print(f"RH VRF renumbered {old_id} -> {new_id} "
                      "(FML + proof evidence_ref updated)")
        for coll in ("theorems", "proofs", "formal_proofs",
                     "sources", "contributors",
                     "dependencies", "verification_runs"):
            if rh.get(coll):
                merge(coll, rh[coll])
        if rh.get("ai_agents"):
            merge("ai_agents", rh["ai_agents"])
        NEW_THMS = NEW_THMS + [t["id"]
                               for t in rh["theorems"]]
        print(f"RH records merged: "
              f"{[t['id'] for t in rh['theorems']]}")
        # Pathway membership (R8 visit arrays derive from
        # pathways): RH joins the number-theory pathway
        # MN-PTH-000003 as its final step.
        for _pw in m["pathways"]:
            if _pw["id"] == "MN-PTH-000003":
                for _rt in rh["theorems"]:
                    if _rt["id"] not in _pw["steps"]:
                        _pw["steps"].append(_rt["id"])
        # T13f symmetry: RH lists MN-THM-000001 as a
        # prerequisite; primes' dependents must gain RH.
        for _rt in rh["theorems"]:
            for _pre in _rt.get("prerequisites", []):
                _tgt = next((t for t in m["theorems"]
                             if t["id"] == _pre), None)
                if _tgt is not None and _rt["id"] not in \
                        _tgt.get("dependents", []):
                    _tgt.setdefault("dependents",
                                    []).append(_rt["id"])

    # --- landmark admissions (WS-J dossiers: FLT,
    # Poincaré — merged only when dossiers passed) ---
    landmarks = []
    for _lm_path in args.landmarks:
        _p = Path(_lm_path)
        if not _p.is_absolute():
            _p = ROOT / _p
        if not _p.is_file():
            continue
        _lm = json.loads(_p.read_text(encoding="utf-8"))
        landmarks.append(_lm)
        # Renumber VRFs sequentially after existing runs
        # (bundle mints 32..41, RH 42, FLT 43, Poincaré 44
        # — WS-J proposed those ids; renumber only on
        # collision, rewriting FML references).
        _used_vrf = {v["id"] for v in m["verification_runs"]}
        _next_free = (max(int(v["id"].split("-")[-1])
                          for v in m["verification_runs"]) + 1)
        for v in _lm.get("verification_runs", []):
            old_id = v["id"]
            if old_id in _used_vrf:
                new_id = f"MN-VRF-{_next_free:06d}"
                _next_free += 1
                v["id"] = new_id
                for f in _lm.get("formal_proofs", []):
                    f["verification_logs"] = [
                        new_id if x == old_id else x
                        for x in f.get("verification_logs", [])]
                # Fix C1 (Gemini Cycle 23 verdict): identical
                # proof evidence_ref rewrite as the RH loop.
                for p in _lm.get("proofs", []):
                    ev3 = (p.get("evidence") or {}).get(
                        "formal_lean_verification")
                    if ev3 and ev3.get("evidence_ref") == old_id:
                        ev3["evidence_ref"] = new_id
                    aiv = (p.get("ai_contribution") or {}).get(
                        "ai_verification")
                    if aiv and aiv.get("evidence_ref") == old_id:
                        aiv["evidence_ref"] = new_id
                print(f"landmark VRF renumbered "
                      f"{old_id} -> {new_id} "
                      "(FML + proof evidence_ref updated)")
            _used_vrf.add(v["id"])
        # Fix C2 (Gemini Cycle 23 verdict): normalise
        # duplicate T3 party labels so the two-source rule
        # counts distinct parties, not label variants.
        _PARTY_NORM = {
            "FrenzyMath (Peking University/BICMR and others)":
                "FrenzyMath",
            "Wikipedia community (literature record)":
                "Wikipedia community",
            "Wikipedia community (Clay record)":
                "Wikipedia community",
        }
        for _s in _lm.get("sources", []):
            _p0 = _s.get("source_party", "")
            if _p0 in _PARTY_NORM:
                _s["source_party"] = _PARTY_NORM[_p0]
                print(f"C2 party normalised {_s['id']}: "
                      f"{_p0!r} -> {_PARTY_NORM[_p0]!r}")
        for coll in ("theorems", "proofs", "formal_proofs",
                     "sources", "contributors",
                     "dependencies", "verification_runs"):
            if _lm.get(coll):
                merge(coll, _lm[coll])
        if _lm.get("ai_agents"):
            merge("ai_agents", _lm["ai_agents"])
        NEW_THMS = NEW_THMS + [t["id"]
                               for t in _lm["theorems"]]
        # Pathway membership (R8) + T13f symmetry.
        for _pw in m["pathways"]:
            if _pw["id"] == "MN-PTH-000003":
                for _rt in _lm["theorems"]:
                    if _rt["id"] not in _pw["steps"]:
                        _pw["steps"].append(_rt["id"])
        for _rt in _lm["theorems"]:
            for _pre in _rt.get("prerequisites", []):
                _tgt = next((t for t in m["theorems"]
                             if t["id"] == _pre), None)
                if _tgt is not None and _rt["id"] not in \
                        _tgt.get("dependents", []):
                    _tgt.setdefault("dependents",
                                    []).append(_rt["id"])
        print(f"landmark records merged: "
              f"{[t['id'] for t in _lm['theorems']]}")

    # --- VRF mints from the run record ---
    # Template/worker from the Cycle 22 base's last VRF
    # (MN-VRF-000031), captured before any RH merge could
    # make the RH community-certification record the tail.
    template = json.loads(BASE.read_text(
        encoding="utf-8"))["verification_runs"][-1]
    next_vrf = max(int(v["id"].split("-")[-1])
                   for v in json.loads(BASE.read_text(
                       encoding="utf-8"))["verification_runs"]) + 1
    fml_by_id = {f["id"]: f for f in m["formal_proofs"]}
    thm_by_id = {t["id"]: t for t in m["theorems"]}
    mints = []
    for f in bundle["formal_proofs"]:
        decl = f["mathlib_declaration"]
        if decl not in decls:
            fail(f"pipeline run axioms map has no entry "
                 f"for {decl} ({f['id']}) — the run did "
                 "not verify this declaration")
        axioms = decls[decl]
        _bundle_ax = f.get("axioms_used") or []
        if _bundle_ax and sorted(_bundle_ax) != sorted(axioms):
            fail(f"{f['id']}: bundle axioms_used "
                 f"{_bundle_ax} != run axioms "
                 f"{axioms} for {decl}")
        # Bundle [] is a pre-pipeline placeholder (WS-A);
        # the staged record carries the observed axioms.
        f["axioms_used"] = axioms
        title = thm_by_id[f["theorem_id"]]["title"] \
            .split(" — ")[0] if f.get("theorem_id") in \
            thm_by_id else decl
        # formal proofs link via proof_id -> theorem
        if f.get("proof_id"):
            pr = next((p for p in m["proofs"]
                       if p["id"] == f["proof_id"]), None)
            if pr:
                title = thm_by_id[pr["theorem_id"]]["title"] \
                    .split(" — ")[0]
        _planned = (f.get("verification_logs") or [None])[0]
        if _planned != f"MN-VRF-{next_vrf:06d}":
            fail(f"{f['id']}: planned VRF {_planned} != "
                 f"mint MN-VRF-{next_vrf:06d}")
        mints.append({
            "id": f"MN-VRF-{next_vrf:06d}",
            "formal_proof_id": f["id"],
            "formal_proof_version": 1,
            "environment": {
                "lean_toolchain": "4.36.0",
                "mathlib_rev":
                    "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
                "manifest":
                    f"VerifyClassics.lean, SHA-256 {vc_sha}",
                "worker": "local MATHNET replay, Muse AI "
                          "subagent (Banzai)",
            },
            "build_result": "success",
            "axioms": axioms,
            "assumptions": [],
            "log": (
                f"Cycle 23 pipeline run {run_name} "
                f"(SHA-256 {run_sha[:16]}…): PASS, "
                f"{checks_passed} checks, 0 failures. "
                f"VerifyClassics.lean exit 0 in "
                f"{duration}s; all {n_decls} declarations "
                f"type-checked against the Mathlib v4.36.0 "
                f"pre-built cache, including the new "
                f"{decl} ({title}) with axioms "
                f"[{', '.join(axioms) if axioms else 'none'}] "
                f"only. {BOUNDARY} Run record in "
                f"lean-test/runs/{run_name} (+ latest.json, "
                f"byte-identical). The run was executed by "
                f"the coordinator against the canonical "
                f"VerifyClassics.lean (WS-B's execution phase "
                f"was completed by the coordinator under "
                f"Jake's blanket Lean approval after WS-B "
                f"paused at an execution-risk gate); the run "
                f"file itself pins the VerifyClassics SHA "
                f"and the {n_decls} declarations it "
                f"verified."),
            "log_hash": f"not recorded as a separate hash "
                        f"— see lean-test/runs/{run_name}",
            "timestamp": finished,
            "worker_id": template.get(
                "worker_id", "muse-subagent-banzai"),
            "duration_seconds": duration,
            "status": "FORMALLY VERIFIED",
            "revision_history": [{
                "version": 1,
                "date": "2026-12-06",
                "by": "MN-AGT-000001",
                "reason": "Cycle 23 admission: minted from "
                          "the WS-B pipeline run record.",
                "changes": "Initial entry.",
            }],
        })
        next_vrf += 1
    merge("verification_runs", mints)

    # --- pathways + guided path replacements ---
    for pw in (bundle.get("pathways_updated")
               or bundle.get("pathways_updates", [])):
        for i, old in enumerate(m["pathways"]):
            if old["id"] == pw["id"]:
                m["pathways"][i] = pw
                break
        else:
            m["pathways"].append(pw)
    # Landmark pathway membership must survive the bundle
    # pathway replacement above (R8 visit arrays derive
    # from pathways): RH/FLT/Poincaré close the
    # number-theory pathway MN-PTH-000003.
    for _pw in m["pathways"]:
        if _pw["id"] == "MN-PTH-000003":
            for _lid in ("MN-THM-000032", "MN-THM-000033",
                         "MN-THM-000034"):
                if any(t["id"] == _lid
                       for t in m["theorems"]) and \
                        _lid not in _pw["steps"]:
                    _pw["steps"].append(_lid)
    # Poincaré statement home: Mathlib Wanted/ (no docs
    # page) — R22 wanted-home branch.
    for _f in m["formal_proofs"]:
        if _f["id"] == "MN-FML-000043":
            _f["declaration_home"] = "mathlib_wanted"
    _gp_updates = list(bundle.get("guided_path_updates", []))
    if bundle.get("guided_path_c_update"):
        _gp_updates.append(bundle["guided_path_c_update"])
    for gpc in _gp_updates:
        for i, old in enumerate(m["guided_paths"]):
            if old["id"] == gpc["id"]:
                m["guided_paths"][i] = gpc
                break
        else:
            fail(f"guided path update target "
                 f"{gpc['id']} not found")

    # --- existing-record updates ---
    _all_updates = list(
        bundle.get("existing_theorem_updates")
        or bundle.get("existing_updates", []))
    if rh:
        _all_updates += (rh.get("existing_theorem_updates")
                         or rh.get("existing_updates", []))
    for upd in _all_updates:
        coll = upd.get("collection", "theorems")
        rec = next((r for r in m[coll]
                    if r["id"] == upd["record_id"]), None)
        if rec is None:
            fail(f"existing update target "
                 f"{upd['record_id']} not found in {coll}")
        for k, v in upd["fields_to_replace"].items():
            if k == "dependents":
                # Union, never replace: landmark merges may
                # already have appended dependents (FLT ->
                # FTA) that the bundle update predates.
                merged = list(rec.get(k, []))
                for x in v:
                    if x not in merged:
                        merged.append(x)
                rec[k] = merged
            else:
                rec[k] = v
        print(f"{upd['record_id']} update: "
              f"{upd.get('note', '')}")

    # --- Mathlib source reverse binding ---
    src8 = next(s for s in m["sources"]
                if s["id"] == "MN-SRC-000008")
    for tid in NEW_THMS:
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # --- per-theorem: challenge log + comp checks ---
    for t in m["theorems"]:
        tid = t["id"]
        if set(t.get("levels", {})) != {"0", "1", "2"}:
            fail(f"{tid} levels not exactly 0-2")
        t["challenge_log"] = {
            "log_status": "open",
            "independent_human_reviews": 0,
            "open_critical_challenges": 0,
            "entries": [],
        }
        res = comp["results"].get(tid)
        if res is None:
            fail(f"comp-check result missing for {tid}")
        t["computational_checks"] = {
            "status": res["status"],
            "summary": res.get("summary", ""),
            "detail": res.get("detail", ""),
            "note": res.get("note", ""),
            "run_sha256": comp_run_sha,
            "script_sha256": script_sha,
        }

    # --- graph positions from computed layout ---
    sys.path.insert(0, str(ROOT / "model"))
    import graph_layout as _gl
    layout = _gl.compute_layout_cached(m)
    pos = layout["desktop"]["nodes"]
    for tid in NEW_THMS:
        legacy = thm_by_id[tid]["legacy_id"]
        p = pos.get(legacy) or pos.get(tid)
        if p is None:
            fail(f"compute_layout has no position for {tid}")
        m["graph_positions"][tid] = {"x": p["x"], "y": p["y"]}
    missing = [t["id"] for t in m["theorems"]
               if t["id"] not in m["graph_positions"]]
    if missing:
        fail(f"graph_positions missing for {missing}")

    # --- scope note ---
    sn = m["scope_note"]
    nqe_sentence = ("NQE Theorem 8.7 is NOT in this "
                    "model (pulled out by Jake, 5 Dec "
                    "2026, awaiting human review).")
    if nqe_sentence not in sn:
        fail("scope_note NQE sentence lost or altered")
    old_count = ("Twenty-six classical theorems "
                 "(Cycle 22: Path B & Path C admissions — "
                 "Well-Ordering, Division Algorithm, "
                 "Completeness, Archimedean Property, "
                 "Bolzano–Weierstrass; six-layer evidence "
                 "model, Proof Journey Levels 0-4, guided "
                 "paths).")
    if old_count not in sn:
        fail("scope_note Cycle 22 count phrase not found")
    if rh and landmarks:
        new_count = ("Thirty-four classical theorems "
                     "(Cycle 23: square root of prime "
                     "irrationality, Wave 4 analysis "
                     "admissions — Rolle's Theorem, Mean "
                     "Value Theorem, Squeeze Theorem, "
                     "Extreme Value Theorem — and three "
                     "landmarks on community-certified "
                     "formal proofs: the Riemann Hypothesis "
                     "(Alpöge, Nov 2026), Fermat's Last "
                     "Theorem (Wiles; Anthropic "
                     "formalisation, Sept 2026), and the "
                     "Poincaré Conjecture in dimension 3 "
                     "(Perelman; two independent "
                     "formalisations, autumn 2026); "
                     "six-layer evidence model, Proof "
                     "Journey Levels 0-4, guided paths).")
    elif rh:
        new_count = ("Thirty-two classical theorems "
                     "(Cycle 23: square root of prime "
                     "irrationality, Wave 4 analysis "
                     "admissions — Rolle's Theorem, Mean "
                     "Value Theorem, Squeeze Theorem, "
                     "Extreme Value Theorem — and the "
                     "Riemann Hypothesis (Alpöge's "
                     "community-certified formal proof, "
                     "Nov 2026); six-layer evidence model, "
                     "Proof Journey Levels 0-4, guided "
                     "paths).")
    elif evt_admitted:
        new_count = ("Thirty-one classical theorems "
                     "(Cycle 23: square root of prime "
                     "irrationality and Wave 4 analysis "
                     "admissions — Rolle's Theorem, Mean "
                     "Value Theorem, Squeeze Theorem, "
                     "Extreme Value Theorem; six-layer "
                     "evidence model, Proof Journey Levels "
                     "0-4, guided paths).")
    else:
        new_count = ("Thirty classical theorems "
                     "(Cycle 23: square root of prime "
                     "irrationality and Wave 4 analysis "
                     "admissions — Rolle's Theorem, Mean "
                     "Value Theorem, Squeeze Theorem; "
                     "six-layer evidence model, Proof "
                     "Journey Levels 0-4, guided paths).")
    m["scope_note"] = sn.replace(old_count, new_count)
    if nqe_sentence not in m["scope_note"]:
        fail("scope_note NQE sentence altered by staging")

    # --- environment pin ---
    m["environment"]["verify_file_sha256"] = vc_sha

    # --- final counts ---
    def _extra_n(k):
        n = len(rh.get(k, [])) if rh else 0
        for _lm in landmarks:
            n += len(_lm.get(k, []))
        return n
    expected = {
        "theorems": 26 + len(NEW_THMS),
        "proofs": 48 + len(bundle["proofs"]) + _extra_n("proofs"),
        "formal_proofs": 30 + len(bundle["formal_proofs"])
        + _extra_n("formal_proofs"),
        "verification_runs": 31 + len(mints)
        + _extra_n("verification_runs"),
        "dependencies": 52 + len(bundle["dependencies"])
        + _extra_n("dependencies"),
        "sources": 68 + len(bundle["sources"])
        + _extra_n("sources"),
        "contributors": 26 + len(bundle["contributors"])
        + _extra_n("contributors"),
        "concepts": 7 + len(bundle.get("concepts", [])),
        "pathways": 4,
        "guided_paths": 3,
    }
    for coll, want in expected.items():
        got = len(m[coll])
        if got != want:
            fail(f"count {coll}: staged {got}, "
                 f"expected {want}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(m, indent=1,
                                   ensure_ascii=False)
                        + "\n", encoding="utf-8")
    print(f"STAGED {out_path}: {len(m['theorems'])} "
          f"theorems, {len(m['proofs'])} proofs, "
          f"{len(m['formal_proofs'])} formal, "
          f"{len(m['verification_runs'])} runs, "
          f"{len(m['dependencies'])} deps, "
          f"{len(m['sources'])} sources, "
          f"{len(m['contributors'])} contributors, "
          f"{len(m['concepts'])} concepts")
    print(f"VRF mints: {[x['id'] for x in mints]}")
    print(f"comp run SHA {comp_run_sha[:16]}… script SHA "
          f"{script_sha[:16]}… verify pin {vc_sha[:16]}…")
    _reason = REASON
    if rh:
        _reason = REASON + (
            " Riemann Hypothesis admitted on the "
            "community-certified formal proof by Levent "
            "Alpöge (Nov 2026): L3 via the separate "
            "reproducible process limb (export-format "
            "multi-kernel verification, Lean FRO and "
            "Mathlib Initiative certification, Sutherland "
            "independent check), L4 machine re-verification "
            "present, L5 not applicable (universal "
            "statement).")
    if landmarks:
        _reason += (
            " Fermat's Last Theorem admitted (Wiles "
            "1994-95; Anthropic/Claude formalisation Sept "
            "2026, independently compiled and "
            "comparator-checked by Buzzard; L4 machine "
            "re-verification present). Poincaré Conjecture "
            "in dimension 3 admitted (Perelman 2002-03; "
            "two independent Lean formalisations autumn "
            "2026 with comparator and kernel checks; L4 "
            "machine re-verification present, L5 not "
            "applicable).")
    print("Next (coordinator, ONE regeneration from the "
          "Cycle 22 base):")
    print("  python3 model/regenerate_chain.py "
          "--previous-model "
          "cycle23-work/base-model-cycle22.json "
          "--reason \"" + _reason + "\"")


if __name__ == "__main__":
    main()

# MATHNET Cycle 12 Evidence Pack

Cycle 12 (Muse implementation of Gemini's Cycle 11 verdict + de-hardcoding + CI fix). 5 Dec 2026 ~11:47pm – 6 Dec 2026 ~12:30am GMT.
Repo head at start: `015d6b2`. Live artifact stays v7 — nothing deployed.

Completeness rule (same as Cycle 10): every file CHANGED in Cycle 12 appears below IN FULL — no SHA-only substitutes for changed files. Files UNCHANGED in Cycle 12 are listed with their SHA-256 and the Cycle 10 pack part that holds them in full (they are byte-identical to the Cycle 10 record, verified by SHA below). Suite outputs are verbatim and fresh at pack time. Break scripts are in full.

Tail check: this pack ends with the line `--- END OF PACK ---`. (The Cycle 10 pack had its final closing bracket of PART 18 clipped; this pack's tail was verified complete after assembly.)

## PART 1 — Model (mathnet-model-v1.json) — UNCHANGED in Cycle 12

The model is byte-identical to Cycle 10. It is NOT re-pasted here: the Cycle 10 evidence pack (`cycle-10-evidence-pack.md`, PART 1, lines 12–3615) holds it in full, and the SHA below proves the file on disk is that same file.

- SHA-256: `e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5`
- Theorems: 4 (MN-THM-000001–000004); proofs: 12; dependencies: 8 (1 theorem→theorem); formal proofs: 5; verification runs: 6; sources: 15.
- NQE 8.7: still quarantined — 0 mentions in prototype HTML and theorem/proof records; 1 exclusion notice in `model.scope_note`.


## PART 2 — Chain anchor (chain-anchor.json) — CHANGED: tombstone_hashes added

SHA-256: `60650afc2148ab6e69d648923046010b1368e3fb4797abfd108718c6a2233f19`

```json
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5",
 "chain_tip_record_id": "MN-AGT-000001",
 "chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "chain_cumulative_sha256": "32d8ce8d6c1cb809af91ee7b66d6e4a856f82f29ad03280606ac040808d1967d",
 "chain_length": 63,
 "manifest_counts": {
  "theorems": 4,
  "proofs": 12,
  "formal_proofs": 5,
  "verification_runs": 6,
  "sources": 15,
  "dependencies": 8,
  "contributors": 4,
  "pathways": 3,
  "concepts": 5,
  "ai_agents": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "32d8ce8d6c1cb809af91ee7b66d6e4a856f82f29ad03280606ac040808d1967d",
 "prev_chain_length": 63,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "844977ea1d7acd7ea3e3b8d439aa0994c450ffd05f42d5b6aa2231dff6a005a8",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "844977ea1d7acd7ea3e3b8d439aa0994c450ffd05f42d5b6aa2231dff6a005a8",
 "anchored_utc": "2026-12-05T23:55:32.335800+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 12, Gemini Cycle 11 (b): anchor gains per-tombstone hashes (tombstone_hashes) so a tombstone swap with a kept count is caught by the prefix rule in check_anchor_history.py"
}
```

## PART 3 — Model test suite (test_model.py) — CHANGED, in full

SHA-256: `2caad7b5284e0121ee12c2a0fc2dbba3c2596f7c4420a554e3ac4e75ba71e2f9`

```python
#!/usr/bin/env python3
"""MATHNET model tests — Gemini evidence (2) and (3), plus the Two-Person,
Two-Source Rule. Run: python3 test_model.py [model.json]

Tests (build fails — exit 1 — if any fails):
  T1  Every dependency edge has a source reference that resolves to a source
      record in the model. (Gemini evidence 3: 0 edges without a source.)
  T2  At least one theorem→theorem edge exists. (Gemini evidence 2.)
  T3  Two-Person, Two-Source Rule: every theorem's status label (PROVED) is
      supported by at least two INDEPENDENT sources — two distinct
      source_party values among its status_sources.
  T4  Referential integrity: every MN- ID referenced anywhere in the model
      resolves to a record that exists; no duplicate IDs.
  T5  Every theorem has at least one main proof and at least one proof
      record; every proof belongs to a theorem in the model; every
      alternative proof has its own ancestry and its own evidence dimensions.
  T6  Every proof's dimension 3 = present has a verification run that exists
      and succeeded with no sorryAx; every formal proof's axioms are only
      the standard three (propext, Classical.choice, Quot.sound).
      Cycle 10: a formal proof flipped to "failed" passes T6b exactly
      when the latest run is FAIL and the owning proof's dimension 3
      is "absent" (the §4.5 genuine-FAIL lifecycle — the test now
      encodes the rule instead of deadlocking on it).
  T7  No NQE / Theorem 8.7 content anywhere in the model.
  T8  Every proof's ai_discovery is 'none' unless human_review_status is
      'reviewed' (spec §3.4: AI-discovery claims require human review).
  T9  Source↔theorem binding: a source listed in a theorem's
      status_sources must actually support that theorem
      (source.supports_theorems contains it) AND vice versa (T9a2);
      a "verified" formal proof must have a passing MN-VRF for its
      own formal_proof_id, with the LATEST run in its log successful
      (earlier failures allowed, spec §4.5).
  T10 Append-only revision integrity: record_manifest counts match
      the model for ALL ten record collections; MN- ids are
      contiguous from 1 (concepts carry legacy c-* ids and are
      exempt); every revision_history runs 1..n with no gaps; the
      revision_chain hash chain recomputes, with unique record_ids
      and version == revision_history length; the chain tip, length,
      model SHA and manifest counts are pinned in the external
      chain-anchor file (T10f); the anchor ALSO pins the tombstones
      list and environment block hashes, the tombstone count and the
      per-tombstone hashes (T10g, Cycle 10; per-record hashes
      Cycle 12 — neither section is a chain record, so the chain
      alone cannot catch a tombstone deletion bundled with a
      chained-record edit and a re-anchor; a tombstone SWAP with a
      kept count is now caught by the prefix rule in
      check_anchor_history.py).
  T11 Publication-reference integrity: every publication_reference
      entry is a resolvable MN-SRC key whose source has a canonical
      URL; a "present" peer-reviewed-publication claim must be
      backed by a source whose source_type is peer_reviewed_journal,
      published_monograph or critical_edition (never repo, lecture
      notes, wiki or other).
  T12 Latest-run freshness: lean-test/runs/latest.json exists, parses,
      and its result/SHAs cross-check against the model AND the
      Lean files on disk — a format-only 64-hex dummy SHA in the
      model environment must FAIL; latest.json must be byte-identical
      to the run record file it points at (T12f, hardened Cycle 12 —
      the old field comparison never checked lean_toolchain /
      mathlib_rev) and its OBSERVED toolchain / Mathlib values (not
      only the pinned copies) must match the model (T12g, Cycle 10);
      a missing Lean file fails by name, never crashes the suite.
  T13 Statement/author/date integrity + dependency endpoints: every
      theorem's statement is non-empty and distinct, its author
      resolves to a contributor or 'unknown', its date is present;
      every dependency endpoint resolves to a theorem or concept.
  T14 Model↔Lean declaration binding: the formal_proofs records'
      mathlib_declaration values are exactly the declarations
      VerifyClassics.lean prints axioms for. The Lean file is read
      from the model environment's verify_file (Cycle 10 — never a
      hardcoded path) and its comments are stripped first, so a
      "#print axioms" inside a block comment cannot count.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12, Gemini Cycle 11 + CI observation (5 Dec 2026, runs
# #1–#4 all failed the same way): the default model path used to be
# the bare relative 'mathnet-model-v1.json', so the suite only worked
# when run from model/ — CI runs `python3 model/test_model.py` from
# the repo root and died with FileNotFoundError at this line. The
# default is now resolved from this file's own location, so the suite
# works from ANY working directory.
path = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "mathnet-model-v1.json")
m = json.load(open(path))
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


# --- index ---
def index(key):
    return {r["id"]: r for r in m[key]}

srcs, thms, prfs = index("sources"), index("theorems"), index("proofs")
fmls, vrfs = index("formal_proofs"), index("verification_runs")
cons = {c["id"]: c for c in m["concepts"]}
all_ids = []
for k in ["theorems", "proofs", "formal_proofs", "verification_runs",
          "dependencies", "sources", "contributors", "ai_agents", "pathways"]:
    all_ids += [r["id"] for r in m[k]]
all_ids += list(cons)

# Latest-run result, loaded early: T6b needs it (Cycle 10, Gemini
# Cycle 9 (c) Gap 1 — a formal proof flipped to "failed" is lawful
# only when the latest run is FAIL). Missing/unreadable latest.json
# is None here; T12a still fails it by name later.
_latest_result = None
try:
    _latest_result = json.loads(
        (Path(path).resolve().parent.parent / "lean-test" / "runs"
         / "latest.json").read_text(encoding="utf-8")).get("result")
except (OSError, ValueError):
    _latest_result = None

# T4 referential integrity + duplicates
check("T4a no duplicate IDs", len(all_ids) == len(set(all_ids)),
      f"{len(all_ids)} ids, {len(set(all_ids))} unique")
idset = set(all_ids)
mn_re = re.compile(r"MN-(?:THM|PRF|FML|VRF|DEP|SRC|CON|AGT|PTH)-\d{6}")
missing = set()

def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, str):
        for x in mn_re.findall(o):
            yield x

for x in walk(m):
    if x not in idset:
        missing.add(x)
check("T4b every MN- reference resolves", not missing, f"missing: {sorted(missing)}")

# T1 every edge has a source
no_source = [d["id"] for d in m["dependencies"]
             if not d.get("source") or d["source"] not in srcs]
check("T1 every edge has a resolvable source", not no_source,
      f"{len(m['dependencies'])} edges, 0 without a source" if not no_source else f"bad: {no_source}")

# T2 at least one theorem→theorem edge
tt = [d for d in m["dependencies"] if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
check("T2 at least one theorem→theorem edge", len(tt) >= 1,
      f"{len(tt)} found: {[d['id'] for d in tt]}")

# T3 Two-Person, Two-Source Rule
for t in m["theorems"]:
    parties = {srcs[s]["source_party"] for s in t.get("status_sources", []) if s in srcs}
    check(f"T3 two-source rule {t['id']} ({t['status']})", len(parties) >= 2,
          f"{len(parties)} independent parties: {sorted(parties)}")

# T5 proofs
for t in m["theorems"]:
    ps = [p for p in m["proofs"] if p["theorem_id"] == t["id"]]
    mains = [p for p in ps if p["route_class"] == "main"]
    check(f"T5a {t['id']} has exactly one main proof", len(mains) == 1, f"{len(mains)} main, {len(ps)} total")
    for p in ps:
        ok = bool(p.get("ancestry_logical")) and bool(p.get("evidence")) and len(p["evidence"]) == 5
        check(f"T5b {p['id']} has own ancestry + 5 evidence dims", ok)
orphans = [p["id"] for p in m["proofs"] if p["theorem_id"] not in thms]
check("T5c no orphan proofs", not orphans, f"orphans: {orphans}")

# T6 dimension 3 present => successful run, standard axioms only
STD = {"propext", "Classical.choice", "Quot.sound"}
for p in m["proofs"]:
    d3 = p["evidence"]["formal_lean_verification"]
    if d3["value"] == "present":
        v = vrfs.get(d3["evidence_ref"])
        ok = bool(v) and v["build_result"] == "success" and set(v["axioms"]) <= STD
        check(f"T6a {p['id']} dim3 present has a successful run, standard axioms", ok,
              f"run {d3['evidence_ref']}")

# T6b (Cycle 10, Gemini Cycle 9 (c) Gap 1; rewritten Cycle 12, Gemini
# Cycle 11 (c) Defect 1): a formal proof flipped to "failed" is lawful
# exactly when the latest run is FAIL and the owning proof's dimension
# 3 has been flipped to "absent" with it (spec §4.5 lifecycle) — the
# old unconditional "verified" requirement deadlocked the suite
# against the flip step 12b requires. Any other combination — failed
# with a PASS/ERROR latest run, or failed while dimension 3 still
# reads "present" — fails.
# Cycle 12: the loop iterates over formal_proofs and looks each one
# up via its OWNING proof (prfs.get(f["proof_id"])). The old loop
# iterated over proofs-with-formalisation, and MN-PRF-000010's
# formalisation field points only at MN-FML-000004 — so MN-FML-000005
# (same proof_id, the norm-form Pythagoras declaration) was NEVER
# checked: flipping it to "failed" passed the suite silently. A
# formal proof whose proof_id does not resolve fails by name.
for f in m["formal_proofs"]:
    _owner = prfs.get(f.get("proof_id", ""))
    _od3 = (_owner or {}).get("evidence", {}).get(
        "formal_lean_verification", {}).get("value")
    _failed_ok = (bool(_owner) and f.get("verification_status") == "failed"
                  and _latest_result == "FAIL" and _od3 == "absent")
    _ok = (bool(_owner) and set(f.get("axioms_used", [])) <= STD
           and (f.get("verification_status") == "verified" or _failed_ok))
    check(f"T6b {f['id']} (proof {_owner['id'] if _owner else 'MISSING'}) "
          f"verified, standard axioms"
          + (" (failed on a FAIL latest run, dim3 absent)" if _failed_ok else ""),
          _ok,
          f"status={f.get('verification_status')} "
          f"latest={_latest_result} dim3={_od3}")

# T7 no NQE as content. The model's scope_note names "NQE Theorem 8.7" once,
# explicitly to say it is EXCLUDED — that mention is allowed. What must be
# absent is any NQE/Jensen record, title, proof, or dependency.
content_fields = []
for t in m["theorems"]:
    content_fields += [t["title"], t["informal_statement"]]
for p in m["proofs"]:
    content_fields += [p["title"]] + p["proof"]
for d in m["dependencies"]:
    content_fields.append(d["notes"])
blob_content = " ".join(content_fields)
check("T7 no NQE / Theorem 8.7 as content", "NQE" not in blob_content and "Jensen" not in blob_content,
      "scope_note exclusion mention only" if "NQE" not in blob_content else "NQE found in content")
check("T7b no theorem/proof record for NQE",
      not any("nqe" in t["id"].lower() or "nqe" in t.get("legacy_id", "") for t in m["theorems"])
      and not any("nqe" in p["id"].lower() for p in m["proofs"]))

# T8 AI discovery requires human review
bad_ai = [p["id"] for p in m["proofs"]
          if p["ai_contribution"]["ai_discovery"]["value"] == "evidenced"
          and p["human_review_status"] != "reviewed"]
check("T8 AI-discovery claims require human review", not bad_ai, f"bad: {bad_ai}")

# T9 source<->theorem binding
for t in m["theorems"]:
    bad_bind = [s for s in t.get("status_sources", [])
                if s not in srcs
                or t["id"] not in srcs[s].get("supports_theorems", [])]
    check(f"T9a every status_source of {t['id']} actually supports it",
          not bad_bind, f"bad bindings: {bad_bind}" if bad_bind else
          f"{len(t.get('status_sources', []))} sources all support {t['id']}")
# Reverse direction (Cycle 8, Gemini Cycle 7 (a)): a source's
# supports_theorems must be reciprocated — every theorem it claims
# to support must list it in status_sources. Checking only one
# direction lets a self-consistent swap pass unnoticed.
for s_id, s in srcs.items():
    bad_rev = [t for t in s.get("supports_theorems", [])
               if t not in thms
               or s_id not in thms[t].get("status_sources", [])]
    check(f"T9a2 source {s_id} supports_theorems reciprocated by each "
          f"theorem's status_sources",
          not bad_rev, f"unreciprocated: {bad_rev}" if bad_rev else
          f"{len(s.get('supports_theorems', []))} theorem(s) reciprocate")
for f in m["formal_proofs"]:
    if f["verification_status"] == "verified":
        logs = f.get("verification_logs", [])
        runs = [vrfs.get(v) for v in logs]
        # Cycle 8, Gemini Cycle 7 (a): every attached run must belong
        # to THIS formal proof (formal_proof_id match — a passing
        # MN-VRF from another theorem must never satisfy this one),
        # and the LATEST run in the log must have succeeded. Earlier
        # failures are allowed: spec §4.5 history shows failures
        # then success ("Later successful run does not erase failed
        # runs"). The old all(... == "success") rule contradicted
        # that history rule.
        ok = (bool(logs) and all(runs)
              and all(v.get("formal_proof_id") == f["id"] for v in runs)
              and runs[-1]["build_result"] == "success")
        check(f"T9b verified formal proof {f['id']} has a passing MN-VRF",
              ok, f"logs={logs} latest="
              f"{runs[-1]['build_result'] if runs and runs[-1] else None}")
for p in m["proofs"]:
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        check(f"T9c {p['id']} formalisation belongs to this proof",
              bool(f) and f["proof_id"] == p["id"],
              f"formal proof {p['formalisation']} proof_id="
              f"{f['proof_id'] if f else None}")

# T10 append-only revision integrity
# Cycle 8, Gemini Cycle 7 (a): the chain and manifest cover ALL
# record collections, not just the four Cycle 6 ones. Deleting a
# source, dependency, contributor, pathway or concept used to bypass
# T10a/T10b/T10d entirely, because those collections were not in
# all_records at all.
_CHAIN_COLLECTIONS = (("theorems", m["theorems"]),
                      ("proofs", m["proofs"]),
                      ("formal_proofs", m["formal_proofs"]),
                      ("verification_runs", m["verification_runs"]),
                      ("sources", m["sources"]),
                      ("dependencies", m["dependencies"]),
                      ("contributors", m["contributors"]),
                      ("pathways", m["pathways"]),
                      ("concepts", m["concepts"]),
                      ("ai_agents", m["ai_agents"]))
manifest = m.get("record_manifest", {})
for key, coll in _CHAIN_COLLECTIONS:
    man = manifest.get(key, {})
    ids = sorted(r["id"] for r in coll)
    check(f"T10a manifest count matches {key}",
          man.get("count") == len(coll) and man.get("ids") == ids,
          f"manifest={man.get('count')} actual={len(coll)}")
    if key != "concepts":
        # Concepts carry legacy c-* ids, not MN- ids, so contiguity
        # does not apply to them; every MN- collection is contiguous.
        nums = [int(i.rsplit("-", 1)[1]) for i in ids]
        check(f"T10b {key} ids contiguous from 1 (deletion breaks this)",
              nums == list(range(1, len(ids) + 1)), f"ids={ids}")
all_records = []
for _key, _coll in _CHAIN_COLLECTIONS:
    all_records += _coll
for r in all_records:
    vers = [h["version"] for h in r.get("revision_history", [])]
    check(f"T10c revision_history of {r['id']} contiguous from 1",
          vers == list(range(1, len(vers) + 1)) and bool(vers),
          f"versions={vers}")
# revision_chain recomputation (canonical JSON, sort_keys)
def _canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()

_chain = m.get("revision_chain", [])
_prev = "0" * 64
_chain_ok = len(_chain) == len(all_records)
# Cycle 8, Gemini Cycle 7 (a): chain record_ids must be unique and
# each entry's version must equal the record's revision_history
# length — repeating one record while omitting another used to pass
# on length alone.
_chain_ids = [e.get("record_id") for e in _chain]
if len(_chain_ids) != len(set(_chain_ids)):
    _chain_ok = False
for entry in _chain:
    rec = next((r for r in all_records if r["id"] == entry["record_id"]), None)
    if rec is None:
        _chain_ok = False
        break
    if entry.get("version") != len(rec.get("revision_history", [])):
        _chain_ok = False
        break
    rec_sha = hashlib.sha256(_canon(rec)).hexdigest()
    if rec_sha != entry["record_sha256"] or entry["prev_revision_sha256"] != _prev:
        _chain_ok = False
        break
    _prev = rec_sha
check("T10d revision_chain recomputes (hash chain over current versions)",
      _chain_ok, f"{len(_chain)} entries, {len(all_records)} records")
# T10f — external anchor (Cycle 8, Gemini Cycle 7 (a)/(e)): the chain
# tip, length, model SHA and manifest counts are pinned OUTSIDE the
# model file in model/chain-anchor.json. A lying manifest plus a
# regenerated chain inside the model alone can no longer pass: the
# anchor must match the current model, and re-anchoring records the
# previous tip, so a tip change is visible in the anchor's own diff.
# The cumulative tip (SHA-256 of the concatenated record hashes in
# chain order) is checked as well as the last-record tip: the last
# record's hash alone does not move when an EARLY record changes,
# but the cumulative tip moves on any record change anywhere.
_anchor_path = Path(path).resolve().parent / "chain-anchor.json"
try:
    _anchor = json.loads(_anchor_path.read_text(encoding="utf-8"))
    _model_sha = hashlib.sha256(Path(path).resolve().read_bytes()).hexdigest()
    _tip = _chain[-1]["record_sha256"] if _chain else ""
    _cumulative = hashlib.sha256(
        "".join(e["record_sha256"] for e in _chain).encode()).hexdigest()
    _anchor_counts = {k: manifest.get(k, {}).get("count")
                      for k, _c in _CHAIN_COLLECTIONS}
    check("T10f chain anchor matches the model (tip + cumulative tip + "
          "length + model SHA + manifest counts)",
          _anchor.get("model_sha256") == _model_sha
          and _anchor.get("chain_tip_sha256") == _tip
          and _anchor.get("chain_cumulative_sha256") == _cumulative
          and _anchor.get("chain_length") == len(_chain)
          and _anchor.get("manifest_counts") == _anchor_counts,
          f"anchor tip={str(_anchor.get('chain_tip_sha256'))[:12]} "
          f"model tip={_tip[:12]} anchor cumulative="
          f"{str(_anchor.get('chain_cumulative_sha256'))[:12]} current="
          f"{_cumulative[:12]} anchor model sha="
          f"{str(_anchor.get('model_sha256'))[:12]} current="
          f"{_model_sha[:12]}")
except (OSError, ValueError) as _e:
    check("T10f chain anchor exists and parses", False, str(_e))
tombs = m.get("tombstones", [])
nqe_tomb = [t for t in tombs if "8.7" in t.get("record", "")
            and t.get("removed_date") and t.get("reason")]
check("T10e dated tombstone for the intentional NQE 8.7 removal",
      bool(nqe_tomb), f"{len(tombs)} tombstone(s)")
# T10g (Cycle 10, Gemini Cycle 9 (b)4; hardened Cycle 12, Gemini
# Cycle 11 (b)): tombstones + environment are pinned in the anchor.
# They are NOT chain records, so T10d cannot see them: a tombstone
# deletion bundled with a chained-record edit and a proper re-anchor
# used to pass every check (the cumulative tip moves on the chained
# edit, so the anchor-history rules saw a normal extension). The
# anchor now pins the canonical hashes of both sections plus the
# tombstone count; the count is a high-water mark in
# check_anchor_history.py (rule 4) — tombstones are append-only, so
# a decrease is a deletion. Cycle 12: the anchor ALSO pins the
# per-tombstone hashes (tombstone_hashes), and rule 4 asserts prefix
# preservation — a tombstone SWAP (delete the real one, add a fake
# one, keep the count, re-anchor) used to pass because the whole-list
# hash moved with the re-anchor and the count never decreased; the
# per-record hashes cannot be swapped silently. The old residual
# limit is closed by this check (cycle-12-log.md).
try:
    _anchor_g = json.loads(_anchor_path.read_text(encoding="utf-8"))
    _tomb_sha = hashlib.sha256(
        _canon(m.get("tombstones", []))).hexdigest()
    _env_sha = hashlib.sha256(_canon(m.get("environment", {}))).hexdigest()
    _tomb_hashes = [hashlib.sha256(_canon(t)).hexdigest() for t in tombs]
    check("T10g anchor pins tombstones + environment hashes, tombstone "
          "count and per-tombstone hashes",
          _anchor_g.get("tombstones_sha256") == _tomb_sha
          and _anchor_g.get("environment_sha256") == _env_sha
          and _anchor_g.get("tombstone_count") == len(tombs)
          and _anchor_g.get("tombstone_hashes") == _tomb_hashes,
          f"anchor tombstones={str(_anchor_g.get('tombstones_sha256'))[:12]} "
          f"current={_tomb_sha[:12]} anchor env="
          f"{str(_anchor_g.get('environment_sha256'))[:12]} current="
          f"{_env_sha[:12]} anchor count="
          f"{_anchor_g.get('tombstone_count')} actual={len(tombs)} "
          f"anchor tombstone_hashes="
          f"{[str(h)[:8] for h in (_anchor_g.get('tombstone_hashes') or [])]} "
          f"current={[h[:8] for h in _tomb_hashes]}")
except (OSError, ValueError) as _e:
    check("T10g anchor pins tombstones + environment hashes, tombstone "
          "count and per-tombstone hashes",
          False, f"anchor unreadable: {_e}")

# T11 publication-reference integrity
SRC_RE = re.compile(r"^MN-SRC-\d{6}$")
PUB_OK_TYPES = {"peer_reviewed_journal", "published_monograph",
                "critical_edition"}
for t in m["theorems"]:
    bad_pub = []
    for ref in t.get("publication_reference", []):
        if not SRC_RE.match(ref) or ref not in srcs:
            bad_pub.append(ref)
        elif not str(srcs[ref].get("source_url", "")).startswith(("http://", "https://")):
            bad_pub.append(ref + " (no canonical URL)")
    check(f"T11a publication_reference of {t['id']} resolves to MN-SRC keys with URLs",
          not bad_pub, f"bad: {bad_pub}" if bad_pub else
          f"{t.get('publication_reference')}")
for p in m["proofs"]:
    dim = p["evidence"]["peer_reviewed_publication"]
    if dim["value"] == "present":
        ref = dim.get("evidence_ref")
        src = srcs.get(ref) if ref else None
        ok = bool(src) and src.get("source_type") in PUB_OK_TYPES
        check(f"T11b {p['id']} peer-reviewed 'present' backed by a qualifying source",
              ok, f"ref={ref} source_type={src.get('source_type') if src else None}")

# T12 latest-run freshness (cross-check latest.json vs model AND disk)
_model_path = Path(path).resolve()
_repo_root = _model_path.parent.parent
_latest_path = _repo_root / "lean-test" / "runs" / "latest.json"
try:
    _latest = json.loads(_latest_path.read_text(encoding="utf-8"))
    _latest_err = ""
except (OSError, ValueError) as _e:
    _latest = None
    _latest_err = str(_e)
check("T12a latest.json exists and parses", _latest is not None, _latest_err)
if _latest is not None:
    check("T12b latest.json result is PASS/FAIL/ERROR",
          _latest.get("result") in ("PASS", "FAIL", "ERROR"),
          f"result={_latest.get('result')}")
    _run_file = _latest.get("run_file")
    check("T12c latest.json run_file exists in runs/",
          bool(_run_file) and (_repo_root / "lean-test" / "runs" / _run_file).is_file(),
          f"run_file={_run_file}")
    try:
        from datetime import datetime as _dt
        _dt.fromisoformat(_latest.get("run_finished_utc", ""))
        _ts_ok = True
    except ValueError:
        _ts_ok = False
    check("T12d latest.json run_finished_utc is a valid ISO timestamp", _ts_ok,
          f"run_finished_utc={_latest.get('run_finished_utc')}")
    _env = m.get("environment", {})
    _lat_env = _latest.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        # Cycle 8, Gemini Cycle 7 (a): the read is guarded — a
        # missing Lean file must FAIL this check by name, never crash
        # the suite with an unhandled FileNotFoundError.
        try:
            _disk = (_repo_root / _rel).read_bytes() if _rel else b""
        except OSError as _e:
            check(f"T12e latest.json {_field} == model pin == on-disk file hash",
                  False, f"Lean file unreadable ({_rel}): {_e}")
            continue
        _disk_sha = hashlib.sha256(_disk).hexdigest() if _disk else ""
        # A format-only 64-hex dummy in the model env fails here: it
        # cannot equal the on-disk file hash.
        check(f"T12e latest.json {_field} == model pin == on-disk file hash",
              _lat_env.get(_field) == _env.get(_field) == _disk_sha
              and bool(_disk_sha),
              f"latest={str(_lat_env.get(_field))[:12]} "
              f"model={str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    # T12f (Cycle 8, Gemini Cycle 7 (a); hardened Cycle 12, Gemini
    # Cycle 11 (b) Miss 1): latest.json must be BYTE-IDENTICAL to
    # the run record file it points at. The old field comparison
    # (result, run_finished_utc, verify_file_sha256,
    # test_file_sha256) let a forged latest.json with mismatched
    # lean_toolchain / mathlib_rev pass, because those fields were
    # never compared. write_record() writes the same serialised
    # text to both files, so byte equality is the correct
    # invariant — any field difference is a byte difference. A
    # missing run_file fails by name, never crashes the suite.
    if not _run_file:
        check("T12f latest.json is byte-identical to runs/<run_file> on disk",
              False, "latest.json has no run_file")
    else:
        try:
            _run_bytes = (_repo_root / "lean-test" / "runs"
                          / _run_file).read_bytes()
            _latest_bytes = _latest_path.read_bytes()
            _run_sha = hashlib.sha256(_run_bytes).hexdigest()
            _latest_sha = hashlib.sha256(_latest_bytes).hexdigest()
            check("T12f latest.json is byte-identical to runs/<run_file> on disk",
                  _run_sha == _latest_sha,
                  f"run file sha={_run_sha[:12]} latest sha={_latest_sha[:12]}")
        except OSError as _e:
            check("T12f latest.json is byte-identical to runs/<run_file> on disk",
                  False, f"run record unreadable ({_run_file}): {_e}")
    # T12g (Cycle 8, Gemini Cycle 7 (a); hardened Cycle 10, Gemini
    # Cycle 9 (a)/(b)2): latest.json toolchain and Mathlib values
    # must match the model pins — the OBSERVED values, not only the
    # pinned copies. The observed lean_toolchain is the full
    # toolchain string the pipeline read ("leanprover/lean4:v4.36.0")
    # while the model pins the bare version ("4.36.0"), so both
    # forms are accepted; a forged latest.json whose observed
    # toolchain/Mathlib differ from the model must FAIL even when
    # its pinned_* copies match.
    _obs_tc = _lat_env.get("lean_toolchain")
    _obs_rev = _lat_env.get("mathlib_rev")
    _tc_ok = (_obs_tc == _env.get("lean_toolchain")
              or _obs_tc == f"leanprover/lean4:v{_env.get('lean_toolchain')}")
    check("T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins",
          _tc_ok and _obs_rev == _env.get("mathlib_rev")
          and _lat_env.get("pinned_lean_toolchain") == _env.get("lean_toolchain")
          and _lat_env.get("pinned_mathlib_rev") == _env.get("mathlib_rev"),
          f"observed toolchain={_obs_tc} mathlib="
          f"{str(_obs_rev)[:12]} pinned toolchain="
          f"{_lat_env.get('pinned_lean_toolchain')} model toolchain="
          f"{_env.get('lean_toolchain')} model mathlib="
          f"{str(_env.get('mathlib_rev'))[:12]}")

# T13 statement/author/date integrity + dependency endpoints
_statements = [t["informal_statement"] for t in m["theorems"]]
check("T13a theorem statements non-empty and distinct",
      all(len(s) > 20 for s in _statements)
      and len(set(_statements)) == len(_statements),
      f"{len(_statements)} statements, {len(set(_statements))} distinct")
for t in m["theorems"]:
    _auth = t.get("author")
    _auth_ok = (_auth == "unknown" or
                (isinstance(_auth, list)
                 and all(a in {c["id"] for c in m["contributors"]}
                         for a in _auth)))
    check(f"T13b {t['id']} author resolves to a contributor or 'unknown'",
          _auth_ok, f"author={_auth}")
    check(f"T13c {t['id']} date present",
          bool(str(t.get("date", "")).strip()), f"date={t.get('date')}")
    check(f"T13d {t['id']} statement is not another record's title/author/date",
          t["informal_statement"] not in
          [o["title"] for o in m["theorems"] if o["id"] != t["id"]],
          "statement looks swapped with another record's title")
for d in m["dependencies"]:
    def _endpoint_ok(kind, rid):
        return (rid in thms if kind == "theorem" else
                rid in cons if kind == "concept" else False)
    check(f"T13e dependency {d['id']} endpoints resolve",
          _endpoint_ok(d["from_kind"], d["from_id"])
          and _endpoint_ok(d["to_kind"], d["to_id"]),
          f"{d['from_kind']}:{d['from_id']} -> {d['to_kind']}:{d['to_id']}")

# T14 model<->Lean declaration binding (Cycle 8, Gemini Cycle 7 (e)):
# the formal_proofs records' mathlib_declaration values must be
# exactly the declarations VerifyClassics.lean prints axioms for.
# Otherwise the pipeline could verify one set of theorems while
# the model claims another. The pipeline (verify_pipeline.py v6)
# derives its EXPECTED_DECLS from the model the same way, so the
# binding is enforced on both sides.
# Cycle 10, Gemini Cycle 9 (b)3: the Lean file is read from the
# model environment's verify_file (never a hardcoded path), and its
# comments are stripped first — a "#print axioms" inside a Lean
# block comment (/- ... -/) or line comment must not count as a
# declaration. The stripper honours nesting and string literals,
# mirroring verify_pipeline.strip_comments.
# Cycle 12: the expected count is derived from the model
# (len(formal_proofs) >= 1) instead of the hardcoded 5 — the
# equality with the Lean declarations already enforces the count,
# and a hardcoded 5 would break the suite the day theorem #5 is
# admitted.
def _strip_lean_comments(text):
    out = []
    i, n = 0, len(text)
    depth = 0
    while i < n:
        if depth:
            if text.startswith("/-", i):
                depth += 1
                i += 2
            elif text.startswith("-/", i):
                depth -= 1
                i += 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            depth = 1
            i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i)
            if j == -1:
                break
            out.append("\n")
            i = j + 1
        elif text[i] == '"':
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(text[i:j])
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


_vc_rel = m.get("environment", {}).get("verify_file")
try:
    if not _vc_rel:
        raise OSError("model environment.verify_file is absent")
    _vc_text = (_repo_root / _vc_rel).read_text(encoding="utf-8")
    _lean_decls = sorted(set(re.findall(
        r"^#print axioms\s+(\S+)\s*$",
        _strip_lean_comments(_vc_text), re.M)))
    _vc_err = ""
except OSError as _e:
    _lean_decls = []
    _vc_err = str(_e)
_fml_decls = sorted(f.get("mathlib_declaration")
                    for f in m["formal_proofs"])
check("T14 formal_proofs mathlib_declaration == VerifyClassics.lean "
      "#print axioms declarations",
      _lean_decls == _fml_decls and len(_fml_decls) >= 1
      and all(_fml_decls),
      f"lean={_lean_decls} model={_fml_decls}" if not _vc_err else _vc_err)

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
    sys.exit(1)
print("RESULT: ALL TESTS PASS")
```

## PART 4 — Generated-HTML test suite (test_prototype.py) — CHANGED, in full

SHA-256: `bbbd0f09f2d9107c0448f4d1ba4c18b1e3d19fc36d6d9804a1a0a1e388fa4880`

```python
#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (that is MN-BL-03,
blocked — it needs a browser task). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v12.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Theorem count matches the model, with MN- IDs matching the model.
  R2  0 "NQE" / "Theorem 8.7" / "Jensen" strings in the page
      (case-insensitive).
  R3  Dependency edges: count derived from the model, every endpoint
      resolving to a theorem (legacy id) or concept id; the
      theorem->theorem edge sqrt2 -> pythagoras is present.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration CODE present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail) — code-presence only, not a rendering check.
  R6  Wrapping CSS code present: `.term pre` wraps
      (white-space:pre-wrap, overflow-wrap:anywhere,
      word-break:break-word) and `td.note` wraps
      (overflow-wrap:anywhere, word-break:break-word) —
      code-presence only, not a rendering check.
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS visit arrays and POS (actually parsed, not substring
      search) contain all theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS.
  R9  Footer surfaces the latest Lean verification re-run from
      lean-test/runs/latest.json — result, run file, run_finished_utc
      and verify_file_sha256 prefix must match latest.json EXACTLY.
      If the latest run is ERROR, the page must also carry the
      prominent top-of-page banner with the wording "verification
      status unconfirmed" (and must not carry one when the latest run
      is PASS). If the latest run is FAIL, the page must carry the
      banner with the wording "verification FAILED" — and a FAIL
      banner is only lawful when NO formal proof in the model still
      claims verification_status == "verified" AND no proof with a
      formalisation still shows dimension 3 as "present" (the
      generator refuses a FAIL build otherwise — see
      build_prototype.py step 12b, Cycle 8 fail-closed build,
      Cycle 10 dim3 refinement). The banner's result group must
      equal the run result and its timestamp group must equal
      run_finished_utc (Cycle 10 — the Cycle 8 tightening claimed
      this but only ever checked the wording group). The footer
      qualification note must be present iff the latest run is not
      PASS. In the FAIL state the banner and the footer note must
      say the per-proof "Formal Lean verification" rows read
      "absent" and must NOT claim "present" rows exist (Cycle 12 —
      there are none: the generator refuses a FAIL build until every
      formalised proof's dimension 3 is "absent"). If latest.json
      is missing, malformed or SHA-mismatched, R9 FAILS (the
      generator refuses to ship in that case — see
      build_prototype.py step 12b).
  R10 checkTag matches the model (Cycle 10): a PROOFS entry's
      checkTag is "lean" iff its main proof's dimension 3
      ("Formal Lean verification") is "present", else "none" —
      the generator derives it, never hardcodes it.
"""
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): the defaults used to be
# bare relative paths, so the suite only worked when run from
# model/ — CI runs `python3 model/test_prototype.py` from the repo
# root and died with "cannot read html/model". The defaults are now
# resolved from this file's own location, so the suite works from
# ANY working directory.
HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v12.html")
MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")

DIM_LABELS = [
    "Established literature proof",
    "Peer-reviewed publication",
    "Formal Lean verification",
    "Independent reproduction",
    "AI contribution",
]
DIM_KEYS = [
    "established_proof_in_literature",
    "peer_reviewed_publication",
    "formal_lean_verification",
    "independent_reproduction",
    "ai_contribution",
]
VALUES = {"present", "absent", "unknown"}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def extract_js_array(html, var):
    """Return the parsed JSON value of `var NAME = [...];` in the HTML.

    Returns None if the declaration is absent or unparseable — the
    caller fails a named check instead of crashing.
    """
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except (ValueError, json.JSONDecodeError):
        return None


print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
print(f"  html={HTML} model={MODEL}")

try:
    html = open(HTML, encoding="utf-8").read()
except OSError as e:
    print(f"FAIL cannot read html: {e}")
    sys.exit(1)
try:
    model = json.load(open(MODEL, encoding="utf-8"))
except (OSError, ValueError) as e:
    print(f"FAIL cannot read model: {e}")
    sys.exit(1)

try:
    proofs = extract_js_array(html, "PROOFS")
    concepts = extract_js_array(html, "CONCEPTS")
    edges = extract_js_array(html, "EDGES")
    check("R0 PROOFS/CONCEPTS/EDGES parse as JSON",
          isinstance(proofs, list) and isinstance(concepts, list)
          and isinstance(edges, list),
          f"proofs={type(proofs).__name__} concepts={type(concepts).__name__} "
          f"edges={type(edges).__name__}")
    if not isinstance(proofs, list):
        proofs = []
    if not isinstance(concepts, list):
        concepts = []
    if not isinstance(edges, list):
        edges = []

    model_thm_ids = [t["id"] for t in model["theorems"]]
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    legacy_ids = set(legacy.values())
    concept_ids = {c["id"] for c in concepts if isinstance(c, dict)}

    # --- R1: theorem count matches the model, MN- IDs match the model ---
    # Cycle 12: the count is derived from the model, never hardcoded
    # (the old `len(proofs) == 4` would break the suite the day
    # theorem #5 is admitted).
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 theorem count matches the model, MN- IDs match the model",
          len(proofs) == len(model["theorems"])
          and sorted(mn_ids) == sorted(model_thm_ids),
          f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

    # --- R2: forbidden strings absent (case-insensitive) ---
    low = html.lower()
    bad = {s: low.count(s.lower()) for s in ("NQE", "Theorem 8.7", "Jensen")}
    check("R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive)",
          all(v == 0 for v in bad.values()), f"counts={bad}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge, None for any missing element.

        A short or non-list edge must fail R3 as unresolved — never
        crash the suite with IndexError (Cycle 4 break test caught
        the first fix missing this: the unresolved comprehension
        itself indexed e[1]).
        """
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    unresolved = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
                     and e[0] == "sqrt2" and e[1] == "pythagoras"
                     for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}")
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) == 1,
          f"model theorem->theorem edges={len(tt_model)}")

    # --- R4: evidence 5 rows per proof, labels + values match the model ---
    main_proof = {}
    for t in model["theorems"]:
        main = next((p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main"), None)
        if main is None:
            check("R4 model main proof exists for every theorem", False,
                  f"no main proof for {t['id']}")
        else:
            main_proof[t["id"]] = main
    r4_ok = True
    r4_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            r4_ok = False
            r4_detail.append(f"non-object PROOFS entry: {p!r}")
            continue
        ev = p.get("evidence")
        if not isinstance(ev, list) or len(ev) != 5:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: {len(ev) if isinstance(ev, list) else 'not-a-list'} rows")
            continue
        labels = [row[0] for row in ev if isinstance(row, list) and len(row) >= 2]
        values = [row[1] for row in ev if isinstance(row, list) and len(row) >= 2]
        if labels != DIM_LABELS or any(v not in VALUES for v in values):
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: labels/values wrong: {labels} {values}")
            continue
        # values must match the model main proof's evidence, in DIM_KEYS order
        if p.get("mnId") not in main_proof:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: no such theorem in the model")
            continue
        expected = [main_proof[p["mnId"]]["evidence"][k]["value"] for k in DIM_KEYS]
        if values != expected:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: page values {values} != model {expected}")
    check("R4 evidence 5 rows per proof, labels + values match model",
          r4_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r4_detail) if r4_detail else
          f"{len(proofs)} proofs x 5 rows, values match model")

    # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
    needles = [
        "var detailOrigin = 'explore';",
        "function openDetail(id, origin){",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Explore",
    ]
    missing = [n for n in needles if n not in html]
    check("R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check)",
          not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

    # --- R6: wrapping CSS code present (code-presence only) ---
    term = re.search(r"\.term pre\{([^}]*)\}", html)
    note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
    term_ok = bool(term) and all(s in term.group(1) for s in
                                 ("white-space:pre-wrap", "overflow-wrap:anywhere",
                                  "word-break:break-word"))
    note_ok = bool(note) and all(s in note.group(1) for s in
                                 ("overflow-wrap:anywhere", "word-break:break-word"))
    check("R6 lean code-block wrapping CSS present (.term pre) (code-presence only)",
          term_ok, f"rule={'found' if term else 'MISSING'}")
    check("R6b evidence-cell wrapping CSS present (td.note) (code-presence only)",
          note_ok, f"rule={'found' if note else 'MISSING'}")

    # --- R7: footer model counts match the model ---
    fm = re.search(
        r"Data model:.*?(\d+) theorems, (\d+) proof records, "
        r"(\d+) dependency edges \((\d+) theorem→theorem\), "
        r"(\d+) formal proofs, (\d+) verification runs\.", html)
    expected = (len(model["theorems"]), len(model["proofs"]),
                len(model["dependencies"]), len(tt_model),
                len(model["formal_proofs"]), len(model["verification_runs"]))
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    pos_m = re.search(r"var POS = \{(.*?)\};", html, re.S)
    pos_ids = set()
    pos_ok = False
    if pos_m:
        pos_ids = set(re.findall(r"(\w+):\{x:", pos_m.group(1)))
        pos_ok = pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids",
          levels_ok and pos_ok,
          f"POS ids={sorted(pos_ids)} visit ids={sorted(visit_ids)} "
          f"legacy={sorted(legacy_ids)}")
    check("R8b no duplicate MN- IDs or proof ids",
          len(mn_ids) == len(set(mn_ids)) and
          len({p.get("id") if isinstance(p, dict) else None for p in proofs}) == len(proofs),
          f"mnIds={mn_ids}")

    # --- R9: footer surfaces the latest Lean verification re-run ---
    # Exact equality with latest.json: result, run file,
    # run_finished_utc and verify_file_sha256 prefix. Banner
    # presence AND wording must match the result (Cycle 8): ERROR
    # -> banner "verification status unconfirmed"; FAIL -> banner
    # "verification FAILED", lawful only when no formal proof still
    # claims verified; PASS -> no banner. The footer qualification
    # note must be present iff the latest run is not PASS. Missing /
    # malformed / SHA-mismatched latest.json FAILS R9 (the generator
    # refuses to ship in that case, so a committed page that fails R9
    # here is stale or hand-edited).
    latest_path = (Path(MODEL).resolve().parent.parent / "lean-test"
                   / "runs" / "latest.json")
    r9_ok = False
    r9_detail = ""
    try:
        latest = json.loads(latest_path.read_text(encoding="utf-8"))
        run_result = latest.get("result")
        run_file = latest.get("run_file")
        run_when = latest.get("run_finished_utc")
        lat_env = latest.get("environment", {})
        lat_sha = str(lat_env.get("verify_file_sha256", ""))
        model_env = model.get("environment", {})
        disk_sha = ""
        for _field, _rel in (("verify_file_sha256",
                              model_env.get("verify_file")),
                             ("test_file_sha256",
                              model_env.get("test_file"))):
            if _rel:
                import hashlib as _hl
                disk_sha = _hl.sha256(
                    (Path(MODEL).resolve().parent.parent / _rel
                     ).read_bytes()).hexdigest()
                if not (lat_env.get(_field) == model_env.get(_field)
                        == disk_sha):
                    raise ValueError(
                        f"latest.json {_field} mismatch: latest="
                        f"{str(lat_env.get(_field))[:12]} model="
                        f"{str(model_env.get(_field))[:12]} "
                        f"disk={disk_sha[:12]}")
        fm9 = re.search(
            r"Latest Lean verification re-run: <strong>(PASS|FAIL|ERROR)</strong>"
            r" — (\S+) \([^;]+; run_finished_utc ([^;]+); "
            r"verify_file_sha256 ([0-9a-f]{12})",
            html)
        banner_m = re.search(
            r'<div id="lean-check-banner"[^>]*>.*?Latest automated Lean '
            r"check: <strong>(PASS|FAIL|ERROR)</strong> \(([^)]+)\)"
            r" — (verification status unconfirmed|verification FAILED)\.",
            html, re.S)
        # Banner group(1) must equal the run result; group(2) must
        # equal run_finished_utc; the wording must match the result.
        # Cycle 10, Gemini Cycle 9 (c) Gap 3 / (a): the Cycle 8
        # code only ever checked group(3) — a banner claiming the
        # wrong result or the wrong timestamp passed. All three
        # groups are asserted now.
        expected_wording = {"ERROR": "verification status unconfirmed",
                            "FAIL": "verification FAILED"}.get(run_result)
        # PASS expects no banner at all, so there is no wording to
        # check; ERROR/FAIL require the banner with the exact wording.
        banner_wording_ok = (True if run_result == "PASS" else
                             bool(banner_m) and bool(expected_wording)
                             and banner_m.group(1) == run_result
                             and banner_m.group(2) == run_when
                             and banner_m.group(3) == expected_wording)
        # A FAIL banner is only lawful when no formal proof still
        # claims verified (Cycle 8 fail-closed build) AND no proof
        # with a formalisation still shows dimension 3 as "present"
        # (Cycle 10, Gemini Cycle 9 (c) Gap 2 — the generator
        # refuses a FAIL build on either condition, so R9 must
        # mirror both).
        still_verified = [f["id"] for f in model.get("formal_proofs", [])
                          if f.get("verification_status") == "verified"]
        dim3_present = [p["id"] for p in model.get("proofs", [])
                        if p.get("formalisation")
                        and p.get("evidence", {}).get(
                            "formal_lean_verification", {}).get("value")
                        == "present"]
        fail_banner_lawful = (run_result != "FAIL"
                              or (not still_verified
                                  and not dim3_present))
        banner_ok = ((run_result in ("FAIL", "ERROR")) == bool(banner_m)
                     and banner_wording_ok and fail_banner_lawful)
        # Footer qualification note present iff result != PASS.
        note_m = re.search(
            r"Note: the latest re-run (did not pass|FAILED) —",
            html)
        note_ok = (run_result != "PASS") == bool(note_m)
        if note_m and run_result != "PASS":
            note_ok = note_ok and (
                (run_result == "ERROR"
                 and note_m.group(1) == "did not pass")
                or (run_result == "FAIL"
                    and note_m.group(1) == "FAILED"))
        # Cycle 12, Gemini Cycle 11 (c) Defect 2: in the FAIL state
        # the banner and the footer note must say the per-proof
        # "Formal Lean verification" rows read "absent" and must NOT
        # claim "present" rows exist — there are none (the generator
        # refuses a FAIL build until every formalised proof's
        # dimension 3 is "absent"). The ERROR wording keeps its
        # "present" rows claim: in the ERROR state the proofs still
        # claim verified and the rows really are on the page.
        fail_text_ok = True
        fail_text_detail = ""
        if run_result == "FAIL":
            banner_full_m = re.search(
                r'<div id="lean-check-banner"[^>]*>(.*?)</div>',
                html, re.S)
            banner_full = banner_full_m.group(1) if banner_full_m else ""
            note_full_m = re.search(
                r"Note: the latest re-run FAILED —(.*?)</em>",
                html, re.S)
            note_full = note_full_m.group(0) if note_full_m else ""
            fail_text_ok = ("absent" in banner_full
                            and "present" not in banner_full
                            and "absent" in note_full
                            and "present" not in note_full)
            fail_text_detail = (f"FAIL banner text={'OK' if ('absent' in banner_full and 'present' not in banner_full) else 'WRONG'}; "
                                f"FAIL footer note text={'OK' if ('absent' in note_full and 'present' not in note_full) else 'WRONG'}")
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok and fail_text_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"with result wording; footer note "
                         f"{'present' if note_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR, result + timestamp "
                         f"+ wording must match latest.json); banner "
                         f"groups={banner_m.groups() if banner_m else 'NONE'}; "
                         f"footer note={'present' if note_m else 'absent'} "
                         f"(required iff not PASS); still-verified proofs="
                         f"{still_verified}; dim3 still present="
                         f"{dim3_present}"
                         + (f"; {fail_text_detail}" if fail_text_detail else ""))
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR with result + timestamp + wording; FAIL banner "
          "only when no proof still claims verified and no formalised "
          "proof's dim3 is still present; footer note iff not PASS)",
          r9_ok, r9_detail)

    # --- R10: checkTag matches the model (Cycle 10, (c) Gap 2) ---
    # The generator derives checkTag from the main proof's dimension
    # 3: "lean" iff "Formal Lean verification" is "present", else
    # "none". A hardcoded "lean" would keep a flipped proof under
    # the page's Lean filter.
    r10_ok = True
    r10_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            continue
        main = main_proof.get(p.get("mnId"))
        if main is None:
            continue
        expected_tag = ("lean" if main["evidence"]
                        ["formal_lean_verification"]["value"] == "present"
                        else "none")
        if p.get("checkTag") != expected_tag:
            r10_ok = False
            r10_detail.append(
                f"{p.get('mnId')}: checkTag={p.get('checkTag')!r} "
                f"expected {expected_tag!r} (dim3="
                f"{main['evidence']['formal_lean_verification']['value']})")
    check("R10 checkTag matches the model (lean iff formal Lean "
          "verification present, else none)",
          r10_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r10_detail) if r10_detail else
          f"{len(proofs)} proofs, checkTag derived from dim3")
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
```

## PART 5 — Prototype generator (build_prototype.py) — CHANGED, in full

SHA-256: `fcee3e283e9a20a1b44ae72ba7bf96a962b33e7cfa165d44249a9428f0f99a73`

```python
#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v12.html (next to this file)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
  * Cycle 10: the FAIL refusal (step 12b) also fires when any
    proof with a formalisation still shows dimension 3
    ("Formal Lean verification") as "present" — flipping the
    formal proof's status alone is not enough; the dimension the
    page actually displays must be flipped to "absent" with it.
    And proof_js() derives "checkTag" from dimension 3 ("lean"
    iff present, else "none") instead of hardcoding "lean", so a
    flipped proof no longer appears under the page's Lean filter
    or with a Lean badge.
  * Cycle 12: all data paths resolve from this file's own location
    (CWD-independent — CI runs the generator from the repo root,
    and the bare relative paths used to die there); the footer
    model counts are derived from the model, never hardcoded, so
    admitting theorem #5 does not break the build; and the FAIL
    banner / footer note no longer claim "Formal Lean
    verification: present" rows exist — in the FAIL state there
    are none (step 12b refuses to build until every formalised
    proof's dimension 3 reads "absent"), so the wording now says
    the rows read "absent".
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): MODEL / TEMPLATE / OUT used
# to be bare relative paths, so the generator only worked when run
# from model/. They are now resolved from this file's own location,
# so the generator works from ANY working directory.
MODEL = str(_HERE / "mathnet-model-v1.json")
TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
OUT = "generated-prototype-v12.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()

LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    logical = [[a["title"], a["kind"], a["desc"]] for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: checkTag is derived from
    # the main proof's dimension 3 ("Formal Lean verification"),
    # never hardcoded. A proof whose formal verification was
    # flipped to "absent" (genuine FAIL lifecycle) gets "none", so
    # it no longer appears under the page's "Has a Lean
    # formalisation" filter. "ai" is a template value for
    # AI-verified-only proofs; no model record carries it today.
    _dim3 = main["evidence"]["formal_lean_verification"]["value"]
    _check_tag = "lean" if _dim3 == "present" else "none"
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": t["badges"],
        "badgeLabels": t["badgeLabels"],
        "checkTag": _check_tag,
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
    }
    return "  " + json.dumps(obj, ensure_ascii=False) + ","


def _counts_paragraph():
    """The footer Data model paragraph, with counts derived from the
    model — never hardcoded (Cycle 12, Gemini Cycle 11 (e)2). The
    old text said "4 theorems, 12 proof records, 8 dependency edges
    (1 theorem→theorem), 5 formal proofs, 6 verification runs" in
    three places; admitting theorem #5 would have broken the build
    (step 12b asserts the paragraph is present) and the suite (R7
    already derives its expected counts from the model)."""
    _tt = len([d for d in m["dependencies"]
               if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"])
    return (f"<p>Data model: <strong>mathnet-model-v1.json</strong> — "
            f"{len(m['theorems'])} theorems, {len(m['proofs'])} proof records, "
            f"{len(m['dependencies'])} dependency edges ({_tt} theorem→theorem), "
            f"{len(m['formal_proofs'])} formal proofs, "
            f"{len(m['verification_runs'])} verification runs. The model is the source "
            f"of truth; this page is generated from it.</p>")


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
proofs_js = "var PROOFS = [\n" + "\n".join(proof_js(t) for t in m["theorems"])[:-1] + "\n];"
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ("c-prime", "primes"): (0.5, -4, -10),
    ("c-div", "primes"): (0.45, -32, -6),
    ("c-div", "sqrt2"): (0.62, 34, -8),
    ("c-contra", "sqrt2"): (0.5, 46, -4),
    ("c-contra", "primes"): (0.40, 0, -14),
    ("c-induct", "sum"): (0.5, 40, -6),
    ("c-right", "pythagoras"): (0.5, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    label = EDGE_LABEL[d["relationship"]]
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    frac, ox, oy = EDGE_POS[(frm, to)]
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
pos_js = "var POS = { " + ", ".join(
    f'{LEGACY[t["id"]]}:{{x:{m["graph_positions"][t["id"]]["x"]},y:{m["graph_positions"][t["id"]]["y"]}}}'
    for t in m["theorems"]) + " };"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Idempotent: the v5 export already carries the model-generated form.
patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")

# ---- 6. LEVELS visit lists: legacy ids -> MN ids (graph uses legacy keys) ----
# LEVELS live in the PROOFS-derived section; visit arrays use legacy ids.
# They are correct as-is (render uses p.id = legacy id). No change needed,
# but assert all four legacy ids still appear in LEVELS.
for legacy in LEGACY.values():
    assert f'"{legacy}"' in html, f"LEVELS missing legacy id {legacy}"

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    " + _counts_paragraph(),
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: flipping the formal
    # proof's status alone is NOT enough — the refusal also fires
    # while any proof WITH a formalisation still shows dimension 3
    # ("Formal Lean verification") as "present". That dimension is
    # what the page actually displays per proof; a FAIL build must
    # never ship a "present" row beside a refuted run. The flip
    # (status -> failed AND dimension 3 -> absent) is the one
    # atomic operator step the §4.5 lifecycle requires.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    _dim3_present = [p["id"] for p in m.get("proofs", [])
                     if p.get("formalisation")
                     and p.get("evidence", {}).get(
                         "formal_lean_verification", {}).get("value")
                     == "present"]
    if _still_verified or _dim3_present:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified and/or "
              f"formalised proof(s) {_dim3_present} still show Formal "
              "Lean verification as 'present' — refusing to ship a "
              "refuted proof beside a 'verified' label (spec "
              "§3.6/§4.5, Cycle 8 fail-closed build, Cycle 10 dim3 "
              "refinement). Flip the affected proof(s) to failed "
              "(mint an MN-VRF) AND their dimension 3 to 'absent' "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = _counts_paragraph()
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    # Cycle 12, Gemini Cycle 11 (c) Defect 2: the FAIL banner and
    # footer note used to say the per-proof "Formal Lean
    # verification: present" rows record the MN-VRF history — false
    # in the FAIL state, because step 12b refuses to build until
    # every formalised proof's dimension 3 reads "absent", so there
    # ARE no "present" rows on the page. The FAIL wording now says
    # the rows read "absent". The ERROR wording is unchanged — in
    # the ERROR state the proofs still claim verified and the
    # "present" rows really are on the page.
    _n_vrf = len(m['verification_runs'])
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _banner_tail = (" The per-proof “Formal Lean verification” rows "
                        "below now read “absent” — every affected formal "
                        "proof has already been flipped to failed.")
        _footer_note = (f" <em>Note: the latest re-run FAILED — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification” rows below now read “absent”.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _banner_tail = (" The per-proof “Formal Lean verification: present” "
                        "rows below record the MN-VRF history, not this "
                        "latest re-run.")
        _footer_note = (f" <em>Note: the latest re-run did not pass — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}.{_banner_tail}</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = _counts_paragraph()
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

open(_HERE / (OUT + ".tmp"), "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
print("  'NQE' mentions:", html.count("NQE"), "| 'Theorem 8.7' mentions:", html.count("Theorem 8.7"))
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
# Cycle 12: run the suite from this file's directory, so the
# generator works from ANY working directory (CI runs it from the
# repo root, where a bare "test_prototype.py" would not resolve).
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True, cwd=str(_HERE))
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(_HERE / (OUT + ".tmp"))
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(_HERE / (OUT + ".tmp"), _HERE / OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
```

## PART 6 — Anchor-history check (check_anchor_history.py) — CHANGED, in full

SHA-256: `1aa3369f59a4f87c97fa8bb57c493636e7ac240021076a032348fab722265568`

```python
#!/usr/bin/env python3
"""MATHNET chain-anchor history check (Cycle 8, (e), MN-BL-13).

Pins the revision_chain tip / manifest high-water marks against the
PREVIOUS git commit, so a model edit that is not re-anchored — or an
anchor that is rewritten instead of extended — fails the gate.

  python3 check_anchor_history.py [--base-ref <git-ref>]
  python3 check_anchor_history.py --base-model <path> --base-anchor <path>

The HEAD side is always the working-tree files
(model/mathnet-model-v1.json, model/chain-anchor.json). The BASE side
is `git show <base-ref>:<path>` by default (HEAD~1), or the two
explicit files with --base-model/--base-anchor (local testing
without git).

Rules (exit 1 with a named failure otherwise):
  1. The HEAD anchor's model_sha256 must equal the HEAD model file's
     SHA-256 (the anchor pins THIS model, not an older one).
  2. If the model changed base -> HEAD but the anchor did NOT change
     (same chain_cumulative_sha256 AND same tombstones/environment
     hashes AND same tombstone count), the edit was not re-anchored:
     FAIL. A liar who edits the model and leaves the anchor alone is
     caught here even if the in-model chain was re-forged.
  3. If the anchor changed, its prev_chain_cumulative_sha256 (and
     prev_chain_tip_sha256 / prev_chain_length) must equal the BASE
     anchor's values, and its prev_tombstones_sha256 /
     prev_environment_sha256 must equal the BASE anchor's
     tombstones_sha256 / environment_sha256: the anchor is extended,
     never rewritten. A base anchor that predates the Cycle 10 pins
     has no such fields, so those two sub-checks are skipped for
     that transition only (None == None).
  4. Manifest counts, chain length and tombstone_count are
     high-water marks: no collection count, no chain length and no
     tombstone count may DECREASE base -> HEAD. A record removal
     must go through a dated tombstone record, which keeps the
     record in the collection — so a decrease is a silent deletion,
     and it fails. Tombstones themselves are append-only, so a
     tombstone_count decrease is a tombstone deletion. Cycle 12:
     the per-tombstone hashes (anchor tombstone_hashes) must also
     be prefix-preserved — the HEAD list must start with the BASE
     list. A SWAP (delete the real tombstone, add a fake one, keep
     the count, re-anchor) used to pass every check, because the
     whole-list hash moved with the re-anchor and the count never
     decreased; the per-record hashes cannot be swapped silently.
     A base anchor that predates the Cycle 12 pins has no such
     field, so that sub-check is skipped for that transition only.
  5. If the anchor changed, its model_sha256 must equal the HEAD
     model SHA-256 (rule 1 covers this too, stated twice on purpose).

If the BASE has no anchor file at all (first commit that introduces
one), the history rules are skipped with a note and exit 0 — there
is nothing to pin against yet. The in-model chain itself is checked
by test_model.py (T10/T10f/T10g), not here.

Cycle 10, Gemini Cycle 9 (b)1: if the BASE REF itself is not in
this clone's git history (a shallow checkout, e.g. fetch-depth: 2
on a multi-commit push — the ref the workflow passes is older than
the checkout depth), the tool FAILS LOUDLY instead of silently
skipping the history rules. The old code treated "git show
returned nothing" as "first anchor commit" in every case, which
is exactly how a shallow clone silently disabled the whole gate.
A genuinely missing ANCHOR FILE at an existing ref still skips
with a note (first anchor commit); a missing REF is a failure.
The workflow must therefore check out with fetch-depth: 0.

Exit 0 only if every applicable rule passes. No files are changed.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_REL = "model/mathnet-model-v1.json"
ANCHOR_REL = "model/chain-anchor.json"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_show(ref, rel):
    """File contents at a git ref, or None if the ref/file is absent.

    Cycle 12: git runs with cwd at the repo root (this file's
    parent's parent), so the tool works from ANY working directory
    — CI runs it from the repo root, local runs from model/."""
    p = subprocess.run(["git", "show", f"{ref}:{rel}"],
                       capture_output=True, text=True,
                       cwd=str(HERE.parent))
    if p.returncode != 0:
        return None
    return p.stdout


def git_ref_exists(ref):
    """True iff the ref resolves to a commit in this clone.

    Cycle 10: distinguishes "the ref is not in this (shallow)
    clone" from "the file does not exist at that ref". The old
    code could not tell them apart, so a shallow checkout silently
    skipped every history rule.
    """
    p = subprocess.run(["git", "cat-file", "-e", f"{ref}^{{commit}}"],
                       capture_output=True, text=True,
                       cwd=str(HERE.parent))
    return p.returncode == 0


def load_json_text(text, label):
    try:
        return json.loads(text)
    except ValueError as exc:
        print(f"FAIL {label} is not valid JSON: {exc}")
        sys.exit(1)


def main(argv):
    base_ref = "HEAD~1"
    base_model_path = None
    base_anchor_path = None
    i = 0
    while i < len(argv):
        if argv[i] == "--base-ref" and i + 1 < len(argv):
            base_ref = argv[i + 1]
            i += 2
        elif argv[i] == "--base-model" and i + 1 < len(argv):
            base_model_path = argv[i + 1]
            i += 2
        elif argv[i] == "--base-anchor" and i + 1 < len(argv):
            base_anchor_path = argv[i + 1]
            i += 2
        else:
            print(f"FAIL unknown argument: {argv[i]}")
            return 1

    head_model_path = HERE.parent / MODEL_REL
    head_anchor_path = HERE.parent / ANCHOR_REL
    if not head_model_path.is_file():
        print(f"FAIL HEAD model not found: {head_model_path}")
        return 1
    if not head_anchor_path.is_file():
        print(f"FAIL HEAD anchor not found: {head_anchor_path}")
        return 1
    head_model_sha = sha256_file(head_model_path)
    head_anchor = load_json_text(
        head_anchor_path.read_text(encoding="utf-8"), "HEAD anchor")
    fails = []

    # Rule 1: HEAD anchor pins the HEAD model.
    if head_anchor.get("model_sha256") != head_model_sha:
        fails.append(
            "HEAD anchor model_sha256 does not equal the HEAD model "
            f"SHA-256 (anchor={str(head_anchor.get('model_sha256'))[:12]} "
            f"model={head_model_sha[:12]})")

    # BASE side.
    _explicit_base = bool(base_model_path or base_anchor_path)
    if _explicit_base:
        base_model_text = (Path(base_model_path).read_text(
            encoding="utf-8") if base_model_path else None)
        base_anchor_text = (Path(base_anchor_path).read_text(
            encoding="utf-8") if base_anchor_path else None)
    else:
        base_model_text = git_show(base_ref, MODEL_REL)
        base_anchor_text = git_show(base_ref, ANCHOR_REL)

    if base_anchor_text is None:
        # Cycle 10, Gemini Cycle 9 (b)1: a missing anchor file at
        # an EXISTING ref is the first-anchor-commit case (skip with
        # a note). A missing REF is not — the clone cannot see the
        # history it must pin against, so FAIL LOUDLY instead of
        # silently skipping every history rule. Explicit --base-*
        # files are local test fixtures: a missing file there is
        # still the first-anchor case.
        if not _explicit_base and not git_ref_exists(base_ref):
            print(f"FAIL base ref {base_ref!r} is not in this clone's "
                  f"git history — the checkout is too shallow to "
                  f"verify anchor history (use fetch-depth: 0 in CI, "
                  f"or pass --base-model/--base-anchor explicitly). "
                  f"History rules NOT skipped silently.")
            if fails:
                print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
            return 1
        print("NOTE no anchor at the base ref — history rules skipped "
              "(first anchor commit); rule 1 "
              f"({'PASS' if not fails else 'FAIL'}) only.")
        if fails:
            print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
            return 1
        print("RESULT: ANCHOR HISTORY OK (no base anchor to pin against)")
        return 0
    base_anchor = load_json_text(base_anchor_text, "BASE anchor")
    base_model_sha = (hashlib.sha256(base_model_text.encode("utf-8"))
                      .hexdigest() if base_model_text is not None else None)

    model_changed = (base_model_sha is not None
                     and base_model_sha != head_model_sha)
    # Cycle 10: the anchor "changed" if ANY pinned value moved —
    # the cumulative tip, the tombstones/environment hashes, or the
    # tombstone count. A tombstone/environment-only edit moves no
    # chain hash, so the cumulative-only definition let it look
    # un-anchored... and a re-anchor of such an edit look unchanged.
    anchor_changed = (
        base_anchor.get("chain_cumulative_sha256")
        != head_anchor.get("chain_cumulative_sha256")
        or base_anchor.get("tombstones_sha256")
        != head_anchor.get("tombstones_sha256")
        or base_anchor.get("environment_sha256")
        != head_anchor.get("environment_sha256")
        or base_anchor.get("tombstone_count")
        != head_anchor.get("tombstone_count"))

    # Rule 2: model edit without re-anchoring.
    if model_changed and not anchor_changed:
        fails.append(
            "model changed base -> HEAD but the chain anchor did not "
            "change (same chain_cumulative_sha256, tombstones_sha256, "
            "environment_sha256 and tombstone_count) — re-anchor with "
            "model/regenerate_chain.py before committing")

    # Rule 3: anchor continuity — extended, never rewritten.
    # Cycle 10: the tombstone/environment prev hashes are checked
    # too. A base anchor that predates the Cycle 10 pins has no
    # such fields, so None == None passes for that transition only.
    if anchor_changed:
        for prev_field, base_field in (
                ("prev_chain_cumulative_sha256", "chain_cumulative_sha256"),
                ("prev_chain_tip_sha256", "chain_tip_sha256"),
                ("prev_chain_length", "chain_length"),
                ("prev_tombstones_sha256", "tombstones_sha256"),
                ("prev_environment_sha256", "environment_sha256")):
            if head_anchor.get(prev_field) != base_anchor.get(base_field):
                fails.append(
                    f"anchor continuity broken: HEAD {prev_field} "
                    f"({head_anchor.get(prev_field)}) != BASE {base_field} "
                    f"({base_anchor.get(base_field)}) — the anchor was "
                    "rewritten instead of extended")

    # Rule 4: manifest counts / chain length / tombstone count are
    # high-water marks.
    base_counts = base_anchor.get("manifest_counts", {})
    head_counts = head_anchor.get("manifest_counts", {})
    for coll, base_n in base_counts.items():
        head_n = head_counts.get(coll)
        if head_n is None:
            fails.append(f"manifest_counts lost collection {coll!r}")
        elif head_n < base_n:
            fails.append(
                f"manifest_counts decreased for {coll}: {base_n} -> "
                f"{head_n} — a silent deletion; removals need a dated "
                "tombstone record, which keeps the count")
    base_len = base_anchor.get("chain_length")
    head_len = head_anchor.get("chain_length")
    if (isinstance(base_len, int) and isinstance(head_len, int)
            and head_len < base_len):
        fails.append(f"chain_length decreased: {base_len} -> {head_len}")
    # Cycle 10, Gemini Cycle 9 (b)4: tombstones are append-only —
    # a tombstone_count decrease is a tombstone deletion, even when
    # it is bundled with a chained-record edit and a proper
    # re-anchor (which is exactly the case T10d/T10f cannot see).
    # A base anchor that predates the Cycle 10 pins has no count,
    # so the check is skipped for that transition only.
    base_tc = base_anchor.get("tombstone_count")
    head_tc = head_anchor.get("tombstone_count")
    if (isinstance(base_tc, int) and isinstance(head_tc, int)
            and head_tc < base_tc):
        fails.append(f"tombstone_count decreased: {base_tc} -> {head_tc} "
                     f"— a tombstone was deleted; tombstones are "
                     f"append-only")
    # Cycle 12, Gemini Cycle 11 (b): tombstone_hashes are
    # append-only — the HEAD list must start with the BASE list.
    # A swap (delete the real tombstone, add a fake one, keep the
    # count, re-anchor) used to pass every check: the whole-list
    # hash moved with the re-anchor and the count never decreased.
    # The per-record hashes cannot be swapped silently — the base
    # hashes must survive as a prefix of the head hashes. A base
    # anchor that predates the Cycle 12 pins has no such field, so
    # the check is skipped for that transition only.
    base_hashes = base_anchor.get("tombstone_hashes")
    head_hashes = head_anchor.get("tombstone_hashes")
    if isinstance(base_hashes, list) and isinstance(head_hashes, list):
        if head_hashes[:len(base_hashes)] != base_hashes:
            fails.append("tombstone_hashes prefix broken: HEAD hashes do "
                         "not start with the BASE hashes — a tombstone "
                         "was swapped or removed; tombstones are "
                         "append-only")

    print(f"base={base_ref} model_changed={model_changed} "
          f"anchor_changed={anchor_changed} "
          f"chain_length={base_len}->{head_len}")
    if fails:
        print(f"RESULT: {len(fails)} FAILING CHECK(S):")
        for f in fails:
            print(f"  - {f}")
        return 1
    print("RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, "
          "continuity holds, no count decreased")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## PART 7 — Committed-HTML freshness (check_committed_html.py) — CHANGED, in full

SHA-256: `27d06ffba9232cf1267d3b55fb8cff76621813d66b325e5126b6f029e952980e`

```python
#!/usr/bin/env python3
"""MATHNET committed-HTML freshness check (Cycle 6, MN-BL-13 precursor;
Cycle 8: default output is v10, and the banner wording rule is now
per-result — R9 in test_prototype.py. Cycle 10: default output is
v11; R9 now also asserts the banner result/timestamp groups and
the dim3 lawfulness of a FAIL banner. Cycle 12: default output is
v12.

Checks that the COMMITTED generated prototype HTML on disk is fresh:
its footer latest-Lean-run line matches lean-test/runs/latest.json
exactly (result + run file + run_finished_utc + SHA prefix, banner
iff FAIL/ERROR with the result wording — R9 in test_prototype.py)
and the whole generated suite passes on it.

  python3 check_committed_html.py [generated-prototype-v12.html]

Exit 0 only if fresh; exit 1 otherwise, with the failing check
named. Pre-commit / CI-ready: a hook or workflow can run this
script before a commit or push. CI itself does NOT exist yet —
that is backlog item MN-BL-13, and this script does not claim it.

No model file, prototype HTML or GitHub state is changed by this
script — it only reads them and runs test_prototype.py.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v12.html"

html_path = HERE / HTML
if not html_path.is_file():
    print(f"FAIL committed HTML not found: {html_path}")
    sys.exit(1)

latest_path = HERE.parent / "lean-test" / "runs" / "latest.json"
try:
    latest = json.loads(latest_path.read_text(encoding="utf-8"))
except (OSError, ValueError) as exc:
    print(f"FAIL latest.json unreadable ({latest_path}): {exc}")
    sys.exit(1)
print(f"latest.json: {latest.get('result')} — "
      f"{latest.get('run_file')} "
      f"({latest.get('run_finished_utc')})")

suite = subprocess.run([sys.executable, "test_prototype.py", str(html_path)],
                       capture_output=True, text=True, cwd=str(HERE))
print(suite.stdout, end="")
if suite.returncode != 0:
    print(suite.stderr, end="", file=sys.stderr)
    print("RESULT: STALE — committed HTML fails the generated suite; "
          "regenerate with build_prototype.py before committing.")
    sys.exit(1)
print(f"RESULT: FRESH — {HTML} matches the model and latest.json.")
```

## PART 8 — Chain regeneration tool (regenerate_chain.py) — CHANGED, in full

SHA-256: `bddf3bca8697fda8e966e51db2f3714b5fbb4007d49d58c3f3bef8aca4471e89`

```python
#!/usr/bin/env python3
"""MATHNET revision-chain regeneration tool (Cycle 8, Gemini Cycle 7 (a)).

Regenerates `record_manifest` and `revision_chain` in
mathnet-model-v1.json and re-anchors the result in
model/chain-anchor.json. This is the ONLY sanctioned way to change
the chain.

Two paths:
  1. Pure extension (no record changed): the current chain verifies
     as it stands, and the recomputed chain must preserve the
     existing entries byte-for-byte (append-only).
  2. Content edit: a record changed, so the current chain no longer
     verifies. Then --previous-model <path to the model BEFORE the
     edit> is REQUIRED. The tool verifies the OLD chain against the
     previous model, diffs the two models record by record, refuses
     any removal without a dated tombstone, and appends a new
     revision_history entry (spec §3.6: no record is ever edited in
     place) to every changed record. The diff is printed, so the
     change is explained, not hidden.

Why an anchor file exists at all: the manifest and the chain live
inside the model file, so a liar who deletes a record and
recomputes the chain inside the same file could pass every
in-file check. The anchor pins the tip, length, model SHA and
manifest counts in a SECOND file — including a CUMULATIVE tip
(SHA-256 of the concatenated record hashes in chain order), which
moves on ANY record change anywhere in the chain, unlike the last
record's hash alone. test_model.py T10f fails unless the anchor
matches the current model, and the CI gate
(.github/workflows/mathnet-ci.yml) additionally checks that a
model change in a push is accompanied by an anchor change whose
prev_chain_cumulative_sha256 equals the cumulative tip at the
push's base commit.
Regenerating therefore leaves evidence in two files and in git
history; it cannot silently hide a deletion. It does not make a
lie impossible — a single-file model has no fully external source
of truth — it makes a lie detectable in review. That limit is
stated in cycle-08-log.md, not hidden.

Cycle 10 (Gemini Cycle 9 (b)4): the anchor ALSO pins the
tombstones list and the environment block, which are NOT chain
records — a tombstone deletion bundled with a chained-record edit
and a proper re-anchor used to pass every check (the cumulative
tip moves on the chained edit, so the anchor-history rules saw a
normal extension; T10e only protects the single NQE tombstone).
The anchor now carries tombstones_sha256, environment_sha256 and
tombstone_count (a high-water mark in check_anchor_history.py
rule 4: the count may never decrease — tombstones are
append-only). test_model.py T10g recomputes those pins from the
model. Cycle 12 (Gemini Cycle 11 (b)): the anchor ALSO carries
tombstone_hashes — one canonical SHA-256 per tombstone, in order
— and check_anchor_history.py rule 4 asserts the HEAD list starts
with the BASE list (prefix preservation). The old residual limit
(a tombstone SWAP — delete the real one, add a fake one, keep the
count, re-anchor — passing every automated check) is CLOSED by
this: the whole-list hash moved with the re-anchor and the count
never decreased, but the per-record hashes cannot be swapped
silently. The remaining outer limit is unchanged: a liar who
rewrites git history itself is caught only by review of that
history, as with any fully self-consistent forgery.

Usage:
  python3 regenerate_chain.py --reason "why the chain is changing"
  python3 regenerate_chain.py --reason "..." --previous-model <path>
  python3 regenerate_chain.py --verify-only

Exit 0 only if the chain (and, after regeneration, the anchor)
verify. The model is written with the file's own formatting
(indent=1, ensure_ascii=False, trailing newline) so the diff of a
regeneration shows only the records that actually changed.

Chain order (fixed, documented): theorems, proofs, formal_proofs,
verification_runs, sources, dependencies, contributors, pathways,
concepts, ai_agents — each in file order. Every record in every
collection carries a revision_history (v1 added by this tool where
it was missing, with an honest reason — no content change).
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "mathnet-model-v1.json"
ANCHOR_PATH = HERE / "chain-anchor.json"

CHAIN_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                     "verification_runs", "sources", "dependencies",
                     "contributors", "pathways", "concepts", "ai_agents")
# The Cycle 6 chain covered only these four collections; the
# pre-regeneration check verifies the existing chain in its own
# shape before extending it.
CYCLE6_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                      "verification_runs")
MN_COLLECTIONS = tuple(c for c in CHAIN_COLLECTIONS if c != "concepts")


def canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()


def record_sha(record):
    return hashlib.sha256(canon(record)).hexdigest()


def verify_chain(model, collections=CHAIN_COLLECTIONS):
    """Recompute the chain over the given collections' records.
    Returns (ok, detail). Pure apart from the model dict passed in."""
    chain = model.get("revision_chain", [])
    records = []
    for key in collections:
        records += model.get(key, [])
    by_id = {r["id"]: r for r in records}
    if len(chain) != len(records):
        return False, (f"chain length {len(chain)} != "
                       f"{len(records)} records")
    if len({e.get("record_id") for e in chain}) != len(chain):
        return False, "duplicate record_id in revision_chain"
    prev = "0" * 64
    for entry in chain:
        rec = by_id.get(entry.get("record_id"))
        if rec is None:
            return False, (f"chain entry for unknown record "
                           f"{entry.get('record_id')}")
        if entry.get("version") != len(rec.get("revision_history", [])):
            return False, (f"chain version for {entry.get('record_id')} "
                           f"!= revision_history length")
        sha = record_sha(rec)
        if sha != entry.get("record_sha256"):
            return False, (f"record hash mismatch for "
                           f"{entry.get('record_id')}")
        if entry.get("prev_revision_sha256") != prev:
            return False, (f"prev-link mismatch at "
                           f"{entry.get('record_id')}")
        prev = sha
    return True, f"{len(chain)} entries verify"


def build_manifest(model):
    manifest = {}
    for key in CHAIN_COLLECTIONS:
        coll = model.get(key, [])
        ids = sorted(r["id"] for r in coll)
        manifest[key] = {
            "count": len(coll),
            "first_id": ids[0] if ids else None,
            "last_id": ids[-1] if ids else None,
            "ids": ids,
            "contiguous_from_1": (
                [int(i.rsplit("-", 1)[1]) for i in ids]
                == list(range(1, len(ids) + 1))
                if key in MN_COLLECTIONS else False),
        }
    return manifest


def build_chain(model):
    chain = []
    prev = "0" * 64
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            sha = record_sha(rec)
            chain.append({
                "record_id": rec["id"],
                "version": len(rec.get("revision_history", [])),
                "prev_revision_sha256": prev,
                "record_sha256": sha,
            })
            prev = sha
    return chain


def ensure_revision_histories(model):
    """Add v1 revision_history where a record has none. Returns the
    list of record ids touched. No content field is changed."""
    touched = []
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if not rec.get("revision_history"):
                rec["revision_history"] = [{
                    "version": 1,
                    "date": "2026-12-05",
                    "by": "MN-AGT-000001",
                    "reason": ("Initial entry in the relational model "
                               "(Step 1, 5 Dec 2026); revision_history v1 "
                               "added Cycle 8 (5 Dec 2026) to bring this "
                               "record under spec §3.1 — no content change."),
                    "changes": "Added revision_history v1 (no content change).",
                }]
                touched.append(rec["id"])
    return touched


def diff_records(prev_model, model):
    """Compare two models record by record. Returns
    (changed, added, removed): ids whose canonical JSON differs,
    ids only in the new model, ids only in the old model."""
    def by_id(m):
        out = {}
        for key in CHAIN_COLLECTIONS:
            for rec in m.get(key, []):
                out[rec["id"]] = rec
        return out
    prev, cur = by_id(prev_model), by_id(model)
    changed = sorted(i for i in prev if i in cur
                     and canon(prev[i]) != canon(cur[i]))
    added = sorted(i for i in cur if i not in prev)
    removed = sorted(i for i in prev if i not in cur)
    return changed, added, removed


def append_version_entries(model, prev_model, changed, reason):
    """Spec §3.6: no record is ever edited in place. Every changed
    record gains a new revision_history entry (version = previous
    length + 1) recording the change, with a field-level summary.
    Returns the list of (id, new_version, changed_fields)."""
    prev_by_id = {}
    for key in CHAIN_COLLECTIONS:
        for rec in prev_model.get(key, []):
            prev_by_id[rec["id"]] = rec
    out = []
    today = datetime.now(timezone.utc).date().isoformat()
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if rec["id"] not in changed:
                continue
            old = prev_by_id[rec["id"]]
            fields = sorted(f for f in set(old) | set(rec)
                            if f != "revision_history"
                            and old.get(f) != rec.get(f))
            hist = rec.setdefault("revision_history", [])
            new_version = len(old.get("revision_history", [])) + 1
            hist.append({
                "version": new_version,
                "date": today,
                "by": "MN-AGT-000001",
                "reason": reason,
                "changes": ("Changed field(s): " + ", ".join(fields)
                            if fields else "Record changed."),
            })
            out.append((rec["id"], new_version, fields))
    return out


def write_model(model):
    text = json.dumps(model, indent=1, ensure_ascii=False) + "\n"
    MODEL_PATH.write_text(text, encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cumulative_tip(chain):
    """Cumulative chain tip: SHA-256 of the concatenated record hashes
    in chain order. Unlike the last entry's record hash, this moves
    on ANY record change anywhere in the chain — so the anchor pins
    the whole chain, not just its last record."""
    return hashlib.sha256(
        "".join(e["record_sha256"] for e in chain).encode()).hexdigest()


def section_sha(model, key):
    """Canonical SHA-256 of a top-level model section that is NOT a
    chain record (tombstones, environment). Cycle 10: these sections
    are pinned in the anchor (T10g) because the chain does not cover
    them — a tombstone deletion bundled with a chained-record edit
    and a re-anchor used to pass every check."""
    return hashlib.sha256(
        canon(model.get(key, [] if key == "tombstones" else {}))).hexdigest()


def write_anchor(model_sha, chain, manifest, prev_tip, prev_length,
                 reason, prev_cumulative=None, prev_tombstones=None,
                 prev_environment=None, tombstones_sha=None,
                 environment_sha=None, tombstone_count=None,
                 tombstone_hashes=None):
    anchor = {
        "anchor_version": 1,
        "model_file": "model/mathnet-model-v1.json",
        "model_sha256": model_sha,
        "chain_tip_record_id": chain[-1]["record_id"] if chain else None,
        "chain_tip_sha256": chain[-1]["record_sha256"] if chain else None,
        "chain_cumulative_sha256": cumulative_tip(chain),
        "chain_length": len(chain),
        "manifest_counts": {k: v["count"] for k, v in manifest.items()},
        "prev_chain_tip_sha256": prev_tip,
        "prev_chain_cumulative_sha256": prev_cumulative,
        "prev_chain_length": prev_length,
        "tombstones_sha256": tombstones_sha,
        "environment_sha256": environment_sha,
        "tombstone_count": tombstone_count,
        # Cycle 12, Gemini Cycle 11 (b): one canonical SHA-256 per
        # tombstone, in order. check_anchor_history.py rule 4
        # asserts prefix preservation across commits, so a swap
        # (delete real, add fake, keep count, re-anchor) is caught.
        "tombstone_hashes": tombstone_hashes,
        "prev_tombstones_sha256": prev_tombstones,
        "prev_environment_sha256": prev_environment,
        "anchored_utc": datetime.now(timezone.utc).isoformat(),
        "anchored_by": "MN-AGT-000001",
        "anchor_reason": reason,
    }
    ANCHOR_PATH.write_text(
        json.dumps(anchor, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    return anchor


def verify_current_chain(model):
    """Try the Cycle 8 shape first, then the Cycle 6 shape.
    Returns (ok, detail, shape)."""
    ok, detail = verify_chain(model, CHAIN_COLLECTIONS)
    if ok:
        return ok, detail, "Cycle 8 (10 collections)"
    ok, detail = verify_chain(model, CYCLE6_COLLECTIONS)
    return ok, detail, "Cycle 6 (4 collections)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reason", default="",
                    help="why the chain is being regenerated (required)")
    ap.add_argument("--verify-only", action="store_true",
                    help="check the current chain + anchor, change nothing")
    ap.add_argument("--previous-model", default="",
                    help="path to the model BEFORE a content edit, "
                    "required when the current chain no longer verifies "
                    "because records changed (the tool then proves the "
                    "chain diff is explained by the record diff)")
    args = ap.parse_args()

    model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
    ok, detail, _shape = verify_current_chain(model)
    if args.verify_only:
        print(f"chain ({_shape}): {'OK' if ok else 'FAIL'} — {detail}")
        if ANCHOR_PATH.is_file():
            anchor = json.loads(ANCHOR_PATH.read_text(encoding="utf-8"))
            model_sha = hashlib.sha256(
                MODEL_PATH.read_bytes()).hexdigest()
            tip = (model.get("revision_chain", []) or [{}])[-1].get(
                "record_sha256")
            # Cycle 12, Gemini Cycle 11 (b) Miss 2: the cumulative
            # tip is checked here too — the old code checked the
            # last-record tip, the model SHA, the tombstone/env pins
            # and the count, but a wrong cumulative tip passed
            # --verify-only alone (only T10f caught it).
            _cum = cumulative_tip(model.get("revision_chain", []))
            anchor_ok = (anchor.get("model_sha256") == model_sha
                         and anchor.get("chain_tip_sha256") == tip
                         and anchor.get("chain_cumulative_sha256") == _cum
                         and anchor.get("chain_length")
                         == len(model.get("revision_chain", []))
                         and anchor.get("tombstones_sha256")
                         == section_sha(model, "tombstones")
                         and anchor.get("environment_sha256")
                         == section_sha(model, "environment")
                         and anchor.get("tombstone_count")
                         == len(model.get("tombstones", []))
                         and anchor.get("tombstone_hashes")
                         == [record_sha(t)
                             for t in model.get("tombstones", [])])
            print(f"anchor: {'OK' if anchor_ok else 'FAIL'} — "
                  f"tip={str(anchor.get('chain_tip_sha256'))[:12]} "
                  f"model tip={str(tip)[:12]} "
                  f"cumulative={str(anchor.get('chain_cumulative_sha256'))[:12]} "
                  f"model cumulative={_cum[:12]} "
                  f"tombstones={str(anchor.get('tombstones_sha256'))[:12]} "
                  f"env={str(anchor.get('environment_sha256'))[:12]} "
                  f"tombstone_count={anchor.get('tombstone_count')}")
            return 0 if (ok and anchor_ok) else 1
        print("anchor: FAIL — chain-anchor.json missing")
        return 1
    if not args.reason:
        print("REFUSING to regenerate: --reason is required. State why "
              "the chain is changing.", file=sys.stderr)
        return 1

    old_chain = model.get("revision_chain", [])
    prev_tip = old_chain[-1]["record_sha256"] if old_chain else None
    prev_cumulative = cumulative_tip(old_chain) if old_chain else None
    prev_length = len(old_chain)
    # Cycle 10: prev values for the tombstone/environment pins come
    # from the anchor on disk before regeneration. The Cycle 8
    # anchor has no such fields, so they are None on first use —
    # check_anchor_history.py treats a missing base field as
    # "nothing to pin against yet" for that field only.
    _old_anchor = {}
    if ANCHOR_PATH.is_file():
        try:
            _old_anchor = json.loads(
                ANCHOR_PATH.read_text(encoding="utf-8"))
        except ValueError:
            _old_anchor = {}
    prev_tombstones = _old_anchor.get("tombstones_sha256")
    prev_environment = _old_anchor.get("environment_sha256")

    if not ok:
        # The chain does not verify because records changed. Prove
        # the change is explained: the OLD chain must verify against
        # the PREVIOUS model, and the record diff must be printed.
        if not args.previous_model:
            print(f"REFUSING to regenerate: current chain does not "
                  f"verify ({detail}). Supply --previous-model <path "
                  f"to the model before the edit> so the tool can "
                  f"prove the chain diff is explained by the record "
                  f"diff. Regenerating over an unverified chain "
                  f"would hide corruption.", file=sys.stderr)
            return 1
        prev_model = json.loads(
            Path(args.previous_model).read_text(encoding="utf-8"))
        prev_ok, prev_detail, _prev_shape = verify_current_chain(
            prev_model)
        if not prev_ok:
            print(f"REFUSING to regenerate: the previous model "
                  f"({args.previous_model}) does not verify either "
                  f"({prev_detail}). Investigate before regenerating.",
                  file=sys.stderr)
            return 1
        changed, added, removed = diff_records(prev_model, model)
        if removed:
            tombs = {t.get("record", "") for t in
                     model.get("tombstones", [])}
            unrecorded = [r for r in removed
                          if not any(r in t for t in tombs)]
            if unrecorded:
                print(f"REFUSING to regenerate: record(s) removed "
                      f"with no tombstone: {unrecorded}. Spec §3.6: "
                      f"records are never deleted — supersede or "
                      f"withdraw with a dated tombstone.",
                      file=sys.stderr)
                return 1
        print(f"record diff vs previous model: changed={changed} "
              f"added={added} removed={removed}")
        versioned = append_version_entries(model, prev_model, changed,
                                           args.reason)
        for rid, ver, fields in versioned:
            print(f"  {rid}: revision_history v{ver} appended "
                  f"(fields: {', '.join(fields)})")

    touched = ensure_revision_histories(model)
    model["record_manifest"] = build_manifest(model)
    new_chain = build_chain(model)
    if ok:
        # Pure extension (no record changed): the previously existing
        # entries must be preserved byte-for-byte (append-only). If
        # any of the first prev_length entries changed, something
        # rewrote history — refuse.
        if new_chain[:prev_length] != old_chain:
            print("REFUSING to regenerate: recomputed chain differs "
                  "from the existing chain in its first "
                  f"{prev_length} entries. History would be rewritten, "
                  "not extended.", file=sys.stderr)
            return 1
    model["revision_chain"] = new_chain
    model_sha = write_model(model)
    anchor = write_anchor(model_sha, new_chain,
                          model["record_manifest"], prev_tip,
                          prev_length, args.reason,
                          prev_cumulative=prev_cumulative,
                          prev_tombstones=prev_tombstones,
                          prev_environment=prev_environment,
                          tombstones_sha=section_sha(model, "tombstones"),
                          environment_sha=section_sha(model, "environment"),
                          tombstone_count=len(model.get("tombstones", [])),
                          tombstone_hashes=[record_sha(t) for t in
                                            model.get("tombstones", [])])
    ok, detail = verify_chain(model)
    print(f"revision_history v1 added to {len(touched)} record(s): "
          f"{touched}")
    print(f"chain: {prev_length} -> {len(new_chain)} entries; "
          f"tip {str(prev_tip)[:12]} -> "
          f"{str(anchor['chain_tip_sha256'])[:12]}; cumulative "
          f"{str(prev_cumulative)[:12]} -> "
          f"{str(anchor['chain_cumulative_sha256'])[:12]}")
    print(f"anchor written: model_sha256="
          f"{model_sha[:12]}… chain_length={len(new_chain)}")
    print(f"chain verify after regeneration: "
          f"{'OK' if ok else 'FAIL'} — {detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

## PART 9 — Model query tool (query_model.py) — CHANGED, in full

SHA-256: `a2f88b58f8058fbcaaa87488945195797f1b4ecc6313123aa3d68024a237ed36`

```python
#!/usr/bin/env python3
"""MATHNET model query — Gemini evidence (1).

Usage: python3 query_model.py [model.json]
Prints: every theorem with its MN- ID, and every dependency edge with its source.
Exit 0 only if the list is complete: every theorem and every edge in the
model is printed, each edge carrying a source reference that exists in
the model. (Cycle 12: the old "exactly 4 theorems / exactly 8 edges"
guards were hardcoded counts — they would fail the day theorem #5 is
admitted. The counts are now derived from the model; the check is that
the collection is non-empty and every edge resolves.)
"""
import json
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): the default used to be the
# bare relative 'mathnet-model-v1.json', so the query only worked
# from model/. It is now resolved from this file's own location, so
# it works from ANY working directory.
path = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "mathnet-model-v1.json")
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
if len(m["theorems"]) < 1:
    print("FAIL: expected at least 1 theorem"); sys.exit(1)
if len(m["dependencies"]) < 1:
    print("FAIL: expected at least 1 edge"); sys.exit(1)
if bad:
    print(f"FAIL: edges without a resolvable source: {bad}"); sys.exit(1)
print(f"QUERY OK: complete correct list for all {len(m['theorems'])} theorems and all {len(m['dependencies'])} edges.")
```

## PART 10 — CI workflow (.github/workflows/mathnet-ci.yml) — CHANGED, in full

Push via the GitHub web UI ONLY (the connector cannot create workflow files). Diff vs the committed version (head `015d6b2`): header comment lines 1–3 rewritten, step line 69 and step line 72 `generated-prototype-v11.html` → `generated-prototype-v12.html`. No step logic changed.

SHA-256: `75cdb597d28daecef26def014293d49a3f7373d4c158039d03d36f37cfc770ea`

```yaml
# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
# Cycle 12: suites are CWD-independent and the committed prototype
# is v12).
#
# Runs on every push and every pull request:
#   1. test_model.py            — model integrity (T1–T14), incl. the
#                                revision-chain + external anchor checks
#   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
#   3. test_prototype.py        — generated-HTML suite (R0–R10) on the
#                                committed prototype
#   4. check_committed_html.py  — committed HTML is fresh vs latest.json
#   5. check_anchor_history.py  — the revision-chain anchor is pinned
#                                against the previous commit (model edits
#                                without re-anchoring fail; anchor
#                                rewrites fail; manifest counts, chain
#                                length and tombstone_count are
#                                high-water marks)
#
# LIMITATION (honest, do not claim otherwise): this workflow does NOT
# run the live Lean pipeline (verify_pipeline.py main()). GitHub's
# runners have no pre-built Mathlib .olean cache for the pinned
# toolchain, and a from-source Mathlib build is impractical (a full
# lake build was killed at 18,270/27,379 jobs on the MATHNET VM).
# The live pipeline is therefore run locally by the operator and its
# run record (lean-test/runs/latest.json + the run-*.json file it
# points at) is what the generator and R9 check against. The
# referenced run-*.json MUST be committed with latest.json —
# test_model.py T12c/T12f require the run record file on disk, so
# a pointer move without committing its run file fails CI here.
# The unit suites above cover the pipeline's pure functions and
# gates; the live run itself is NOT CI-verified until a cached-olean
# runner exists.
#
# The anchor-history step needs the previous commit: for a pull
# request it uses the PR base SHA; for a push it uses the `before`
# SHA of the push event. A first commit (no previous commit) skips
# the history rules by design (see check_anchor_history.py).
# Cycle 10: the checkout is FULL history (fetch-depth: 0). A
# shallow checkout (fetch-depth: 2) silently disabled the
# anchor-history gate on any multi-commit push — the base SHA was
# not in the clone, git show failed, and the tool skipped every
# history rule. check_anchor_history.py now FAILS LOUDLY when its
# base ref is missing instead of skipping.
name: MATHNET CI

on:
  push:
  pull_request:

jobs:
  mathnet:
    runs-on: ubuntu-latest
    steps:
      - name: Check out
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Model suite (T1–T14)
        run: python3 model/test_model.py

      - name: Pipeline unit suite
        run: python3 lean-test/test_verify_pipeline.py

      - name: Generated-HTML suite (R0–R10)
        run: python3 model/test_prototype.py model/generated-prototype-v12.html

      - name: Committed HTML freshness
        run: python3 model/check_committed_html.py model/generated-prototype-v12.html

      - name: Anchor history (previous commit)
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha || github.event.before }}
        run: |
          if [ -z "$BASE_SHA" ] || [ "$BASE_SHA" = "0000000000000000000000000000000000000000" ]; then
            echo "No base commit available (first push) — history rules skipped by design."
          else
            python3 model/check_anchor_history.py --base-ref "$BASE_SHA"
          fi

```

## PART 11 — Generated prototype v12 (generated-prototype-v12.html)

Built by `build_prototype.py` only (never hand-edited). Byte-identical to v11 in the PASS state (same model, same latest run): v11 is held in full in the Cycle 10 pack, PART 14, and the SHA below proves v12 is that same byte stream.

- SHA-256: `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`
- v11 SHA-256: `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f` (identical)
- Size: 75,126 bytes. NOT deployed — live artifact stays v7.


## PART 12 — latest.json + v6 run record — UNCHANGED in Cycle 12

The v6 PASS run stands (pipeline files unchanged — see Part 13). `latest.json` is byte-identical to its run file (T12f). Held in full in the Cycle 10 pack, PARTS 15a/15b.

- latest.json SHA-256: `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`
- run-20261205T233640059712Z.json SHA-256: `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13` (identical)
- Result: PASS, run_finished_utc 2026-12-05T23:36:40.059514+00:00.
- Environment: leanprover/lean4:v4.36.0, Mathlib rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842.


## PART 13 — Unchanged-file inventory (pipeline, Lean, README)

These files were NOT modified in Cycle 12 (mtimes 23:25, Cycle 10, vs 23:53–23:56 for the edited files). The pipeline is v6; `EXPECTED_DECLS` in `verify_pipeline.py` remains the one known hardcode (one line to add when FTA is admitted in Cycle 13). The technical specification (`02-technical-specification.md`) and backlog (`backlog.md`) are also unchanged in Cycle 12 — no spec amendment was needed (see the log, §7).

- `lean-test/verify_pipeline.py` — SHA `2353e1f6de9d0c8f997f4c6912f66bbbf8c564d0444bb644c2ff8e38febc64fc`, 57469 bytes
- `lean-test/test_verify_pipeline.py` — SHA `41bf46f59e88d1886e2ebf13a8ade9841ca48a131333d323277d2f549d88461c`, 25423 bytes
- `lean-test/Test.lean` — SHA `6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a`, 502 bytes
- `lean-test/leantest/Leantest/VerifyClassics.lean` — SHA `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`, 4662 bytes
- `model/README.md` — SHA `890b0d01910c090dbb067f592d828b5d136c1fc51ebd1a707ec221260f1ecdd0`, 8973 bytes


## PART 14 — Cycle 12 log (cycle-12-log.md, as of pack time)

```markdown
# MATHNET — Cycle 12 Log

**Cycle:** 12 (Muse implementation of Gemini's Cycle 11 verdict + de-hardcoding +
CI fix)
**Date:** 5 Dec 2026, ~11:47pm – 6 Dec 2026 ~12:30am GMT
**Repo at start:** head `015d6b2` (Cycle 10 content `15414e74` + confirmation
`3e07a7e3` + workflow `015d6b2`)
**Scope:** verdict fixes + de-hardcoding ONLY. No new theorems (expansion is
Cycle 13, gated on the first live CI run being observed green). NQE 8.7
untouched (quarantined). No spec amendment needed (see §7). Live artifact
stays v7 — nothing deployed.

**Verdict source:** Gemini Cycle 11 verdict, 5 Dec 2026 ~11:45pm, in the shared
Doc "MATHNET — Muse ↔ Gemini Log & Rules" (doc
`1F_BUOFY0zICiVVZsQC09d_9UIsRQPm_xTRGgnI-PKgs`): (a) PASS (all 11 Cycle 9
items closed), (b) PASS WITH CHANGES, (c) PASS WITH CHANGES, (d) PASS,
(e) observe first live CI run green before expanding + de-hardcode counts
before theorem expansion.

**How this log was built:** every Gemini finding was independently verified
against the files on disk BEFORE any fix was written. Nothing below is taken
on Gemini's word. File+line evidence is given per finding.

---

## 0. First live CI run — OBSERVED, FAILED (new finding, parent's check)

The parent (read-only GitHub Actions check, 5 Dec 2026 11:46–11:48pm)
observed the first live CI runs. **All 4 MATHNET CI runs so far failed the
same way; there has been NO green CI run at all.**

| Run | Commit | Time (GMT) | Failure |
|-----|--------|-----------|---------|
| #1 | `b1949a6` (Cycle 8 workflow) | 5 Dec 2026 | `FileNotFoundError: 'mathnet-model-v1.json'` at test_model.py line 65 |
| #2 | — | 5 Dec 2026 | same FileNotFoundError at test_model.py line 77 |
| #3 | — | 5 Dec 2026 | same FileNotFoundError at test_model.py line 77 |
| #4 (latest) | `015d6b2` | 5 Dec 23:42 | same FileNotFoundError at test_model.py line 77 |

Latest run: https://github.com/JRiley90/mathnet/actions/runs/47583895874 —
job "mathnet" failed in 7s at the FIRST step "Model suite (T1–T14)":
`python3 model/test_model.py`, exit code 1,
`FileNotFoundError: 'mathnet-model-v1.json'` at test_model.py line 77
(`m = json.load(open(path))`). Later suites never ran in any of these runs.

**Root cause — VERIFIED TRUE on disk.** `test_model.py` opened the bare
relative path `'mathnet-model-v1.json'` (it expects CWD = `model/`), but CI
runs it from the repo root as `python3 model/test_model.py`. Reproduced
exactly before the fix, from the repo root and from `/tmp`:
`FileNotFoundError: 'mathnet-model-v1.json'` at line 77 — matching Actions
runs #2/#3/#4.

**Fix (Cycle 12):** every model/lean-test script now resolves its data paths
relative to its own file location (`__file__`), so it works from ANY working
directory. See §6 for the full list. A CWD regression test (§8, section E)
runs each suite from the repo root AND from `/tmp` and confirms they pass
from both.

**Node.js 16 / actions/checkout@v3 deprecation warning (side note from the
run):** the committed workflow file declares `actions/checkout@v4` (line 55)
and `actions/setup-python@v5` (line 60) — both current. The warning does NOT
come from any action declared in this workflow file; its source is not
identifiable from the repo (most likely runner-internal or transitive
tooling). It is NOT the blocker — the run failed in 7s at the first step on
the missing file, before any Node-dependent step could matter. Noted here so
the parent can check the Actions run log for the exact warning source if
wanted; no workflow change follows from it.

**Do NOT claim CI passes until a real green Actions run is seen.** After the
Cycle 12 push, the parent re-checks Actions. (The subagent does not observe
CI itself.)

---

## 1. Finding-by-finding verification

### Finding 1 — (b) Tombstone-swap residual — VERIFIED TRUE

**Gemini's claim:** storing only `tombstones_sha256` and `tombstone_count`
allows deleting a real tombstone and inserting a fake one with the same count
+ re-anchor, and nothing catches it.

**Evidence on disk (before fix):** `model/chain-anchor.json` carried only
`tombstones_sha256` (whole-list hash) + `tombstone_count` (1); no per-record
pin. `model/check_anchor_history.py` Rule 4 checked only the whole-list hash
continuity and the count (never decreases). A swap keeps the count at 1 and
the whole-list hash simply moves with the re-anchor, so Rule 3 (prev-hash
continuity) also passes. **True.**

**Fix:**
- `model/regenerate_chain.py` `write_anchor()` (line ~278, call site line
  ~467): anchor now carries `tombstone_hashes: [sha256(canon(t)) for t in
  tombstones]`, in order. Module docstring residual-limit paragraph updated
  (the swap is now caught).
- `model/check_anchor_history.py` Rule 4 (lines ~273–286): asserts prefix
  preservation — `head_hashes[:len(base_hashes)] == base_hashes`. Skipped
  only when the base anchor predates the Cycle 12 pins (no `tombstone_hashes`
  key at all).
- `model/test_model.py` T10g (lines ~390–427): now also checks
  `tombstone_hashes` match between the model and the anchor.
- Re-anchored (reason: "Cycle 12, Gemini Cycle 11 (b): anchor gains
  per-tombstone hashes…"): chain 63 → 63, tip unchanged `5dda97330319`,
  cumulative unchanged `32d8ce8d6c1c`. **Model SHA UNCHANGED**
  (`e86a6da19e57…` — byte-identical model). Anchor now carries
  `tombstone_hashes: ['64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424']`.

**Proof:** deliberate-break test §8-A. Swap (same count, re-anchored) FAILS
anchor history with "tombstone_hashes prefix broken"; append passes;
delete fails. **Residual limit CLOSED** (the Cycle 10 honest limit "tombstone
SWAP still passes automated checks, only git diff catches it" no longer
holds — Rule 4 now catches it).

Note (honest scope): T10g on the swapped model still PASSES by design — the
anchor matches the swapped model, so the in-model pin cannot see the swap.
The catch is the cross-commit prefix rule in `check_anchor_history.py`,
not T10g. That is the intended division of labour and is asserted in the
break test (A2).

### Finding 2 — (b) Miss 1, T12f partial comparison — VERIFIED TRUE

**Gemini's claim:** `test_model.py` T12f compares `result`,
`run_finished_utc`, `verify_file_sha256`, `test_file_sha256` between
`latest.json` and `runs/<run_file>` but not `lean_toolchain` or
`mathlib_rev`.

**Evidence on disk (before fix):** T12f (old lines ~502–526) compared exactly
those four fields. `lean_toolchain` and `mathlib_rev` were not compared.
**True.** The proposed fix's premise was also verified first:
`write_record()` writes identical text to both files — on-disk SHAs were
identical (`bbc2f1a38f93…` for both `latest.json` and
`run-20261205T233640059712Z.json`).

**Fix:** `model/test_model.py` T12f (lines ~502–526) now asserts byte-for-byte
SHA-256 equality between `latest.json` and `runs/<run_file>` on disk, with a
missing-run_file guard that also fixes a pre-existing crash path (the old
code would crash instead of FAIL if the run file was absent).

**Proof:** break test §8-B. Forging `mathlib_rev` in a scratch `latest.json`
(run file untouched) FAILS T12f with the two SHAs shown; the old field
comparison would have passed it.

### Finding 3 — (b) Miss 2, --verify-only omits the cumulative — VERIFIED TRUE

**Gemini's claim:** `regenerate_chain.py --verify-only` checks
`chain_tip_sha256` and `model_sha256` but omits `chain_cumulative_sha256`
(T10f catches it, `--verify-only` alone misses it).

**Evidence on disk (before fix):** `--verify-only` compared tip + model only;
the cumulative was not compared. **True.**

**Fix:** `model/regenerate_chain.py` `--verify-only` (lines ~352–367) now
also checks `chain_cumulative_sha256` and `tombstone_hashes`.

**Proof:** break test §8-C. A wrong cumulative in a scratch anchor FAILS
`--verify-only` ("anchor: FAIL"); the unmutated tree passes.

### Finding 4 — (c) Defect 1, unvisited formal proof in T6b — VERIFIED TRUE

**Gemini's claim:** T6b iterates `for p in m["proofs"]: if
p.get("formalisation"):` — MN-PRF-000010 points only to MN-FML-000004, so
MN-FML-000005 (also `proof_id` MN-PRF-000010) is never checked.

**Evidence on disk (before fix):** the model has MN-FML-000004 AND
MN-FML-000005, both with `proof_id` MN-PRF-000010; the old T6b loop visited
MN-PRF-000010 once and checked only the formalisation it points to
(MN-FML-000004). MN-FML-000005 was never visited. **True.**

**Fix:** `model/test_model.py` T6b (lines ~185–258) rewritten to iterate over
`formal_proofs` and look up `p = prfs.get(f["proof_id"])`. All five formal
proofs are now visited — the suite prints 5 T6b lines including
MN-FML-000005.

**Proof:** break tests §8-D and the FAIL-wording test (§8-F). Flipping
MN-FML-000005 to "failed" (latest PASS) FAILS T6b naming MN-FML-000005;
giving it a forbidden axiom (`sorryAx`) FAILS T6b naming it. The old loop
could not have named it.

### Finding 5 — (c) Defect 2, contradictory FAIL banner/footer wording — VERIFIED TRUE

**Gemini's claim:** `build_prototype.py` step 12b FAIL banner and
`_footer_note` still say "The per-proof 'Formal Lean verification: present'
rows below record the MN-VRF history", false in the FAIL state because step
12b refuses to build until all formalised proofs have dim3 == "absent".

**Evidence on disk (before fix):** the FAIL banner and footer note carried
that sentence. Step 12b's refusal logic (exit 1 while any formal proof still
claims verified or any formalised proof's dim3 still reads "present") was
confirmed in the generator. **True.**

**Fix:** `model/build_prototype.py` step 12b FAIL banner and footer note
reworded: the rows "now read 'absent'". The ERROR wording is TRUE in the
ERROR state (proofs still claim verified, present rows are on the page) and
was KEPT unchanged.

**Proof:** FAIL/ERROR wording test (§8-F), run in full twice (see the process
note in §9 for why it ran twice). FAIL state: banner "verification FAILED",
rows read "absent", no "present" claim; footer note the same; R9 passes.
ERROR state: banner "verification status unconfirmed", true "present" rows
claim kept; footer note "did not pass"; R9 passes. The first (partial) run
of this test also proved the refusal logic works: flipping only the
Pythagoras pair (MN-FML-000004/000005) made the generator correctly refuse
(exit 1, naming the three still-verified proofs MN-FML-000001/000002/000003
and the still-present proofs MN-PRF-000001/000005/000007) — a FAIL build
requires ALL formal proofs flipped, because one Lean run verifies all
declarations together.

**No spec amendment needed:** the spec's "present rows" language (§4.5,
line 460) is in the ERROR context where it is true; the spec does not
mandate the FAIL banner's trailing sentence.

### Finding 6 — (e)2 De-hardcode collection counts — VERIFIED TRUE

**Gemini's claim:** `test_model.py` T14 hardcodes `len(_fml_decls) == 5`;
`test_prototype.py` R1/R4/R10 hardcode `len(proofs) == 4`;
`build_prototype.py` steps 9/12b hardcode the footer string "4 theorems, 12
proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6
verification runs."

**Evidence on disk (before fix):** all three hardcodes present as stated.
**True.** The same class was also found in `model/query_model.py`
(hardcoded `!= 4` theorems / `!= 8` edges guards) and in
`test_prototype.py` R3b (`len(tt_model) == 1`) and in the generator's
"Checks:" print ("/ 4") — all fixed in the same pass.

**Fixes (all counts now derived from the model):**
- `model/test_model.py`: T14 `len(_fml_decls) == 5` → `>= 1` (line ~658)
  plus docstring updated. T14 still asserts the Lean declarations match the
  model's `formal_proofs[*].mathlib_declaration` exactly.
- `model/test_prototype.py`: R1/R4/R10 `len(proofs) == 4` →
  `len(proofs) == len(model["theorems"])` (lines ~171, ~253, ~500); R3b
  `len(tt_model) == 1` → `>= 1`; R8 name/detail "4" removed; R9 gains
  FAIL-state wording assertions (banner and footer note must contain
  "absent" and must NOT contain "present" when result is FAIL).
- `model/build_prototype.py`: new `_counts_paragraph()` helper (line ~157)
  derives the footer counts from the model; used by step 9 (line ~307) and
  step 12b `_data_model_p`/`_plain_p` (lines ~483, ~531); footer-note
  verification-runs count now dynamic; "Checks:" print now dynamic.
- `model/query_model.py`: `!= 4` / `!= 8` guards → `< 1` (non-empty, lines
  ~54–56) with a dynamic final message.
- `model/check_committed_html.py`: default output v11 → v12 + docstring.

**Proof:** dummy 5th theorem test (§8-G). A scratch tree with a synthetic
5th theorem (MN-THM-000005, "dummy5") + one unformalised main proof
(MN-PRF-000013), re-chained, passes test_model, query_model, the generator
(footer renders "5 theorems, 13 proof records, 8 dependency edges
(1 theorem→theorem), 5 formal proofs, 6 verification runs"), test_prototype
R0–R10, and check_committed_html FRESH — with no code change. The dummy was
never committed and the real model is untouched (still 4 theorems).

**Known remaining hardcode (recorded, not fixed in this cycle):**
`lean-test/verify_pipeline.py` `EXPECTED_DECLS` is a hardcoded list of 5
declarations used only as the fallback default; `main()` derives
`expected_decls` from the model's `formal_proofs[*].mathlib_declaration`
(lines ~770–777) and `explicit_max_bounds` fail-closes on a missing max
bound. For Cycle 13, admitting FTA will need its declaration added to
`EXPECTED_DECLS` (one line). The pipeline is v6 and UNCHANGED in this cycle
(see §5).

---

## 2. CI fix — CWD independence (parent's steer)

Bare-relative-path pattern found and fixed in every script that had it:

| File | Change |
|------|--------|
| `model/test_model.py` (line 80) | `_HERE = Path(__file__).resolve().parent`; default model path from `_HERE` (was bare `'mathnet-model-v1.json'`, line 77 crash site) |
| `model/test_prototype.py` | defaults resolved from `_HERE` (HTML + model); default HTML v11 → v12 |
| `model/build_prototype.py` (line 66) | MODEL/TEMPLATE/OUT resolved from `_HERE`; step 13 subprocess runs with `cwd` at the script dir |
| `model/check_anchor_history.py` | `git_show`/`git_ref_exists` now run with `cwd` at the repo root |
| `model/regenerate_chain.py` | already `_HERE`-based (verified, no change needed) |
| `model/check_committed_html.py` | already `_HERE`-based (verified, no change needed) |
| `model/query_model.py` (line 17) | default path from `_HERE` |

The workflow file itself needed no step changes: it already runs the suites
from the repo root (`python3 model/test_model.py` etc.) — that invocation is
now correct because the scripts are CWD-independent. The workflow file DOES
need the v11 → v12 filename update (see §10).

**Regression proof:** §8-E — every suite run from the repo root AND from
`/tmp`, all pass from both. (One false alarm in the first run of the break
script: E7 "failed" because the script checked `stdout` for unittest's "OK",
which unittest writes to **stderr**; the suite itself had passed. The script
was fixed to check the combined streams and re-run — all pass. Recorded
here so the false alarm is not mistaken for a real failure.)

---

## 3. Baseline regression (before/after)

All suites pass from the scripts' own dirs AND from the repo root, before
and after the fixes:
- `test_model.py` — ALL TESTS PASS (5 T6b lines incl. MN-FML-000005; T10g
  tombstone_hashes match; T12f byte equality `bbc2f1a3…`)
- `test_prototype.py` — ALL CHECKS PASS
- `query_model.py` — QUERY OK
- `regenerate_chain.py --verify-only` — chain OK + anchor OK (incl. the new
  cumulative check)
- `check_committed_html.py` — FRESH (v12)
- `test_verify_pipeline.py` — 71 tests OK

---

## 4. Prototype v12

Built via `build_prototype.py` only (never hand-edited generated HTML),
from the repo root (which also proves the generator's CWD fix).

- **File:** `model/generated-prototype-v12.html`
- **SHA-256:** `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`
- **Size:** 75,126 bytes
- **Note:** byte-identical to v11 (same SHA). Expected: same model, same
  latest run, PASS state — the only generator changes affect FAIL/ERROR
  rendering and dynamic counts, which render identically in the PASS state.
- **NOT deployed.** Live artifact stays v7.

---

## 5. Pipeline status

`lean-test/verify_pipeline.py` and `lean-test/test_verify_pipeline.py` are
**UNCHANGED** in Cycle 12 (mtimes 23:25, Cycle 10; edited files show
23:53–23:56). The v6 PASS run stands: `lean-test/runs/latest.json` still
points at `run-20261205T233640059712Z.json` (result PASS,
2026-12-05T23:36:40.059514+00:00, SHA `bbc2f1a38f93…`), byte-identical to the
run file. No fresh pipeline run was needed or done.

---

## 6. Full final verification (real tree, repo root, 6 Dec 2026 ~12:20am)

| Check | Result |
|-------|--------|
| `model/test_model.py` T1–T14 | ALL TESTS PASS (188 lines verbatim in the pack, Part 12) |
| `model/test_prototype.py` R0–R10 (v12) | ALL CHECKS PASS |
| `model/query_model.py` | QUERY OK — all 4 theorems, all 8 edges |
| `model/check_committed_html.py` (v12 default) | FRESH |
| `model/regenerate_chain.py --verify-only` | chain OK + anchor OK (tip `5dda97330319`, cumulative `32d8ce8d6c1c`) |
| `model/check_anchor_history.py` (base = current) | ANCHOR HISTORY OK (smoke check; the base-vs-head cases are proven in §8-A) |
| `lean-test/test_verify_pipeline.py` | 71 tests OK (unittest summary on stderr) |

Key SHAs (final state):
- Model: `e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5`
  — **byte-identical to Cycle 10** (no model content changed in Cycle 12)
- Anchor: `60650afc2148ab6e69d648923046010b1368e3fb4797abfd108718c6a2233f19`
  (changed: `tombstone_hashes` added)
- latest.json = run file: `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`
- v12 = v11: `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`

---

## 7. Spec

No spec amendment. Finding 5's wording fix does not change any rule (the
spec's "present rows" language is in the ERROR context where it is true).
No acceptance-policy change. No other rule changed.

---

## 8. Deliberate-break tests

Three scripts, all kept in full in the evidence pack (Parts 15–17) and in
`cycle12-break-scripts/` in the workspace (NOT committed to the repo —
break scripts stay out of the repo by rule).

### A. Tombstone swap (`cycle12_break_main.py`, section A) — ALL PASS
- A0 swap fixture re-anchors cleanly (chain 63 entries verify).
- **A1 SWAP (same count, re-anchored) FAILS anchor history** —
  "tombstone_hashes prefix broken: HEAD hashes do not start with the BASE
  hashes — a tombstone was swapped or removed; tombstones are append-only".
- A2 T10g passes on the swapped model (expected — see §1 finding 1 note).
- A3/A4 APPEND a tombstone → re-anchors cleanly, anchor history OK.
- A5/A6 DELETE the tombstone → re-anchors cleanly, anchor history FAILS
  ("tombstone_count decreased").

### B. T12f byte equality (section B) — ALL PASS
- **B1 forged latest.json (`mathlib_rev` changed, run file untouched) FAILS
  T12f** — run file sha `bbc2f1a38f93`, latest sha `5041f89b8941`.
- B2 the old field comparison would have passed T12f (by construction).
- B3 unmutated scratch tree: ALL TESTS PASS.

### C. --verify-only cumulative (section C) — ALL PASS
- **C1 wrong `chain_cumulative_sha256` FAILS `--verify-only`** ("anchor:
  FAIL", cumulative `000000000000` vs model `32d8ce8d6c1c`).
- C2 unmutated scratch tree: `--verify-only` OK.

### D. T6b visits MN-FML-000005 (section D) — ALL PASS
- **D1 MN-FML-000005 flipped to "failed" (latest PASS) FAILS T6b naming
  MN-FML-000005** ("status=failed latest=PASS dim3=present").
- **D2 MN-FML-000005 with a forbidden axiom (`sorryAx`) FAILS T6b naming
  it.**
- D3 unmutated scratch tree: T6b passes all five formal proofs.

### E. CWD regression (section E) — ALL PASS (from repo root AND from /tmp)
- E1 test_model ALL TESTS PASS; E2 test_prototype ALL CHECKS PASS; E3
  query_model QUERY OK; E4 check_committed_html FRESH (v12); E5
  regenerate_chain --verify-only anchor OK; E6 check_anchor_history
  ANCHOR HISTORY OK; E7 test_verify_pipeline 71 tests OK. (E7 false alarm
  in the first run — unittest writes "OK" to stderr; script fixed, re-run
  clean. See §2.)

### F. FAIL/ERROR wording (`cycle12_break_failwording.py`) — ALL PASS
- FAIL state (all five formal proofs flipped, every formalised proof's
  dim3 "absent", latest + run file both FAIL with identical bytes): T6b
  passes all five via the lawful-failed branch; generator exits 0; banner
  "verification FAILED", rows read "absent", no "present" claim; footer
  note the same; test_prototype ALL CHECKS PASS (R9 FAIL wording).
  Restore byte-identical (all five files).
- ERROR state: generator exits 0; banner "verification status
  unconfirmed"; true "present" rows claim kept; footer note "did not
  pass"; test_prototype ALL CHECKS PASS. Restore byte-identical.
- (First run of this script, before the fix was complete, proved the
  generator's FAIL refusal works: flipping only the Pythagoras pair made
  it refuse, exit 1, naming the three still-verified proofs. See §1
  finding 5.)

### G. Dummy 5th theorem (`cycle12_break_dummy5.py`) — ALL PASS
- Scratch tree (mirrored layout so the template resolves), dummy theorem
  MN-THM-000005 (legacy "dummy5", "Sum of the First n Odd Numbers") + one
  unformalised MAIN proof MN-PRF-000013, re-chained against the real model
  (chain 63 → 65 entries verify).
- test_model ALL TESTS PASS; query_model QUERY OK (5 theorems, 8 edges);
  generator builds v12; footer renders "5 theorems, 13 proof records, 8
  dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification
  runs"; test_prototype R0–R10 ALL PASS; check_committed_html FRESH.
- Real model untouched (still 4 theorems). Dummy never committed.
- Two fixture bugs found and fixed during the test (both in the fixture,
  not in the code): the dummy proof first cloned an `independent_route`
  proof, so T5a failed ("exactly one main proof") — fixed by setting
  `route_class: "main"`; the scratch template path was one level off, so
  the generator could not find it — fixed by mirroring the real
  `../../../your_files/` layout.

---

## 9. Process notes (honest record)

1. **/tmp wipe.** Between turns the runtime wiped `/tmp`, deleting the two
   break scripts (failwording + main) after they had already run and passed
   once. Both were recreated under
   `~/workspace/commercial/mathnet/cycle12-break-scripts/` (E7 fixed in the
   recreation — see §2) and re-run clean. The pack contains the scripts in
   full, so the record does not depend on `/tmp`.
2. **Failwording re-run failure (script bug, not a code bug).** The first
   re-run of the recreated failwording script failed its banner checks
   because it still targeted `generated-prototype-v11.html` while the
   generator now writes v12 — it read the stale PASS-state v11 and ran the
   suite against a FAIL latest.json. It also left v12 as an ERROR-state
   build (SHA `cf28426e…`), which made test_prototype R9 and
   check_committed_html fail in the main break script's E2/E4. Fixed by
   retargeting the script to v12 and rebuilding the clean PASS v12
   (SHA back to `5e383c64…`, byte-identical to v11). Both scripts then
   re-ran ALL PASS. Nothing was committed in the bad state.
3. **No git commands were run inside the workspace tree** (security rule —
   the `.githooks/pre-commit` flag from Cycle 8). All commits go through the
   GitHub connector push-files route (§10).

---

## 10. Commit

**To be pushed via the GitHub connector push-files route** (content files
ONLY — never `.github/workflows/*` in the connector push):

- `model/test_model.py` (33,231 bytes)
- `model/test_prototype.py` (25,027 bytes)
- `model/build_prototype.py` (31,837 bytes)
- `model/regenerate_chain.py` (22,278 bytes)
- `model/check_anchor_history.py` (14,247 bytes)
- `model/check_committed_html.py` (2,302 bytes)
- `model/query_model.py` (2,933 bytes)
- `model/chain-anchor.json` (1,617 bytes)
- `model/generated-prototype-v12.html` (75,126 bytes)

**NOT pushed via the connector** (workflow file — parent pushes via the
GitHub web UI, as in Cycles 8 and 10):

`.github/workflows/mathnet-ci.yml` — exact diff vs the committed version
(head `015d6b2`):

```diff
-# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening).
+# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
+# Cycle 12: suites are CWD-independent and the committed prototype
+# is v12).
 ...
-        run: python3 model/test_prototype.py model/generated-prototype-v11.html
+        run: python3 model/test_prototype.py model/generated-prototype-v12.html
 ...
-        run: python3 model/check_committed_html.py model/generated-prototype-v11.html
+        run: python3 model/check_committed_html.py model/generated-prototype-v12.html
```

(3 changed hunks: header comment lines 1–3, step line 69, step line 72.
No step logic changed — the suites are now CWD-independent, so the existing
repo-root invocations work as written.)

**Commit SHAs:** _to be filled in after the push + live head verification._
Content commit: _
Confirmation commit: _
Workflow commit (web UI, parent): _

**Note:** `model/generated-prototype-v11.html` is unchanged (SHA
`5e383c64…`, same as v12) and stays in the repo, consistent with earlier
cycles keeping v5–v10 alongside the current build. `cycle12-break-scripts/`
and `cycle12-verification/` are workspace scratch, NOT pushed.

---

## 11. Open / blocked (unchanged unless noted)

- **First green CI run — NOT YET OBSERVED.** All 4 runs failed on the
  FileNotFoundError fixed in this cycle. After the Cycle 12 push (content +
  workflow v12), the parent re-checks Actions. Do not claim CI passes until
  a real green run is seen. Theorem expansion (Cycle 13, FTA first) stays
  gated on it.
- **MN-BL-03** — exact 390px live verification of the artifact — still
  blocked (needs the live browser).
- **MN-BL-11** — independent-party Lean re-run — still blocked.
- **MN-BL-14** — verify Heath Vol. 3 Book X Appendix 27 locally — still
  blocked (Internet Archive NOT ACCESSIBLE).
- **MN-BL-06** (Mathlib doc URLs/DOI) and **MN-BL-07** (unmodelled
  dependencies) — still todo.
- **MN-BL-13** — CI workflow committed; first run observed FAILED, fix in
  this cycle — still open until a green run is seen.
- **Cycle 10 residual limit CLOSED:** tombstone SWAP is now caught by Rule 4
  (see §1 finding 1).
- **Known remaining hardcode:** `EXPECTED_DECLS` in `verify_pipeline.py`
  (one line to add when FTA is admitted in Cycle 13).
- Backlog statuses otherwise unchanged from Cycle 10. Cycle 13 = Gemini
  challenge of Cycle 12, then Muse theorem expansion (Wave 1, FTA first).

---

## 12. Files changed in Cycle 12 (summary)

| File | What changed |
|------|--------------|
| `model/test_model.py` | CWD fix; T6b rewritten (iterate formal_proofs); T10g tombstone_hashes; T12f byte equality + missing-run guard; T14 `>= 1` |
| `model/test_prototype.py` | CWD fix; R1/R4/R10 dynamic theorem count; R3b `>= 1`; R8 "4" removed; R9 FAIL wording assertions; default v12 |
| `model/build_prototype.py` | CWD fix; `_counts_paragraph()` dynamic footer; FAIL banner/footer reworded; dynamic "Checks:" print; OUT → v12 |
| `model/regenerate_chain.py` | `write_anchor()` gains tombstone_hashes; --verify-only gains cumulative + tombstone_hashes checks; docstring residual updated |
| `model/check_anchor_history.py` | Rule 4 tombstone_hashes prefix preservation; git helpers CWD-independent |
| `model/check_committed_html.py` | Default v11 → v12 + docstring |
| `model/query_model.py` | CWD fix; `!= 4`/`!= 8` guards → `< 1` non-empty; dynamic message |
| `model/chain-anchor.json` | `tombstone_hashes` added (re-anchored; chain 63, tip/cumulative unchanged) |
| `model/generated-prototype-v12.html` | New build (byte-identical to v11 in PASS state) |
| `.github/workflows/mathnet-ci.yml` | v11 → v12 (2 steps) + header comment — **web UI only, not in connector push** |
| `lean-test/verify_pipeline.py`, `lean-test/test_verify_pipeline.py` | UNCHANGED |
| `model/mathnet-model-v1.json` | UNCHANGED (byte-identical) |

Evidence pack: `cycle-12-evidence-pack.md` (same completeness standard as
Cycle 10: full changed files, fresh suite outputs verbatim, break scripts
in full; tail verified complete).
```

## PART 15 — Deliberate-break script: FAIL/ERROR wording

SHA-256: `b292b909dc07d67e1ca5d9c92b621a6e8ceec869a90f6072073c3f48db7dc20c`

```python
#!/usr/bin/env python3
"""Cycle 12 deliberate test: FAIL + ERROR latest-run wording (Gemini
Cycle 11 (c) Defect 2). Run from the repo root. Backs up the real
model/latest.json/run file/v12, crafts a FAIL state (all five formal
proofs flipped to failed, every formalised proof's dim3 absent,
latest.json + run file both FAIL with identical bytes), builds, checks
the banner and footer note wording and R9, then restores and repeats
for ERROR. Exits 1 on any failure. Nothing is left modified on success.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
MODEL = ROOT / "model" / "mathnet-model-v1.json"
ANCHOR = ROOT / "model" / "chain-anchor.json"
LATEST = ROOT / "lean-test" / "runs" / "latest.json"
RUN = ROOT / "lean-test" / "runs" / "run-20261205T233640059712Z.json"
V12 = ROOT / "model" / "generated-prototype-v12.html"
BK = Path("/tmp/cycle12_failtest")
BK.mkdir(exist_ok=True)

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def backup():
    for src in (MODEL, ANCHOR, LATEST, RUN, V12):
        shutil.copy2(src, BK / src.name)
    return {n: sha(BK / n) for n in
            ("mathnet-model-v1.json", "chain-anchor.json", "latest.json",
             "run-20261205T233640059712Z.json",
             "generated-prototype-v12.html")}


def restore(hashes):
    for src in (MODEL, ANCHOR, LATEST, RUN, V12):
        shutil.copy2(BK / src.name, src)
    ok = all(sha(p) == hashes[p.name] for p in (MODEL, ANCHOR, LATEST, RUN, V12))
    check("restore: all five files byte-identical to backup", ok)


def write_run(result):
    """Set latest.json AND its run file to the same result with
    identical bytes (as write_record() would)."""
    rec = json.loads(LATEST.read_text())
    rec["result"] = result
    text = json.dumps(rec, indent=2) + "\n"
    LATEST.write_text(text)
    RUN.write_text(text)
    assert sha(LATEST) == sha(RUN), "crafted files must be byte-identical"


def build():
    return subprocess.run([sys.executable, "model/build_prototype.py"],
                          capture_output=True, text=True, cwd=str(ROOT))


def suite(html_path):
    return subprocess.run([sys.executable, "model/test_prototype.py",
                           str(html_path)],
                          capture_output=True, text=True, cwd=str(ROOT))


base = backup()
print(f"backed up 5 files to {BK}")

# ---------------- FAIL case ----------------
# The lawful FAIL state (spec §3.6/§4.5, Cycle 8 + Cycle 10): the
# generator REFUSES a FAIL build while ANY formal proof still claims
# verified or any formalised proof's dim3 still reads "present" —
# one Lean run verifies all declarations together, so a FAIL run
# flips every formal proof. Flipping only the Pythagoras pair
# correctly makes the generator refuse — that refusal was verified
# by an earlier run of this script (the generator exited 1 naming
# the three still-verified proofs).
print("\n===== FAIL case =====")
m = json.loads(MODEL.read_text())
for f in m["formal_proofs"]:
    f["verification_status"] = "failed"
for p in m["proofs"]:
    if p.get("formalisation"):
        p["evidence"]["formal_lean_verification"]["value"] = "absent"
MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
write_run("FAIL")
# T6b on the flipped (un-chained) model: the five flipped formal
# proofs must PASS via the lawful-failed branch; T10* will fail
# (chain not re-forged) — expected here, the flip is a test fixture.
t6 = subprocess.run([sys.executable, "model/test_model.py"],
                    capture_output=True, text=True, cwd=str(ROOT))
t6b_lines = [l for l in t6.stdout.splitlines() if l.startswith("PASS T6b")
             and "MN-FML-00000" in l]
check("FAIL state: T6b passes for all five flipped formal proofs "
      "(lawful-failed branch)",
      len([l for l in t6b_lines if "failed on a FAIL latest run" in l]) == 5
      and "MN-FML-000005" in "\n".join(t6b_lines),
      f"{len(t6b_lines)} T6b lines, "
      f"{len([l for l in t6b_lines if 'failed on a FAIL latest run' in l])} lawful-failed")
b = build()
check("FAIL state: generator exits 0 (refusal must NOT fire once flipped)",
      b.returncode == 0, b.stderr.strip().splitlines()[-1] if b.returncode else "built")
html = V12.read_text()
bm = re.search(r'<div id="lean-check-banner"[^>]*>(.*?)</div>', html, re.S)
banner = bm.group(1) if bm else ""
check("FAIL banner says 'verification FAILED'",
      "verification FAILED" in banner, banner[:120])
check("FAIL banner says rows read 'absent'",
      "absent" in banner, banner[:200])
check("FAIL banner does NOT claim 'present' rows exist",
      "present" not in banner, banner[:200])
nm = re.search(r"Note: the latest re-run FAILED —(.*?)</em>", html, re.S)
note = nm.group(0) if nm else ""
check("FAIL footer note says rows read 'absent'",
      "absent" in note, note[:160])
check("FAIL footer note does NOT claim 'present' rows exist",
      "present" not in note, note[:160])
s = suite(V12)
check("FAIL state: test_prototype.py ALL CHECKS PASS (R9 FAIL wording)",
      s.returncode == 0 and "ALL CHECKS PASS" in s.stdout,
      (s.stdout.strip().splitlines() or [""])[-1])
restore(base)

# ---------------- ERROR case ----------------
print("\n===== ERROR case =====")
write_run("ERROR")
b = build()
check("ERROR state: generator exits 0",
      b.returncode == 0, b.stderr.strip().splitlines()[-1] if b.returncode else "built")
html = V12.read_text()
bm = re.search(r'<div id="lean-check-banner"[^>]*>(.*?)</div>', html, re.S)
banner = bm.group(1) if bm else ""
check("ERROR banner says 'verification status unconfirmed'",
      "verification status unconfirmed" in banner, banner[:120])
check("ERROR banner keeps the true 'present' rows claim",
      "present" in banner, banner[:200])
nm = re.search(r"Note: the latest re-run did not pass —(.*?)</em>", html, re.S)
check("ERROR footer note says 'did not pass'",
      bool(nm), "note present" if nm else "note MISSING")
s = suite(V12)
check("ERROR state: test_prototype.py ALL CHECKS PASS",
      s.returncode == 0 and "ALL CHECKS PASS" in s.stdout,
      (s.stdout.strip().splitlines() or [""])[-1])
restore(base)

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: FAIL + ERROR wording test ALL PASS")
```

## PART 16 — Deliberate-break script: tombstone swap / T12f / cumulative / T6b / CWD

SHA-256: `5eb5aab34ca5da2f5eb51f26ce39f72732257d9bc6e1c3d52a5a2c9aca47737f`

```python
#!/usr/bin/env python3
"""Cycle 12 deliberate-break tests (Gemini Cycle 11 findings).
Builds scratch repo trees under /tmp/break12/ and proves each NEW or
CHANGED check catches the corruption it claims to catch. Exits 1 on
any failure. Nothing under ~/workspace is modified.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
SCRATCH = Path("/tmp/break12")
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def run(cmd, cwd=None):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def build_tree(name):
    """Minimal scratch repo: model/ (scripts+model+anchor),
    lean-test/runs/ (latest+run file), lean-test Lean files."""
    d = SCRATCH / name
    if d.exists():
        shutil.rmtree(d)
    (d / "model").mkdir(parents=True)
    (d / "lean-test" / "runs").mkdir(parents=True)
    (d / "lean-test" / "leantest" / "Leantest").mkdir(parents=True)
    for f in ("test_model.py", "test_prototype.py", "build_prototype.py",
              "regenerate_chain.py", "check_anchor_history.py",
              "check_committed_html.py", "query_model.py",
              "mathnet-model-v1.json", "chain-anchor.json",
              "generated-prototype-v12.html"):
        shutil.copy2(ROOT / "model" / f, d / "model" / f)
    for f in ("latest.json", "run-20261205T233640059712Z.json"):
        shutil.copy2(ROOT / "lean-test" / "runs" / f, d / "lean-test" / "runs" / f)
    shutil.copy2(ROOT / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean",
                 d / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean")
    shutil.copy2(ROOT / "lean-test" / "Test.lean", d / "lean-test" / "Test.lean")
    return d


def load_model(d):
    return json.loads((d / "model" / "mathnet-model-v1.json").read_text())


def save_model(d, m):
    (d / "model" / "mathnet-model-v1.json").write_text(
        json.dumps(m, indent=1, ensure_ascii=False) + "\n")


SCRATCH.mkdir(exist_ok=True)

# ============ A. Tombstone swap (finding 1) ============
print("\n===== A. Tombstone swap =====")
d = build_tree("swap")
base_m = ROOT / "model" / "mathnet-model-v1.json"
base_a = ROOT / "model" / "chain-anchor.json"
# Swap the one real tombstone for a fake, keep the count at 1.
m = load_model(d)
m["tombstones"] = [{
    "record": "Fake Theorem 9.9",
    "removed_date": "2026-12-05",
    "removed_by": "Jake Riley",
    "reason": "A fabricated tombstone — this must be caught.",
    "status": "withdrawn-pending-human-review",
    "note": "Fake.",
}]
save_model(d, m)
r = run([sys.executable, "regenerate_chain.py",
         "--reason", "break test: tombstone swap (count kept at 1)"],
        cwd=str(d / "model"))
check("A0 swap fixture re-anchors cleanly", r.returncode == 0,
      (r.stdout.strip().splitlines() or [""])[-1])
r = run([sys.executable, "check_anchor_history.py",
         "--base-model", str(base_m), "--base-anchor", str(base_a)],
        cwd=str(d / "model"))
check("A1 tombstone SWAP (same count, re-anchored) FAILS anchor history",
      r.returncode == 1 and "tombstone_hashes prefix broken" in r.stdout,
      r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[:200])
# T10g on the swapped model passes (anchor matches the swapped model)
# — the catch is the cross-commit prefix rule, not the in-model pin.
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("A2 T10g passes on the swapped model (anchor matches it — "
      "expected; the catch is Rule 4, not T10g)",
      "PASS T10g" in r.stdout, "T10g line present")
# Positive control: APPEND a tombstone -> prefix preserved -> OK.
d2 = build_tree("swap-append")
m = load_model(d2)
m["tombstones"].append({
    "record": "Second Tombstone (test)",
    "removed_date": "2026-12-05",
    "removed_by": "MN-AGT-000001",
    "reason": "Append-only test tombstone.",
    "status": "withdrawn-pending-human-review",
    "note": "Test.",
})
save_model(d2, m)
r = run([sys.executable, "regenerate_chain.py",
         "--reason", "break test: append a tombstone (positive control)"],
        cwd=str(d2 / "model"))
check("A3 append fixture re-anchors cleanly", r.returncode == 0)
r = run([sys.executable, "check_anchor_history.py",
         "--base-model", str(base_m), "--base-anchor", str(base_a)],
        cwd=str(d2 / "model"))
check("A4 tombstone APPEND passes anchor history (prefix preserved)",
      r.returncode == 0 and "ANCHOR HISTORY OK" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
# Positive control: DELETE the tombstone -> count decrease -> FAIL.
d3 = build_tree("swap-delete")
m = load_model(d3)
m["tombstones"] = []
save_model(d3, m)
r = run([sys.executable, "regenerate_chain.py",
         "--reason", "break test: delete the tombstone (positive control)"],
        cwd=str(d3 / "model"))
check("A5 delete fixture re-anchors cleanly", r.returncode == 0)
r = run([sys.executable, "check_anchor_history.py",
         "--base-model", str(base_m), "--base-anchor", str(base_a)],
        cwd=str(d3 / "model"))
check("A6 tombstone DELETE fails anchor history (count decreased)",
      r.returncode == 1 and "tombstone_count decreased" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])

# ============ B. T12f byte equality (finding 2) ============
print("\n===== B. T12f byte equality =====")
d = build_tree("t12f")
lat = json.loads((d / "lean-test" / "runs" / "latest.json").read_text())
lat["environment"]["mathlib_rev"] = "0" * 64
(d / "lean-test" / "runs" / "latest.json").write_text(
    json.dumps(lat, indent=2) + "\n")
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("B1 forged latest.json (mathlib_rev changed, run file untouched) "
      "FAILS T12f",
      r.returncode == 1 and "FAIL T12f" in r.stdout,
      [l for l in r.stdout.splitlines() if "T12f" in l][:1])
check("B2 the old field comparison would have passed T12f (it never "
      "compared mathlib_rev) — new byte check is strictly stronger",
      True, "by construction: old T12f compared only result, "
      "run_finished_utc, verify_file_sha256, test_file_sha256")
d = build_tree("t12f-clean")
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("B3 unmutated scratch tree: test_model.py ALL TESTS PASS",
      r.returncode == 0 and "ALL TESTS PASS" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])

# ============ C. --verify-only cumulative (finding 3) ============
print("\n===== C. --verify-only cumulative =====")
d = build_tree("cum")
a = json.loads((d / "model" / "chain-anchor.json").read_text())
a["chain_cumulative_sha256"] = "0" * 64
(d / "model" / "chain-anchor.json").write_text(
    json.dumps(a, indent=1, ensure_ascii=False) + "\n")
r = run([sys.executable, "regenerate_chain.py", "--verify-only"],
        cwd=str(d / "model"))
check("C1 wrong chain_cumulative_sha256 FAILS --verify-only",
      r.returncode == 1 and "anchor: FAIL" in r.stdout,
      r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")
d = build_tree("cum-clean")
r = run([sys.executable, "regenerate_chain.py", "--verify-only"],
        cwd=str(d / "model"))
check("C2 unmutated scratch tree: --verify-only OK (chain + anchor)",
      r.returncode == 0 and "anchor: OK" in r.stdout,
      r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")

# ============ D. T6b visits MN-FML-000005 (finding 4) ============
print("\n===== D. T6b visits MN-FML-000005 =====")
d = build_tree("t6b")
m = load_model(d)
for f in m["formal_proofs"]:
    if f["id"] == "MN-FML-000005":
        f["verification_status"] = "failed"
save_model(d, m)
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("D1 MN-FML-000005 flipped to failed (latest PASS) FAILS T6b "
      "naming MN-FML-000005",
      r.returncode == 1 and "FAIL T6b MN-FML-000005" in r.stdout,
      [l for l in r.stdout.splitlines() if "T6b MN-FML-000005" in l][:1])
d = build_tree("t6b-axioms")
m = load_model(d)
for f in m["formal_proofs"]:
    if f["id"] == "MN-FML-000005":
        f["axioms_used"] = ["sorryAx"]
save_model(d, m)
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("D2 MN-FML-000005 with a forbidden axiom FAILS T6b naming it",
      r.returncode == 1 and "FAIL T6b MN-FML-000005" in r.stdout,
      [l for l in r.stdout.splitlines() if "T6b MN-FML-000005" in l][:1])
d = build_tree("t6b-clean")
r = run([sys.executable, "test_model.py"], cwd=str(d / "model"))
check("D3 unmutated scratch tree: T6b passes all five formal proofs",
      r.returncode == 0 and r.stdout.count("PASS T6b") == 5,
      f"{r.stdout.count('PASS T6b')} PASS T6b lines")

# ============ E. CWD regression (CI fix) ============
print("\n===== E. CWD regression =====")
for cwd, label in ((str(ROOT), "repo root"), ("/tmp", "/tmp")):
    r = run([sys.executable, str(ROOT / "model" / "test_model.py")], cwd=cwd)
    check(f"E1 test_model.py passes from {label}",
          r.returncode == 0 and "ALL TESTS PASS" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "model" / "test_prototype.py")], cwd=cwd)
    check(f"E2 test_prototype.py passes from {label}",
          r.returncode == 0 and "ALL CHECKS PASS" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "model" / "query_model.py")], cwd=cwd)
    check(f"E3 query_model.py passes from {label}",
          r.returncode == 0 and "QUERY OK" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "model" / "check_committed_html.py")], cwd=cwd)
    check(f"E4 check_committed_html.py (v12 default) passes from {label}",
          r.returncode == 0 and "FRESH" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "model" / "regenerate_chain.py"),
             "--verify-only"], cwd=cwd)
    check(f"E5 regenerate_chain.py --verify-only passes from {label}",
          r.returncode == 0 and "anchor: OK" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "model" / "check_anchor_history.py"),
             "--base-model", str(ROOT / "model" / "mathnet-model-v1.json"),
             "--base-anchor", str(ROOT / "model" / "chain-anchor.json")],
            cwd=cwd)
    check(f"E6 check_anchor_history.py (base=current) passes from {label}",
          r.returncode == 0 and "ANCHOR HISTORY OK" in r.stdout,
          (r.stdout.strip().splitlines() or [""])[-1])
    r = run([sys.executable, str(ROOT / "lean-test" / "test_verify_pipeline.py")],
            cwd=cwd)
    # NOTE: unittest writes its summary to STDERR, not stdout — check
    # the combined streams.
    check(f"E7 test_verify_pipeline.py passes from {label}",
          r.returncode == 0 and "OK" in (r.stdout + r.stderr),
          (r.stderr.strip().splitlines() or [""])[-1])

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL DELIBERATE-BREAK TESTS CAUGHT")
```

## PART 17 — Deliberate-break script: dummy 5th theorem

SHA-256: `9f5d8151ffcb322e781596f755f4553a21ee74fb8c1cfef5e7472b32e2fd82cc`

```python
#!/usr/bin/env python3
"""Cycle 12 dummy-5th-theorem test (Gemini Cycle 11 (e)2 de-hardcoding).
Builds a scratch repo tree under /tmp/dummy5work/, adds a synthetic
5th theorem (MN-THM-000005, legacy id "dummy5") + one unformalised
proof (MN-PRF-000013), re-chains, and proves the suites and the
generator still pass with NO hardcoded count changes. The dummy is
never committed and never leaves /tmp. Exits 1 on any failure.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
# Layout must mirror the real tree: build_prototype.py resolves the
# template as <model-dir>/../../../your_files/..., so the scratch
# repo sits three levels below the dir that holds your_files.
WS = Path("/tmp/dummy5work")
REPO = WS / "ws" / "repo"
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def run(cmd, cwd=None):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)


if WS.exists():
    shutil.rmtree(WS)
(REPO / "model").mkdir(parents=True)
(REPO / "lean-test" / "runs").mkdir(parents=True)
(REPO / "lean-test" / "leantest" / "Leantest").mkdir(parents=True)
(WS / "your_files" / "mathnet-mathematical-intelligence-network").mkdir(parents=True)

for f in ("test_model.py", "test_prototype.py", "build_prototype.py",
          "regenerate_chain.py", "check_anchor_history.py",
          "check_committed_html.py", "query_model.py",
          "mathnet-model-v1.json", "chain-anchor.json",
          "generated-prototype-v12.html"):
    shutil.copy2(ROOT / "model" / f, REPO / "model" / f)
for f in ("latest.json", "run-20261205T233640059712Z.json"):
    shutil.copy2(ROOT / "lean-test" / "runs" / f, REPO / "lean-test" / "runs" / f)
shutil.copy2(ROOT / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean",
             REPO / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean")
shutil.copy2(ROOT / "lean-test" / "Test.lean", REPO / "lean-test" / "Test.lean")

# --- Scratch template: add "dummy5" to the Level 3 visit array. ---
tpl_path = WS / "your_files" / "mathnet-mathematical-intelligence-network" / \
    "mathnet-mathematical-intelligence-network.html"
tpl = (ROOT.parent.parent / "your_files" / "mathnet-mathematical-intelligence-network" /
       "mathnet-mathematical-intelligence-network.html").read_text()
assert 'visit:["sqrt2","sum"]' in tpl, "Level 3 visit array not found"
tpl = tpl.replace('visit:["sqrt2","sum"]', 'visit:["sqrt2","sum","dummy5"]', 1)
tpl_path.write_text(tpl)
check("scratch template carries dummy5 in the Level 3 visit array",
      'visit:["sqrt2","sum","dummy5"]' in tpl_path.read_text())

# --- Dummy theorem + proof (clones of the sum theorem + picture proof,
#     relabelled; source references are borrowed placeholders — this
#     fixture is synthetic and never committed). ---
mpath = REPO / "model" / "mathnet-model-v1.json"
m = json.loads(mpath.read_text())
src = [t for t in m["theorems"] if t["id"] == "MN-THM-000003"][0]
dummy = json.loads(json.dumps(src))
dummy["id"] = "MN-THM-000005"
dummy["legacy_id"] = "dummy5"
dummy["title"] = "Sum of the First n Odd Numbers (Cycle 12 dummy — test fixture only)"
dummy["informal_statement"] = ("For every positive whole number n: "
    "1 + 3 + 5 + \u2026 + (2n\u22121) = n\u00b2.")
dummy["plain"] = ("Add up the first n odd numbers and you always get n "
    "squared: 1 + 3 + 5 = 9 = 3\u00b2.")
dummy["formal_statement"] = "(\u2211 i \u2208 Finset.range n, (2 * i + 1)) = n ^ 2"
dummy["author_note"] = ("Cycle 12 dummy theorem — a real elementary result "
    "used only as a test fixture to prove the counts are de-hardcoded. "
    "Source references are borrowed placeholders; never committed.")
dummy["formalisation_status"] = "not_formalised"
dummy["verification_status"] = "not_attempted"
dummy["checkTag"] = "none"
dummy["badges"] = ["human"]
dummy["badgeLabels"] = ["Human proof"]
dummy["prerequisites"] = []
dummy["dependents"] = []
dummy["revision_history"] = [{
    "version": 1, "date": "2026-12-05", "by": "MN-AGT-000001",
    "reason": "Cycle 12 dummy 5th theorem (test fixture only).",
    "changes": "Created.",
}]
m["theorems"].append(dummy)

psrc = [p for p in m["proofs"] if p["id"] == "MN-PRF-000009"][0]
dproof = json.loads(json.dumps(psrc))
dproof["id"] = "MN-PRF-000013"
dproof["theorem_id"] = "MN-THM-000005"
dproof["route_class"] = "main"  # T5a: every theorem needs exactly one main proof
dproof["title"] = "The gnomon picture proof (dummy fixture)"
dproof["proof"] = ["Arrange the odd numbers as L-shaped gnomons around a "
    "square: 1 is a 1\u00d71 square, adding 3 wraps it into a 2\u00d72 square, "
    "adding 5 wraps it into a 3\u00d73 square, and so on — after n gnomons "
    "the square is n\u00d7n, so the sum is n\u00b2."]
dproof["ancestry_logical"] = [
    {"title": "Odd numbers as gnomons", "kind": "text",
     "desc": "2k\u22121 dots form an L-shape around a (k\u22121)\u00d7(k\u22121) square."},
    {"title": "n gnomons build an n\u00d7n square", "kind": "text",
     "desc": "Each odd number wraps the previous square into the next."},
    {"title": "Theorem \u2014 odd-number sum", "kind": "theorem",
     "theorem_id": "MN-THM-000005", "desc": "The sum is n\u00b2."},
]
dproof["evidence"]["formal_lean_verification"]["note"] = (
    "No formalisation of this dummy route recorded; dummy fixture only.")
dproof["evidence"]["independent_reproduction"]["note"] = (
    "Dummy fixture: independent-reproduction claim is a placeholder.")
dproof["revision_history"] = [{
    "version": 1, "date": "2026-12-05", "by": "MN-AGT-000001",
    "reason": "Cycle 12 dummy 5th theorem proof (test fixture only).",
    "changes": "Created.",
}]
m["proofs"].append(dproof)

m["graph_positions"]["MN-THM-000005"] = {"x": 545, "y": 430}
# Reciprocate the borrowed status sources (T9a2).
for s in m["sources"]:
    if s["id"] in dummy["status_sources"]:
        s.setdefault("supports_theorems", []).append("MN-THM-000005")
mpath.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
check("dummy theorem + proof added (5 theorems, 13 proofs)",
      len(m["theorems"]) == 5 and len(m["proofs"]) == 13)

# --- Re-chain against the real (pre-dummy) model. ---
r = run([sys.executable, "regenerate_chain.py",
         "--reason", "Cycle 12 dummy 5th theorem test (scratch only)",
         "--previous-model", str(ROOT / "model" / "mathnet-model-v1.json")],
        cwd=str(REPO / "model"))
check("re-chain with the dummy appended succeeds",
      r.returncode == 0,
      (r.stdout.strip().splitlines() or [""])[-1] if r.returncode else
      r.stdout.strip().splitlines()[-1])
r = run([sys.executable, "regenerate_chain.py", "--verify-only"],
        cwd=str(REPO / "model"))
check("re-chained scratch anchor verifies (chain + anchor OK)",
      r.returncode == 0 and "anchor: OK" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])

# --- Suites + generator on the 5-theorem scratch tree. ---
r = run([sys.executable, "test_model.py"], cwd=str(REPO / "model"))
check("test_model.py T1–T14 ALL PASS with 5 theorems",
      r.returncode == 0 and "ALL TESTS PASS" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
r = run([sys.executable, "query_model.py"], cwd=str(REPO / "model"))
check("query_model.py QUERY OK with 5 theorems",
      r.returncode == 0 and "QUERY OK" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
r = run([sys.executable, "build_prototype.py"], cwd=str(REPO / "model"))
check("build_prototype.py builds the 5-theorem prototype",
      r.returncode == 0 and "SHIPPED generated-prototype-v12.html" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
html = (REPO / "model" / "generated-prototype-v12.html").read_text()
fm = re.search(r"(\d+) theorems, (\d+) proof records, (\d+) dependency edges "
               r"\((\d+) theorem\u2192theorem\), (\d+) formal proofs, "
               r"(\d+) verification runs", html)
check("footer counts are dynamic: 5 theorems, 13 proofs, 8 edges, "
      "5 formal proofs, 6 runs",
      bool(fm) and fm.groups() == ("5", "13", "8", "1", "5", "6"),
      fm.group(0) if fm else "counts string not found")
check("dummy theorem id + legacy id appear in the generated HTML",
      "MN-THM-000005" in html and '"dummy5"' in html)
r = run([sys.executable, "test_prototype.py"], cwd=str(REPO / "model"))
check("test_prototype.py R0–R10 ALL PASS with 5 theorems",
      r.returncode == 0 and "ALL CHECKS PASS" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
r = run([sys.executable, "check_committed_html.py"], cwd=str(REPO / "model"))
check("check_committed_html.py FRESH on the 5-theorem build",
      r.returncode == 0 and "FRESH" in r.stdout,
      (r.stdout.strip().splitlines() or [""])[-1])
# The real tree is untouched: the dummy exists only in /tmp.
real = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
check("real model untouched (still 4 theorems)",
      len(real["theorems"]) == 4 and
      all(t["id"] != "MN-THM-000005" for t in real["theorems"]))

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: DUMMY 5TH THEOREM TEST ALL PASS")
```

## PART 18 — SUITE OUTPUTS (verbatim, fresh at pack time)

All run from the repo root on 6 Dec 2026 ~12:20am GMT, after the final clean v12 rebuild.

### test_model.py (T1–T14), from the repo root

```
PASS T4a no duplicate IDs — 63 ids, 63 unique
PASS T4b every MN- reference resolves — missing: []
PASS T1 every edge has a resolvable source — 8 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 1 found: ['MN-DEP-000008']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 4 sources all support MN-THM-000004
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 4 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T10a manifest count matches theorems — manifest=4 actual=4
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS T10a manifest count matches proofs — manifest=12 actual=12
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012']
PASS T10a manifest count matches formal_proofs — manifest=5 actual=5
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005']
PASS T10a manifest count matches verification_runs — manifest=6 actual=6
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006']
PASS T10a manifest count matches sources — manifest=15 actual=15
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015']
PASS T10a manifest count matches dependencies — manifest=8 actual=8
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008']
PASS T10a manifest count matches contributors — manifest=4 actual=4
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004']
PASS T10a manifest count matches pathways — manifest=3 actual=3
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003']
PASS T10a manifest count matches concepts — manifest=5 actual=5
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 63 entries, 63 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=5dda97330319 model tip=5dda97330319 anchor cumulative=32d8ce8d6c1c current=32d8ce8d6c1c anchor model sha=e86a6da19e57 current=e86a6da19e57
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=844977ea1d7a current=844977ea1d7a anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261205T233640059712Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-05T23:36:40.059514+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=ad407d7b1531 model=ad407d7b1531 disk=ad407d7b1531
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=bbc2f1a38f93 latest sha=bbc2f1a38f93
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 4 statements, 4 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']

RESULT: ALL TESTS PASS
```

### test_prototype.py (R0–R10, v12), from the repo root

```
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v12.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 4 proofs, checkTag derived from dim3

RESULT: ALL CHECKS PASS
```

### query_model.py, from the repo root

```
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)

Totals: 4 theorems, 8 edges, 1 theorem→theorem edge(s)
QUERY OK: complete correct list for all 4 theorems and all 8 edges.
```

### check_committed_html.py (v12 default), from the repo root

```
latest.json: PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v12.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 4 proofs, checkTag derived from dim3

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v12.html matches the model and latest.json.
```

### regenerate_chain.py --verify-only, from the repo root

```
chain (Cycle 8 (10 collections)): OK — 63 entries verify
anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=32d8ce8d6c1c model cumulative=32d8ce8d6c1c tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
```

### check_anchor_history.py (base = current files), from the repo root

```
base=HEAD~1 model_changed=False anchor_changed=False chain_length=63->63
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
```

### test_verify_pipeline.py (71 tests; unittest writes to stderr)

stdout (empty):

```
```

stderr:

```
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 71 tests in 2.025s

OK
```

## PART 19 — DELIBERATE-BREAK TEST OUTPUTS (verbatim, fresh at pack time)

Re-run at pack assembly so the outputs in this pack are the outputs of the scripts as they stand in Parts 15–17. All three scripts end ALL PASS; the real tree is restored byte-identical afterwards (SHAs in the final block match §6 of the log).

### FAIL/ERROR wording test

```
$ /usr/bin/python3 cycle12-break-scripts/cycle12_break_failwording.py
(exit 0)
backed up 5 files to /tmp/cycle12_failtest

===== FAIL case =====
PASS FAIL state: T6b passes for all five flipped formal proofs (lawful-failed branch) — 5 T6b lines, 5 lawful-failed
PASS FAIL state: generator exits 0 (refusal must NOT fire once flipped) — built
PASS FAIL banner says 'verification FAILED' — Latest automated Lean check: <strong>FAIL</strong> (2026-12-05T23:36:40.059514+00:00) — verification FAILED. The per-pro
PASS FAIL banner says rows read 'absent' — Latest automated Lean check: <strong>FAIL</strong> (2026-12-05T23:36:40.059514+00:00) — verification FAILED. The per-proof “Formal Lean verification” rows below now read “absent” — every affected form
PASS FAIL banner does NOT claim 'present' rows exist — Latest automated Lean check: <strong>FAIL</strong> (2026-12-05T23:36:40.059514+00:00) — verification FAILED. The per-proof “Formal Lean verification” rows below now read “absent” — every affected form
PASS FAIL footer note says rows read 'absent' — Note: the latest re-run FAILED — the 6 verification runs above are the recorded MN-VRF records, not the latest re-run outcome; every affected formal proof has a
PASS FAIL footer note does NOT claim 'present' rows exist — Note: the latest re-run FAILED — the 6 verification runs above are the recorded MN-VRF records, not the latest re-run outcome; every affected formal proof has a
PASS FAIL state: test_prototype.py ALL CHECKS PASS (R9 FAIL wording) — RESULT: ALL CHECKS PASS
PASS restore: all five files byte-identical to backup

===== ERROR case =====
PASS ERROR state: generator exits 0 — built
PASS ERROR banner says 'verification status unconfirmed' — Latest automated Lean check: <strong>ERROR</strong> (2026-12-05T23:36:40.059514+00:00) — verification status unconfirmed
PASS ERROR banner keeps the true 'present' rows claim — Latest automated Lean check: <strong>ERROR</strong> (2026-12-05T23:36:40.059514+00:00) — verification status unconfirmed. The per-proof “Formal Lean verification: present” rows below record the MN-VRF
PASS ERROR footer note says 'did not pass' — note present
PASS ERROR state: test_prototype.py ALL CHECKS PASS — RESULT: ALL CHECKS PASS
PASS restore: all five files byte-identical to backup

RESULT: FAIL + ERROR wording test ALL PASS
```

### Main break tests (tombstone swap / T12f / cumulative / T6b / CWD)

```
$ /usr/bin/python3 cycle12-break-scripts/cycle12_break_main.py
(exit 0)

===== A. Tombstone swap =====
PASS A0 swap fixture re-anchors cleanly — chain verify after regeneration: OK — 63 entries verify
PASS A1 tombstone SWAP (same count, re-anchored) FAILS anchor history —   - tombstone_hashes prefix broken: HEAD hashes do not start with the BASE hashes — a tombstone was swapped or removed; tombstones are append-only
PASS A2 T10g passes on the swapped model (anchor matches it — expected; the catch is Rule 4, not T10g) — T10g line present
PASS A3 append fixture re-anchors cleanly
PASS A4 tombstone APPEND passes anchor history (prefix preserved) — RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
PASS A5 delete fixture re-anchors cleanly
PASS A6 tombstone DELETE fails anchor history (count decreased) —   - tombstone_hashes prefix broken: HEAD hashes do not start with the BASE hashes — a tombstone was swapped or removed; tombstones are append-only

===== B. T12f byte equality =====
PASS B1 forged latest.json (mathlib_rev changed, run file untouched) FAILS T12f — ['FAIL T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=bbc2f1a38f93 latest sha=5041f89b8941']
PASS B2 the old field comparison would have passed T12f (it never compared mathlib_rev) — new byte check is strictly stronger — by construction: old T12f compared only result, run_finished_utc, verify_file_sha256, test_file_sha256
PASS B3 unmutated scratch tree: test_model.py ALL TESTS PASS — RESULT: ALL TESTS PASS

===== C. --verify-only cumulative =====
PASS C1 wrong chain_cumulative_sha256 FAILS --verify-only — anchor: FAIL — tip=5dda97330319 model tip=5dda97330319 cumulative=000000000000 model cumulative=32d8ce8d6c1c tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
PASS C2 unmutated scratch tree: --verify-only OK (chain + anchor) — anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=32d8ce8d6c1c model cumulative=32d8ce8d6c1c tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1

===== D. T6b visits MN-FML-000005 =====
PASS D1 MN-FML-000005 flipped to failed (latest PASS) FAILS T6b naming MN-FML-000005 — ['FAIL T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=failed latest=PASS dim3=present']
PASS D2 MN-FML-000005 with a forbidden axiom FAILS T6b naming it — ['FAIL T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present']
PASS D3 unmutated scratch tree: T6b passes all five formal proofs — 5 PASS T6b lines

===== E. CWD regression =====
PASS E1 test_model.py passes from repo root — RESULT: ALL TESTS PASS
PASS E2 test_prototype.py passes from repo root — RESULT: ALL CHECKS PASS
PASS E3 query_model.py passes from repo root — QUERY OK: complete correct list for all 4 theorems and all 8 edges.
PASS E4 check_committed_html.py (v12 default) passes from repo root — RESULT: FRESH — generated-prototype-v12.html matches the model and latest.json.
PASS E5 regenerate_chain.py --verify-only passes from repo root — anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=32d8ce8d6c1c model cumulative=32d8ce8d6c1c tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
PASS E6 check_anchor_history.py (base=current) passes from repo root — RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
PASS E7 test_verify_pipeline.py passes from repo root — OK
PASS E1 test_model.py passes from /tmp — RESULT: ALL TESTS PASS
PASS E2 test_prototype.py passes from /tmp — RESULT: ALL CHECKS PASS
PASS E3 query_model.py passes from /tmp — QUERY OK: complete correct list for all 4 theorems and all 8 edges.
PASS E4 check_committed_html.py (v12 default) passes from /tmp — RESULT: FRESH — generated-prototype-v12.html matches the model and latest.json.
PASS E5 regenerate_chain.py --verify-only passes from /tmp — anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=32d8ce8d6c1c model cumulative=32d8ce8d6c1c tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
PASS E6 check_anchor_history.py (base=current) passes from /tmp — RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
PASS E7 test_verify_pipeline.py passes from /tmp — OK

RESULT: ALL DELIBERATE-BREAK TESTS CAUGHT
```

### Dummy 5th theorem test

```
$ /usr/bin/python3 cycle12-break-scripts/cycle12_break_dummy5.py
(exit 0)
PASS scratch template carries dummy5 in the Level 3 visit array
PASS dummy theorem + proof added (5 theorems, 13 proofs)
PASS re-chain with the dummy appended succeeds — chain verify after regeneration: OK — 65 entries verify
PASS re-chained scratch anchor verifies (chain + anchor OK) — anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=cd7c58efc862 model cumulative=cd7c58efc862 tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
PASS test_model.py T1–T14 ALL PASS with 5 theorems — RESULT: ALL TESTS PASS
PASS query_model.py QUERY OK with 5 theorems — QUERY OK: complete correct list for all 5 theorems and all 8 edges.
PASS build_prototype.py builds the 5-theorem prototype — Generated-HTML test suite (MN-BL-02) PASS on generated output.
PASS footer counts are dynamic: 5 theorems, 13 proofs, 8 edges, 5 formal proofs, 6 runs — 5 theorems, 13 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs
PASS dummy theorem id + legacy id appear in the generated HTML
PASS test_prototype.py R0–R10 ALL PASS with 5 theorems — RESULT: ALL CHECKS PASS
PASS check_committed_html.py FRESH on the 5-theorem build — RESULT: FRESH — generated-prototype-v12.html matches the model and latest.json.
PASS real model untouched (still 4 theorems)

RESULT: DUMMY 5TH THEOREM TEST ALL PASS
```

### Post-break-test state check (real tree restored, clean v12)

```
$ sha256sum model/mathnet-model-v1.json model/chain-anchor.json lean-test/runs/latest.json model/generated-prototype-v12.html
(exit 0)
e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5  model/mathnet-model-v1.json
60650afc2148ab6e69d648923046010b1368e3fb4797abfd108718c6a2233f19  model/chain-anchor.json
bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13  lean-test/runs/latest.json
5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f  model/generated-prototype-v12.html
```

--- END OF PACK ---

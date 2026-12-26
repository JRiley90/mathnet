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
      T13f (Cycle 14, Gemini Cycle 14 (b)): prerequisites/dependents
      symmetry — a theorem's prerequisites are exactly the
      theorem→theorem depends_on edges leaving it, and its dependents
      exactly the ones entering it.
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
          "dependencies", "sources", "contributors", "ai_agents", "pathways",
          "guided_paths"]:
    all_ids += [r["id"] for r in m.get(k, [])]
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

# T4c (Cycle 17, Gemini Cycle 17 (d)/(e)3): no duplicate contributor
# NAMES. T4a catches duplicate IDs, but the Cycle 16 fix proved a
# second "Leonhard Euler" record (MN-CON-000009 alongside MN-CON-000003)
# passes every check — the duplicate is a name, not an ID. Normalised
# strip().lower() so "Euler" vs " euler " still collides.
_con_names = [c.get("name", "").strip().lower() for c in m.get("contributors", [])]
_dup_con = sorted({n for n in _con_names if n and _con_names.count(n) > 1})
check("T4c no duplicate contributor names", not _dup_con,
      f"duplicates={_dup_con}" if _dup_con else f"{len(_con_names)} contributors, names unique")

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

# T6 dimension 3 present => successful run, standard axioms only.
# Cycle 23 Fix C1 (Gemini verdict): the run must belong to THIS
# proof's own formalisation — vrfs[ref]["formal_proof_id"] must
# be one of the formal proofs whose proof_id is this proof.
# (Pre-fix, MN-PRF-000059 pointed at MN-VRF-000032, the √p
# pipeline run, and the old T6a passed it.)
STD = {"propext", "Classical.choice", "Quot.sound"}
for p in m["proofs"]:
    d3 = p["evidence"]["formal_lean_verification"]
    if d3["value"] == "present":
        ref = d3["evidence_ref"]
        _vrf_rec = vrfs.get(ref)
        _fml_ids_for_p = {
            f["id"] for f in m["formal_proofs"]
            if f.get("proof_id") == p["id"]
        }
        _vrf_matches_proof = (
            _vrf_rec is not None
            and _vrf_rec.get("formal_proof_id") in _fml_ids_for_p
        )
        check(
            f"T6a {p['id']} dim3 present has a successful run for its "
            f"own formalisation, standard axioms",
            _vrf_matches_proof
            and _vrf_rec.get("build_result") == "success"
            and set(_vrf_rec.get("axioms") or []) <= STD,
            f"run {ref} (formal_proof_id="
            f"{_vrf_rec.get('formal_proof_id') if _vrf_rec else None}, "
            f"expected one of {sorted(_fml_ids_for_p)})",
        )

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

# T7 no NQE as content. The model's scope_note names "NQE 8.7" once,
# explicitly to say it is EXCLUDED — that mention is allowed.
# v42 narrowing (precise, sabotage-proved below): classical
# "Jensen's Inequality" is an admitted Established record, so bare
# "Jensen" is no longer banned. Still banned as content, regex-scoped
# exactly as R2: /\bNQE\b/, /Theorem\s+8\.7\b/, /Jensen\s+stability/,
# /Theorem\s+8(?!\.\d|\d)/, /Nonlinear\s+Quantum\s+Extensions/,
# /\bThm\.?\s*8\.7\b/. Held out: NQE 8.1/8.5/8.6 pending ruling,
# 8.7 quarantined, measured-only sections out.
content_fields = []
for t in m["theorems"]:
    content_fields += [t["title"], t["informal_statement"]]
for p in m["proofs"]:
    content_fields += [p["title"]] + p["proof"]
for d in m["dependencies"]:
    content_fields.append(d["notes"])
blob_content = " ".join(content_fields)
_T7_BANNED = (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
              r"Theorem\s+8(?!\.\d|\d)",
              r"Nonlinear\s+Quantum\s+Extensions",
              r"\bThm\.?\s*8\.7\b")
_t7_hits = {pat: len(re.findall(pat, blob_content, re.I))
            for pat in _T7_BANNED}
# Sabotage proof of the narrowing: every banned form is caught,
# the admitted classical record and decimal textbook references pass.
_t7_self = (
    all(re.search(pat, bad, re.I) for pat, bad in [
        (r"\bNQE\b", "NQE Theorem"),
        (r"Theorem\s+8\.7\b", "Theorem 8.7"),
        (r"Jensen\s+stability", "Jensen stability"),
        (r"Theorem\s+8(?!\.\d|\d)", "Theorem 8"),
        (r"Nonlinear\s+Quantum\s+Extensions",
         "Nonlinear Quantum Extensions"),
        (r"\bThm\.?\s*8\.7\b", "Thm 8.7")])
    and not any(re.search(pat, "Jensen's Inequality (finite "
                          "weighted, convex)", re.I)
                for pat in _T7_BANNED)
    and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 8.3", re.I)
    and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 81", re.I))
check("T7 no NQE / Theorem 8.7 / Jensen stability as content "
      "(Jensen's inequality admitted, regex-scoped, sabotage-proved)",
      all(v == 0 for v in _t7_hits.values()) and _t7_self,
      f"counts={_t7_hits} self_test={_t7_self}")
check("T7b no theorem/proof record for NQE",
      not any("nqe" in t["id"].lower() or "nqe" in t.get("legacy_id", "") for t in m["theorems"])
      and not any("nqe" in p["id"].lower() for p in m["proofs"]))

# T8 AI discovery requires human review. Cycle 23 amendment
# (WS-I dossier F1): an evidenced AI-discovery claim may also
# pass WITHOUT MATHNET human review when (a) the proof's
# formal proof carries verification_basis ==
# "community_certification" (externally certified formal
# proof — T20 completeness applies) AND (b) the claim's
# evidence_ref resolves to a source whose party is the
# human author of the proof (author-attributed primary
# statement). Rationale: T8 stops MATHNET asserting AI
# discoveries on its own authority; a community-certified,
# author-attributed claim is recorded as exactly that, with
# human_review_status honestly "unreviewed". Setting
# ai_discovery "none" instead would falsify the record.
_fml_by_proof_t8 = {}
for _f in m["formal_proofs"]:
    _fml_by_proof_t8.setdefault(_f["proof_id"], []).append(_f)
_src_by_id_t8 = {s["id"]: s for s in m["sources"]}
_con_by_id_t8 = {c["id"]: c for c in m["contributors"]}


def _t8_community_ok(p):
    # Cycle 23 Fix F2 (Gemini verdict): word-boundary author
    # match + non-empty source_url (was bare substring match).
    fmls = _fml_by_proof_t8.get(p["id"], [])
    if not any(f.get("verification_basis")
               == "community_certification" for f in fmls):
        return False
    disc = p["ai_contribution"]["ai_discovery"]
    src = _src_by_id_t8.get(disc.get("evidence_ref") or "")
    if src is None or not (src.get("source_url") or "").strip():
        return False
    author_names = {_con_by_id_t8[a]["name"]
                    for a in p.get("author", [])
                    if a in _con_by_id_t8}
    party = src.get("source_party", "")
    return any(
        re.search(r"\b" + re.escape(name.split()[-1]) + r"\b", party)
        for name in author_names if name.strip()
    )


bad_ai = [p["id"] for p in m["proofs"]
          if p["ai_contribution"]["ai_discovery"]["value"] == "evidenced"
          and p["human_review_status"] != "reviewed"
          and not _t8_community_ok(p)]
check("T8 AI-discovery claims require human review or community certification",
      not bad_ai, f"bad: {bad_ai}")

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
                      ("ai_agents", m["ai_agents"]),
                      # Cycle 20: guided paths are the 11th
                      # chain collection.
                      ("guided_paths", m.get("guided_paths", [])))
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

# T13f prerequisites/dependents <-> MN-DEP symmetry (Cycle 14, Gemini
# Cycle 14 (b); strengthened Cycle 15, Gemini Cycle 15 (b)): a
# theorem's prerequisites must be exactly the theorem→theorem
# MN-DEP edges leaving it, and its dependents exactly the ones
# entering it. The Cycle 13 model passed all 215 checks with
# MN-THM-000005.dependents == [] while MN-DEP-000011 (sqrt2 -> fta)
# said otherwise — the drift was invisible until now.
# Cycle 15: the Cycle 14 filter counted ONLY depends_on edges, so a
# theorem→theorem edge with another valid spec §3.2.6 relationship
# (proves_using, generalises, specialises, uses_definition, enables)
# was ignored — and a cycle or a duplicate edge passed silently.
# ALL theorem→theorem edges count, whatever their valid relationship
# (the from/to KIND is what separates theorem prerequisites from
# concept edges, not the relationship); and the graph must be
# acyclic with no duplicate (from_id, to_id) pair.
# Cycle 17, MN-BL-16 (Gemini Cycle 17 (d)): the set is renamed
# _VALID_RELATIONSHIPS because T13g below applies it to EVERY
# dependency, not just theorem→theorem edges.
_VALID_RELATIONSHIPS = {"depends_on", "generalises", "specialises",
                        "uses_definition", "proves_using", "enables"}
_tt = [d for d in m["dependencies"]
       if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
_bad_rel = [d["id"] for d in _tt
            if d.get("relationship") not in _VALID_RELATIONSHIPS]
check("T13f theorem→theorem MN-DEP relationships are valid spec "
      "§3.2.6 values",
      not _bad_rel,
      f"invalid={[d['id'] + ':' + str(d.get('relationship')) for d in _tt if d['id'] in _bad_rel]}" if _bad_rel else
      f"{len(_tt)} theorem→theorem edges, relationships valid")
# T13g (Cycle 17, MN-BL-16): T13f validated relationships ONLY on
# theorem→theorem edges, so the theorem→concept edges carried
# relationships nothing checked — a typo ("depend_on", missing the
# 's') or a nonsense value on a concept edge passed silently. Every
# dependency, whatever its endpoint kinds, must carry a valid
# spec §3.2.6 relationship, and the failure names id:relationship.
_bad_all_rel = [f"{d['id']}:{d.get('relationship')}" for d in m["dependencies"]
                if d.get("relationship") not in _VALID_RELATIONSHIPS]
check("T13g every MN-DEP relationship is a valid spec §3.2.6 value",
      not _bad_all_rel,
      f"invalid={_bad_all_rel}" if _bad_all_rel else
      f"{len(m['dependencies'])} dependencies, relationships valid")
_tt_pairs = [(d["from_id"], d["to_id"]) for d in _tt]
_dup_pairs = sorted({p for p in _tt_pairs if _tt_pairs.count(p) > 1})
check("T13f no duplicate theorem→theorem (from_id, to_id) edges",
      not _dup_pairs,
      f"duplicates={_dup_pairs}" if _dup_pairs else
      f"{len(_tt_pairs)} edges, all distinct")
# Cycle rejection: depth-first search over the theorem→theorem graph;
# a self-loop (A -> A) is a cycle of length 1.
_tt_adj = {}
for _d in _tt:
    _tt_adj.setdefault(_d["from_id"], []).append(_d["to_id"])
_cycle_found = []
_white = set(t["id"] for t in m["theorems"])
_grey = set()
_black = set()
def _tt_dfs(_node, _path):
    _white.discard(_node)
    _grey.add(_node)
    _path.append(_node)
    for _nxt in sorted(_tt_adj.get(_node, [])):
        if _nxt in _grey:
            _cycle_found.extend(_path[_path.index(_nxt):] + [_nxt])
            return True
        if _nxt in _white and _tt_dfs(_nxt, _path):
            return True
    _path.pop()
    _grey.discard(_node)
    _black.add(_node)
    return False
for _t in sorted(_white.copy()):
    if _tt_dfs(_t, []):
        break
check("T13f theorem→theorem dependency graph is acyclic (no A -> B "
      "-> A, no self-loop A -> A)",
      not _cycle_found,
      f"cycle={' -> '.join(_cycle_found)}" if _cycle_found else
      f"{len(_tt)} edges, acyclic")
for t in m["theorems"]:
    _pre = sorted(d["to_id"] for d in _tt if d["from_id"] == t["id"])
    _dep = sorted(d["from_id"] for d in _tt if d["to_id"] == t["id"])
    check(f"T13f {t['id']} prerequisites match theorem→theorem MN-DEP edges",
          sorted(t.get("prerequisites", [])) == _pre,
          f"prerequisites={t.get('prerequisites')} edges={_pre}")
    check(f"T13f {t['id']} dependents match theorem→theorem MN-DEP edges",
          sorted(t.get("dependents", [])) == _dep,
          f"dependents={t.get('dependents')} edges={_dep}")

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
                    for f in m["formal_proofs"]
                    if f.get("verification_basis")
                    != "community_certification")
check("T14 formal_proofs mathlib_declaration == VerifyClassics.lean "
      "#print axioms declarations",
      _lean_decls == _fml_decls and len(_fml_decls) >= 1
      and all(_fml_decls),
      f"lean={_lean_decls} model={_fml_decls}" if not _vc_err else _vc_err)

# T20 (Cycle 23): community-certification formal proofs. A formal
# proof MATHNET did not type-check locally (the Riemann Hypothesis
# proof is ~300k lines; the community verified it by export-format
# compilation + multiple independent kernels) may carry
# verification_basis "community_certification" instead of the local
# pipeline basis. Such records are exempt from T14's VerifyClassics
# binding ONLY when the certification evidence is complete: >= 2
# distinct certifying parties, a certification date, the vetted
# statement declaration with file/line, standard axioms only, named
# kernel checks, a statement-comparator check, >= 2 source URLs,
# and a verification-run log stating plainly that MATHNET did not
# type-check the proof locally. Anything less fails closed.
_t20_bad = []
for _f in m["formal_proofs"]:
    if _f.get("verification_basis") != "community_certification":
        continue
    _cert = _f.get("certification") or {}
    _parties = _cert.get("parties") or []
    if len(set(_parties)) < 2:
        _t20_bad.append(f"{_f['id']}: <2 certifying parties")
    if not (_cert.get("certified_on") or "").strip():
        _t20_bad.append(f"{_f['id']}: no certification date")
    if _cert.get("statement_declaration") != _f.get(
            "mathlib_declaration"):
        _t20_bad.append(f"{_f['id']}: statement declaration "
                        "mismatch")
    if not (_f.get("mathlib_file") and _f.get("mathlib_line")):
        _t20_bad.append(f"{_f['id']}: statement file/line missing")
    if not set(_f.get("axioms_used") or []) <= STD:
        _t20_bad.append(f"{_f['id']}: non-standard axioms")
    if not (_cert.get("kernels") or []):
        _t20_bad.append(f"{_f['id']}: no kernel checks recorded")
    if _cert.get("comparator_statement_check") is not True:
        _t20_bad.append(f"{_f['id']}: comparator statement "
                        "check not recorded true")
    if len(_cert.get("source_urls") or []) < 2:
        _t20_bad.append(f"{_f['id']}: <2 certification sources")
    _logs = [vrfs[r] for r in _f.get("verification_logs", [])
             if r in vrfs]
    if not _logs or _logs[-1].get("build_result") != "success":
        _t20_bad.append(f"{_f['id']}: no successful "
                        "certification run record")
    elif "did not type-check" not in (
            _logs[-1].get("log") or ""):
        _t20_bad.append(f"{_f['id']}: run log lacks the "
                        "'did not type-check locally' boundary")
    _worker = ((_logs[-1].get("environment") or {})
               .get("worker") or "") if _logs else ""
    if "local MATHNET replay" in _worker:
        _t20_bad.append(f"{_f['id']}: run worker claims local "
                        "replay for a community certification")
check("T20 community-certification formal proofs carry complete "
      "certification evidence (Cycle 23)",
      not _t20_bad, "; ".join(_t20_bad[:6]))


# T20b (v34 Q1-A): external_comparator_checked statement homes.
# A vetted statement living outside Mathlib (Weil: leanprover/
# lean-eval commit 4990f12e) is admissible ONLY fail-closed:
# https challenge_url pinned to the statement commit, verbatim
# statement_text, imports_only_mathlib true, external caveat,
# comparator check true, Betti/scope exclusion recorded.
_t20b_bad = []
for _f in m["formal_proofs"]:
    if _f.get("declaration_home") != "external_comparator_checked":
        continue
    _cu = _f.get("challenge_url") or ""
    if not _cu.startswith("https://github.com/leanprover/lean-eval/blob/4990f12e3debe7ecdd87bc5c53de49077c2a549b/"):
        _t20b_bad.append(f"{_f['id']}: challenge_url not pinned https lean-eval 4990f12e")
    if "theorem weil_conjectures" not in (_f.get("statement_text") or ""):
        _t20b_bad.append(f"{_f['id']}: verbatim statement_text missing")
    if _f.get("imports_only_mathlib") is not True:
        _t20b_bad.append(f"{_f['id']}: imports_only_mathlib not true")
    if not (_f.get("external_statement_caveat") or "").strip():
        _t20b_bad.append(f"{_f['id']}: external_statement_caveat missing")
    _cert = _f.get("certification") or {}
    if _cert.get("comparator_statement_check") is not True:
        _t20b_bad.append(f"{_f['id']}: comparator check not true")
    _blob = json.dumps(_f, ensure_ascii=False)
    if "the Betti-number comparison is not part of this formal statement" not in _blob:
        _t20b_bad.append(f"{_f['id']}: Betti exclusion verbatim missing")
    if "enable_nanoda: false" not in _blob:
        _t20b_bad.append(f"{_f['id']}: enable_nanoda caveat missing")
    if "a full Comparator run has not completed yet" not in _blob:
        _t20b_bad.append(f"{_f['id']}: formalization.yaml caveat missing")
check("T20b external statement-home fail-closed gate (v34 Q1-A)",
      not _t20b_bad, "; ".join(_t20b_bad[:6]))

# ==== Cycle 20 additions (T15-T19) — splice before the final
# ==== print()/fails block in test_model.py. Also: T10's
# ==== collection list and MN_COLLECTIONS gain "guided_paths".

# --- T15: challenge_log schema (L6, Cycle 20) ---
_t15_bad = []
for _t in m["theorems"]:
    _cl = _t.get("challenge_log")
    if not isinstance(_cl, dict):
        _t15_bad.append(f"{_t['id']}: challenge_log missing")
        continue
    if _cl.get("log_status") not in ("open", "closed"):
        _t15_bad.append(f"{_t['id']}: log_status "
                        f"{_cl.get('log_status')!r}")
    for _k in ("independent_human_reviews",
               "open_critical_challenges"):
        if not isinstance(_cl.get(_k), int) or _cl.get(_k) < 0:
            _t15_bad.append(f"{_t['id']}: {_k} not a count")
    if not isinstance(_cl.get("entries"), list):
        _t15_bad.append(f"{_t['id']}: entries not a list")
    # open challenges must be backed by entries on record
    if (_cl.get("open_critical_challenges") or 0) > 0 and not any(
            e.get("kind") == "challenge" and e.get("status") == "open"
            for e in _cl.get("entries", [])):
        _t15_bad.append(f"{_t['id']}: open challenges claimed with "
                        "no open challenge entry on record")
check("T15 challenge_log schema on every theorem (L6)",
      not _t15_bad, "; ".join(_t15_bad[:6]))

# --- T16: computational_checks consistency (L5, Cycle 20) ---
# Cycle 20b (Gemini Cycle 20 verdict Q2/Q3): not_applicable is
# restricted to an explicit justified allowlist, and the comp
# script's SHA-256 is pinned here as a constant (T12e style), not
# merely cross-checked between two editable files.
_L5_NA_ALLOWLIST = {"MN-THM-000013", "MN-THM-000032",
                    "MN-THM-000034", "MN-THM-000051",
                    "MN-THM-000095"}
_COMP_SCRIPT_SHA256_PIN = (
    "2d9ad38458312a266132908b76d1cc09adc2375fa674509fb8585aea805d25ef")
_t16_bad = []
try:
    _comp_path = _repo_root / "model" / "comp-checks-run.json"
    _script_path = _repo_root / "model" / "run_comp_checks.py"
    _comp = json.loads(_comp_path.read_text(encoding="utf-8"))
    _run_sha = hashlib.sha256(_comp_path.read_bytes()).hexdigest()
    _script_sha = hashlib.sha256(_script_path.read_bytes()).hexdigest()
    if _script_sha != _COMP_SCRIPT_SHA256_PIN:
        _t16_bad.append("run_comp_checks.py SHA != T16 pin "
                        "(script changed without re-pinning)")
    if _comp.get("script_sha256") != _script_sha:
        _t16_bad.append("run script_sha256 != run_comp_checks.py")
    for _t in m["theorems"]:
        _cc = _t.get("computational_checks")
        if not isinstance(_cc, dict):
            _t16_bad.append(f"{_t['id']}: computational_checks missing")
            continue
        if _cc.get("run_sha256") != _run_sha:
            _t16_bad.append(f"{_t['id']}: run_sha256 stale")
        if _cc.get("script_sha256") != _script_sha:
            _t16_bad.append(f"{_t['id']}: script_sha256 stale")
        _res = _comp.get("results", {}).get(_t["id"])
        if _res is None:
            _t16_bad.append(f"{_t['id']}: no run result")
            continue
        if _cc.get("status") != _res.get("status"):
            _t16_bad.append(f"{_t['id']}: status != run status")
        if _cc.get("status") == "pass" and not _cc.get("summary"):
            _t16_bad.append(f"{_t['id']}: pass with no summary")
        if _cc.get("status") == "not_applicable":
            if _t["id"] not in _L5_NA_ALLOWLIST:
                _t16_bad.append(
                    f"{_t['id']}: not_applicable outside the "
                    "allowlist {MN-THM-000013, MN-THM-000032, "
                    "MN-THM-000034, MN-THM-000051, "
                    "MN-THM-000095} "
                    "(Q2 guard)")
            if not (_cc.get("note") or "").strip():
                _t16_bad.append(f"{_t['id']}: N/A with no note")
            if not (_cc.get("detail") or "").strip():
                _t16_bad.append(
                    f"{_t['id']}: N/A with no justification "
                    "detail")
except OSError as _e:
    _t16_bad.append(f"comp files unreadable: {_e}")
check("T16 computational_checks pinned to the recorded run (L5)",
      not _t16_bad, "; ".join(_t16_bad[:6]))

# --- T17: Proof Journey levels 0-2 (Cycle 20) ---
_t17_bad = []
for _t in m["theorems"]:
    _lv = _t.get("levels")
    if not isinstance(_lv, dict):
        _t17_bad.append(f"{_t['id']}: levels missing")
        continue
    for _k in ("0", "1", "2"):
        _l = _lv.get(_k)
        if not isinstance(_l, dict):
            _t17_bad.append(f"{_t['id']} L{_k}: missing")
            continue
        if not _l.get("objectives"):
            _t17_bad.append(f"{_t['id']} L{_k}: no objectives")
        _steps = _l.get("steps") or []
        if len(_steps) < 2:
            _t17_bad.append(f"{_t['id']} L{_k}: <2 steps")
        for _s in _steps:
            if not _s.get("title") or not _s.get("body"):
                _t17_bad.append(f"{_t['id']} L{_k}: step without "
                                "title/body")
                break
        if not _l.get("provenance"):
            _t17_bad.append(f"{_t['id']} L{_k}: no provenance")
    # templated L2 must carry the main proof's step count
    _l2 = _lv.get("2") or {}
    if "templated" in (_l2.get("provenance") or "").lower():
        _main = next((p for p in m["proofs"]
                      if p["theorem_id"] == _t["id"]
                      and p["route_class"] == "main"), None)
        if _main and len(_l2.get("steps") or []) != len(_main["proof"]):
            _t17_bad.append(f"{_t['id']} L2: templated but step "
                            "count != main proof")
check("T17 Proof Journey Levels 0-2 complete + provenance",
      not _t17_bad, "; ".join(_t17_bad[:6]))

# --- T18: guided_paths schema + reference resolution (Cycle 20) ---
_t18_bad = []
_gp = m.get("guided_paths")
if not isinstance(_gp, list) or not _gp:
    _t18_bad.append("guided_paths missing/empty")
else:
    _node_ids = ({t["legacy_id"] for t in m["theorems"]}
                 | {t["id"] for t in m["theorems"]}
                 | {c["id"] for c in m["concepts"]})
    _prf_ids = {p["id"] for p in m["proofs"]}
    for _g in _gp:
        if not re.fullmatch(r"MN-GP-\d{6}", _g.get("id") or ""):
            _t18_bad.append(f"guided path id malformed: {_g.get('id')}")
        if not _g.get("steps"):
            _t18_bad.append(f"{_g.get('id')}: no steps")
        _all_steps = list(_g.get("steps") or [])
        for _b in _g.get("branches") or []:
            _all_steps += _b.get("steps") or []
        for _s in _all_steps:
            _node = _s.get("node") or _s.get("node_id") or ""
            if _node and _node not in _node_ids:
                _t18_bad.append(f"{_g['id']}: step node {_node!r} "
                                "does not resolve")
            _prf = _s.get("proof") or _s.get("proof_id") or ""
            if _prf and _prf not in _prf_ids:
                _t18_bad.append(f"{_g['id']}: step proof {_prf!r} "
                                "does not resolve")
check("T18 guided_paths resolve to model records",
      not _t18_bad, "; ".join(_t18_bad[:6]))

# --- T18b: guided-path adjacency honesty (Cycle 22) ---
# Adjacent theorem steps in a guided path must be joined by a real
# theorem->theorem dependency edge (later -> earlier), unless the
# later step is explicitly marked link="motivates" with an
# explanatory note. Narrative motivation must never masquerade as
# a dependency edge.
# Cycle 22 live-fix (Gemini Cycle 23 catch): an intervening
# concept step no longer resets the adjacency check — ThmA ->
# concept -> ThmB is checked exactly like ThmA -> ThmB (tt edge
# or motivates marker), AND each intervening concept step must
# be a real prerequisite concept of the following theorem
# (theorem->concept dependency edge), so a concept bridge is
# made of the following theorem's actual tools, not set
# dressing. A motivates-marked theorem step relaxes both (the
# whole joint is declared motivational). Trailing concept steps
# with no following theorem fail: they claim tools nobody uses.
_t18b_bad = []
if isinstance(_gp, list):
    _thm_id_by_node = {}
    for _t in m["theorems"]:
        _thm_id_by_node[_t["id"]] = _t["id"]
        _thm_id_by_node[_t["legacy_id"]] = _t["id"]
    _tt_edges = {(d["from_id"], d["to_id"])
                 for d in m["dependencies"]
                 if d.get("from_kind") == "theorem"
                 and d.get("to_kind") == "theorem"}
    _tc_edges = {(d["from_id"], d["to_id"])
                 for d in m["dependencies"]
                 if d.get("from_kind") == "theorem"
                 and d.get("to_kind") == "concept"}
    def _check_path_steps(_gid, _label, _steps):
        _prev_thm = None
        _pending_concepts = []
        for _s in _steps or []:
            _node = _s.get("node") or _s.get("node_id") or ""
            _link = _s.get("link")
            if _link not in (None, "motivates"):
                _t18b_bad.append(
                    f"{_gid} {_label}: link {_link!r} not allowed")
            if _link == "motivates" and not (
                    _s.get("note") or "").strip():
                _t18b_bad.append(
                    f"{_gid} {_label}: motivates step {_node!r} "
                    "has no explanatory note")
            _thm = _thm_id_by_node.get(_node)
            if _thm is None:
                # Concept step: remember it for the concept-link
                # check; the theorem adjacency is NOT reset.
                _pending_concepts.append(_node)
                continue
            if _prev_thm is not None:
                if (_thm, _prev_thm) not in _tt_edges \
                        and _link != "motivates":
                    _t18b_bad.append(
                        f"{_gid} {_label}: adjacent theorems "
                        f"{_prev_thm} -> {_thm} have no "
                        "dependency edge and no motivates marker")
            if _link != "motivates":
                for _c in _pending_concepts:
                    if (_thm, _c) not in _tc_edges:
                        _t18b_bad.append(
                            f"{_gid} {_label}: concept step "
                            f"{_c!r} is not a prerequisite "
                            f"concept of {_thm} (no "
                            "theorem->concept edge)")
            _pending_concepts = []
            _prev_thm = _thm
        if _pending_concepts:
            _t18b_bad.append(
                f"{_gid} {_label}: trailing concept step(s) "
                f"{_pending_concepts} not followed by a "
                "theorem that uses them")
    for _g in _gp:
        _check_path_steps(_g.get("id"), "steps", _g.get("steps"))
        for _b in _g.get("branches") or []:
            _check_path_steps(_g.get("id"), "branch",
                              _b.get("steps"))
check("T18b guided-path adjacency is edge-backed or motivates",
      not _t18b_bad, "; ".join(_t18b_bad[:6]))

# --- T19: target queue disjointness + schema (Cycle 20) ---
_t19_bad = []
try:
    _tq = json.loads((_repo_root / "model" / "target-queue.json")
                     .read_text(encoding="utf-8"))
    _entries = (_tq if isinstance(_tq, list)
                else _tq.get("entries", []) if isinstance(_tq, dict)
                else [])
    _admitted = {re.sub(r"\W+", " ", t["title"].lower()).strip()
                 for t in m["theorems"]}
    _ranks = sorted(e.get("rank") for e in _entries)
    if _ranks != list(range(1, len(_entries) + 1)):
        _t19_bad.append(f"ranks not contiguous: {_ranks}")
    for _e in _entries:
        _norm = re.sub(r"\W+", " ",
                       (_e.get("title") or "").lower()).strip()
        if _norm in _admitted:
            _t19_bad.append(f"queue entry {_e.get('title')!r} "
                            "already admitted")
        _cd = _e.get("candidate_declaration") or ""
        _status = _e.get("declaration_status")
        if _status is None:
            if "candidate unverified" in _cd:
                _status = "candidate-unverified"
            elif "verified at fc4f59e" in _cd:
                _status = "verified-at-fc4f59e"
        if _status not in ("verified-at-fc4f59e",
                           "candidate-unverified"):
            _t19_bad.append(f"{_e.get('title')}: declaration_status "
                            f"{_status!r}")
        if _status == "verified-at-fc4f59e":
            _has_decl = bool(_e.get("declaration") or _cd)
            _has_loc = bool(
                (_e.get("file") and _e.get("line"))
                or re.search(r"Mathlib/[\w/]+\.lean:\d+", _cd))
            if not (_has_decl and _has_loc):
                _t19_bad.append(f"{_e.get('title')}: verified but no "
                                "declaration/file/line")
except OSError as _e:
    _t19_bad.append(f"target-queue.json unreadable: {_e}")
check("T19 target queue disjoint from admitted theorems",
      not _t19_bad, "; ".join(_t19_bad[:6]))

# --- T21: no bare-homepage source URLs (Cycle 24 Inc 3 fix pass) ---
# Gemini's Increment 3 audit (fix B3) caught source records
# pointing at bare homepages instead of the deep document the
# record cites. Every source_url on sources, theorems and
# proofs must be an http(s) URL with a non-root path.
from urllib.parse import urlparse as _urlparse21
_t21_bad = []
def _t21_scan21(_rid, _urls):
    for _u in _urls:
        if not isinstance(_u, str) or not _u:
            _t21_bad.append(f"{_rid}: empty source_url")
            continue
        _p = _urlparse21(_u)
        if _p.scheme not in ("http", "https") \
                or _p.path in ("", "/"):
            _t21_bad.append(
                f"{_rid}: bare-homepage source_url {_u!r}")
for _s21 in m["sources"]:
    _t21_scan21(_s21["id"], [_s21.get("source_url")])
for _coll21 in ("theorems", "proofs"):
    for _r21 in m[_coll21]:
        _t21_scan21(_r21["id"], _r21.get("source_url") or [])
check("T21 no bare-homepage source URLs",
      not _t21_bad, "; ".join(_t21_bad[:6]))

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
    sys.exit(1)
print("RESULT: ALL TESTS PASS")

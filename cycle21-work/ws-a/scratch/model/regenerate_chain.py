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
                     "contributors", "pathways", "concepts", "ai_agents",
                     # Cycle 20: guided paths join the chain as
                     # the 11th collection (appended last, so the
                     # Cycle 19 chain verifies unchanged under the
                     # extended shape — model.get(key, []) = []).
                     "guided_paths")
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
        return ok, detail, "Cycle 20 (11 collections)"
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

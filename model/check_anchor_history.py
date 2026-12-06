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
    # Cycle 13, Gemini Cycle 13 (b): the old guard skipped the
    # prefix check whenever EITHER side was not a list — so a
    # commit that REMOVES tombstone_hashes from the anchor (or
    # sets it to null) silently skipped Rule 4 entirely. A base
    # that pins hashes while the head carries none is now an
    # explicit failure, not a skip.
    base_hashes = base_anchor.get("tombstone_hashes")
    head_hashes = head_anchor.get("tombstone_hashes")
    if isinstance(base_hashes, list) and isinstance(head_hashes, list):
        if head_hashes[:len(base_hashes)] != base_hashes:
            fails.append("tombstone_hashes prefix broken: HEAD hashes do "
                         "not start with the BASE hashes — a tombstone "
                         "was swapped or removed; tombstones are "
                         "append-only")
    elif isinstance(base_hashes, list):
        fails.append("tombstone_hashes missing in HEAD anchor: the BASE "
                     "anchor pins per-tombstone hashes but the HEAD "
                     "anchor carries none (removed or null) — a "
                     "tombstone deletion must fail, never skip Rule 4")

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

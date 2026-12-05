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
     (same chain_cumulative_sha256), the edit was not re-anchored:
     FAIL. A liar who edits the model and leaves the anchor alone is
     caught here even if the in-model chain was re-forged.
  3. If the anchor changed, its prev_chain_cumulative_sha256 (and
     prev_chain_tip_sha256 / prev_chain_length) must equal the BASE
     anchor's values: the anchor is extended, never rewritten.
  4. Manifest counts and chain length are high-water marks: no
     collection count and no chain length may DECREASE base -> HEAD.
     A record removal must go through a dated tombstone record, which
     keeps the record in the collection — so a decrease is a silent
     deletion, and it fails.
  5. If the anchor changed, its model_sha256 must equal the HEAD
     model SHA-256 (rule 1 covers this too, stated twice on purpose).

If the BASE has no anchor file at all (first commit that introduces
one), the history rules are skipped with a note and exit 0 — there
is nothing to pin against yet. The in-model chain itself is checked
by test_model.py (T10/T10f), not here.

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
    """File contents at a git ref, or None if the ref/file is absent."""
    p = subprocess.run(["git", "show", f"{ref}:{rel}"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout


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
    if base_model_path or base_anchor_path:
        base_model_text = (Path(base_model_path).read_text(
            encoding="utf-8") if base_model_path else None)
        base_anchor_text = (Path(base_anchor_path).read_text(
            encoding="utf-8") if base_anchor_path else None)
    else:
        base_model_text = git_show(base_ref, MODEL_REL)
        base_anchor_text = git_show(base_ref, ANCHOR_REL)

    if base_anchor_text is None:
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
    anchor_changed = (base_anchor.get("chain_cumulative_sha256")
                      != head_anchor.get("chain_cumulative_sha256"))

    # Rule 2: model edit without re-anchoring.
    if model_changed and not anchor_changed:
        fails.append(
            "model changed base -> HEAD but the chain anchor did not "
            "change (same chain_cumulative_sha256) — re-anchor with "
            "model/regenerate_chain.py before committing")

    # Rule 3: anchor continuity — extended, never rewritten.
    if anchor_changed:
        for prev_field, base_field in (
                ("prev_chain_cumulative_sha256", "chain_cumulative_sha256"),
                ("prev_chain_tip_sha256", "chain_tip_sha256"),
                ("prev_chain_length", "chain_length")):
            if head_anchor.get(prev_field) != base_anchor.get(base_field):
                fails.append(
                    f"anchor continuity broken: HEAD {prev_field} "
                    f"({head_anchor.get(prev_field)}) != BASE {base_field} "
                    f"({base_anchor.get(base_field)}) — the anchor was "
                    "rewritten instead of extended")

    # Rule 4: manifest counts / chain length are high-water marks.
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

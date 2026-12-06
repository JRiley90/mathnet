#!/usr/bin/env python3
"""MATHNET Cycle 18 — field-value fix for the geometric-series theorem.

Gemini's Cycle 18 verdict (a) found, and Muse verified on disk
(cycle-18-log.md §1): the geometric-series theorem's `field` value is
"Algebra", but the page's area-filter <option> values are
"Number theory", "Geometry" and "Algebra & series" — the filter uses
exact string equality (p.field !== selected), so selecting
"Algebra & series" hides the geometric-series theorem. The sum
theorem already carries "Algebra & series". Fix: set the
geometric-series theorem's field to "Algebra & series".

Run order (Cycle 18 rebuild-from-base, cycle-18-log.md §2):
  1. restore cycle17-work/base-model-cycle16.json + base anchor
  2. python3 cycle17-work/apply_model_edits.py --stage
  3. python3 cycle17-work/apply_model_edits.py --mint <run-json>
  4. python3 cycle18-work/apply_field_fix.py        <- this script
  5. ONE regeneration: model/regenerate_chain.py
       --previous-model cycle17-work/base-model-cycle16.json

This script edits the STAGED model only. It never touches
revision_history (regenerate_chain.py is the only writer) and never
touches the anchor.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MODEL = HERE / "model" / "mathnet-model-v1.json"

TARGET_ID = "MN-THM-000010"
OLD_FIELD = "Algebra"
NEW_FIELD = "Algebra & series"
# The filter <option> values emitted by the generator (verified in
# model/generated-prototype-v17.html and build_prototype.py's field
# comment). The new parity check in test_prototype.py (R15) asserts
# every theorem's field is one of these.
FILTER_OPTIONS = {"Number theory", "Geometry", "Algebra & series"}


def main():
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    thm = next((t for t in m["theorems"] if t["id"] == TARGET_ID), None)
    if thm is None:
        print(f"REFUSING: {TARGET_ID} not in the staged model — "
              "stage+mint must run first.", file=sys.stderr)
        return 1
    if thm.get("field") != OLD_FIELD:
        print(f"REFUSING: {TARGET_ID}.field is "
              f"{thm.get('field')!r}, expected {OLD_FIELD!r} — "
              "the staged state is not the Cycle 17 staging.",
              file=sys.stderr)
        return 1
    if NEW_FIELD not in FILTER_OPTIONS:
        print(f"REFUSING: {NEW_FIELD!r} is not a filter option.",
              file=sys.stderr)
        return 1
    thm["field"] = NEW_FIELD
    # Sanity: after the fix every theorem's field is a filter option.
    bad = [(t["id"], t.get("field")) for t in m["theorems"]
           if t.get("field") not in FILTER_OPTIONS]
    if bad:
        print(f"REFUSING: theorems still outside the filter options: "
              f"{bad}", file=sys.stderr)
        return 1
    MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                     encoding="utf-8")
    print(f"FIELD FIX done — {TARGET_ID}.field: {OLD_FIELD!r} -> "
          f"{NEW_FIELD!r}; all {len(m['theorems'])} theorem fields "
          "now match filter options.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

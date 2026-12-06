#!/usr/bin/env python3
"""Cycle 20b staging: add MN-DEP-000025 (AM-GM -> c-induct).

Gemini Cycle 20 verdict Q1: MN-THM-000015 rendered as an isolated
degree-0 node. The main proof (MN-PRF-000025, the square proof)
does not use induction, but the recorded independent route
MN-PRF-000026 (Cauchy forward-backward induction, 1821) does --
its technique field and every proof step are induction. Model
precedent records route-scoped edges (MN-DEP-000011 for the sqrt2
unique-factorisation route; MN-DEP-000005 for the modern
contradiction telling), so the honest record is a proves_using
edge scoped to MN-PRF-000026.

Writes the edited model to model/mathnet-model-v1.json WITHOUT
hand-bumping anything else; regenerate_chain.py then runs once
with --previous-model cycle20-work/base-model-cycle20.json.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
BASE = ROOT / "cycle20-work" / "base-model-cycle20.json"
BASE_ANCHOR = ROOT / "cycle20-work" / "base-anchor-cycle20.json"
ANCHOR = ROOT / "model" / "chain-anchor.json"

DEP = {
    "id": "MN-DEP-000025",
    "from_id": "MN-THM-000015",
    "from_kind": "theorem",
    "to_id": "c-induct",
    "to_kind": "concept",
    "relationship": "proves_using",
    "date_established": "1821",
    "author": ["MN-CON-000015"],
    "source": "MN-SRC-000042",
    "confidence": "traced",
    "notes": (
        "Route-scoped edge (Cycle 20b, Gemini Cycle 20 verdict Q1). "
        "The main proof (MN-PRF-000025, the square proof "
        "(sqrt(a)-sqrt(b))^2 >= 0) does not use induction. The "
        "recorded independent route MN-PRF-000026 -- Cauchy's "
        "forward-backward induction (Cours d'analyse, 1821, Note "
        "II Theorem 17) -- proves P(2), P(n) => P(2n) and "
        "P(n) => P(n-1), covering every n; its technique is "
        "induction throughout, and its conclusion includes the "
        "two-variable case. Brilliant states the proof in exactly "
        "this form ('We state the proof by Cauchy below' -- "
        "P(2) / P(n)=>P(2n) / P(n)=>P(n-1), 'known as "
        "forward-backward induction'). Same route-scoping pattern "
        "as MN-DEP-000011 (sqrt2 -> FTA via the "
        "unique-factorisation route MN-PRF-000006). The edge "
        "records that a recorded proof of this theorem uses "
        "induction; it does not claim the main proof does."
    ),
    "revision_history": [{
        "version": 1,
        "date": "2026-12-06",
        "by": "MN-AGT-000001",
        "reason": ("Cycle 20b: added answering Gemini's Cycle 20 "
                   "verdict Q1 — AM-GM (MN-THM-000015) rendered "
                   "degree-0 although its recorded Cauchy route "
                   "(MN-PRF-000026) is an induction proof."),
        "changes": "Created.",
    }],
}


def main():
    shutil.copyfile(MODEL, BASE)
    shutil.copyfile(ANCHOR, BASE_ANCHOR)
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    ids = {d["id"] for d in m["dependencies"]}
    if DEP["id"] in ids:
        print("STAGE20B FAIL: MN-DEP-000025 already present",
              file=sys.stderr)
        return 1
    # sanity: the route really is induction, main proof is not
    prfs = {p["id"]: p for p in m["proofs"]}
    assert prfs["MN-PRF-000026"]["theorem_id"] == "MN-THM-000015"
    assert "induction" in prfs["MN-PRF-000026"]["technique"]
    assert "induction" not in prfs["MN-PRF-000025"]["technique"]
    assert not any(d["from_id"] == "MN-THM-000015"
                   for d in m["dependencies"]), \
        "AM-GM already has an edge — Q1 premise changed"
    m["dependencies"].append(DEP)
    MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False)
                     + "\n", encoding="utf-8")
    print(f"staged: dependencies {len(ids)} -> "
          f"{len(m['dependencies'])}; base saved to {BASE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

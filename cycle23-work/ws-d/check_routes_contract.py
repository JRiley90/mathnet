#!/usr/bin/env python3
"""WS-D routes data-contract checker (Cycle 23).

Parses the generated HTML's PROOFS array and asserts every
theorem's `routes` matches the model per
cycle23-work/ws-d/data-contract.md:

  * routes present, one entry per model proof record
  * main route first, then model order
  * verified == (proof verification_status == "verified" AND
    its formalisation record's verification_status == "verified")
  * title/technique/date/mistakes/formalId/steps/ancestry
    titles/resolved author match the model record

Usage:
  python3 cycle23-work/ws-d/check_routes_contract.py \
      [--html model/generated-prototype-v23.html] \
      [--model model/mathnet-model-v1.json]

Exit 0 = contract holds. Exit 1 = violations (listed).
Against a pre-Cycle-23 build (no `routes` key) this FAILs
gracefully with a clear message — that is the expected v22
result, not a crash.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MATHNET = HERE.parent.parent

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def load_proofs(html_path):
    html = Path(html_path).read_text(encoding="utf-8")
    m = re.search(r"var PROOFS = \[(.*?)\n\];", html, re.S)
    if not m:
        raise SystemExit(f"FAIL: no PROOFS array found in {html_path}")
    proofs = json.loads("[" + m.group(1) + "]")
    # v35 lossless interning: expand \u0001<index> refs via
    # INTERNED_STRINGS exactly as the runtime decoder does.
    tm = re.search(r"var INTERNED_STRINGS = (\[.*?\]);\nvar PROOFS", html, re.S)
    if tm:
        table = json.loads(tm.group(1))
        def expand(x):
            if isinstance(x, str):
                if x.startswith("\x01"):
                    idx = int(x[1:])
                    if not 0 <= idx < len(table):
                        raise SystemExit(
                            f"FAIL: intern ref out of range {x!r}")
                    return table[idx]
                return x
            if isinstance(x, list):
                return [expand(y) for y in x]
            if isinstance(x, dict):
                return {k: expand(v) for k, v in x.items()}
            return x
        proofs = expand(proofs)
    return proofs


def expected_routes(model, theorem_id):
    contrib = {c["id"]: c["name"] for c in model["contributors"]}
    fml = {f["id"]: f for f in model["formal_proofs"]}
    recs = [r for r in model["proofs"] if r["theorem_id"] == theorem_id]
    recs.sort(key=lambda r: 0 if r["route_class"] == "main" else 1)
    out = []
    for r in recs:
        f = fml.get(r.get("formalisation"))
        verified = (
            r.get("verification_status") == "verified"
            and f is not None
            and f.get("verification_status") == "verified"
        )
        if isinstance(r["author"], list):
            author = ", ".join(contrib.get(a, a) for a in r["author"])
        else:
            author = "Unknown" if r["author"] == "unknown" else str(r["author"])
        out.append({
            "proofId": r["id"],
            "title": r["title"],
            "routeClass": r["route_class"],
            "technique": r["technique"],
            "author": author,
            "date": r["date"],
            "verified": verified,
            "steps": r["proof"],
            "mistakes": r["mistakes"] or "",
            "ancestry": [a["title"] for a in r["ancestry_logical"]],
            "formalId": r["formalisation"] or None,
            "evidenceNote": "; ".join(
                f"{DIM_LABELS[k]}: {v['value']}"
                for k, v in r["evidence"].items()),
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default=str(
        MATHNET / "model" / "generated-prototype-v22.html"))
    ap.add_argument("--model", default=str(
        MATHNET / "model" / "mathnet-model-v1.json"))
    args = ap.parse_args()

    model = json.loads(Path(args.model).read_text(encoding="utf-8"))
    proofs = load_proofs(args.html)
    by_mn = {p["mnId"]: p for p in proofs}

    failures = []
    missing_routes = [p["mnId"] for p in proofs if "routes" not in p]
    if missing_routes:
        print(f"FAIL: `routes` absent on {len(missing_routes)} of "
              f"{len(proofs)} PROOFS entries (pre-Cycle-23 build?). "
              f"First: {missing_routes[:3]}")
        print("Coordinator: implement p.routes per "
              "cycle23-work/ws-d/data-contract.md, rebuild, re-run.")
        return 1

    total_routes = 0
    for t in model["theorems"]:
        tid = t["id"]
        p = by_mn.get(tid)
        if p is None:
            failures.append(f"{tid}: no PROOFS entry")
            continue
        exp = expected_routes(model, tid)
        got = p["routes"]
        total_routes += len(got)
        if len(got) != len(exp):
            failures.append(
                f"{tid}: routes length {len(got)} != model proofs "
                f"{len(exp)}")
            continue
        if got and got[0].get("routeClass") != "main":
            failures.append(f"{tid}: routes[0] is not the main route")
        for g, e in zip(got, exp):
            for key in ("proofId", "title", "routeClass", "technique",
                        "author", "date", "verified", "steps",
                        "mistakes", "ancestry", "formalId",
                        "evidenceNote"):
                if g.get(key) != e[key]:
                    failures.append(
                        f"{tid}/{e['proofId']}: {key} mismatch "
                        f"(got {g.get(key)!r:.80}, want {e[key]!r:.80})")

    if failures:
        print(f"FAIL: {len(failures)} contract violation(s):")
        for f in failures[:25]:
            print("  -", f)
        if len(failures) > 25:
            print(f"  ... and {len(failures) - 25} more")
        return 1

    multi = sum(1 for t in model["theorems"]
                if len(expected_routes(model, t["id"])) >= 2)
    verified = sum(1 for t in model["theorems"]
                   for r in expected_routes(model, t["id"])
                   if r["verified"])
    print(f"PASS: routes contract holds — {len(proofs)} theorems, "
          f"{total_routes} routes ({multi} theorems with >=2 routes, "
          f"{verified} Lean-verified routes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

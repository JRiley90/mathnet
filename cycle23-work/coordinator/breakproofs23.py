#!/usr/bin/env python3
"""Cycle 23 break-proofs: every new guard must FAIL on a
targeted mutation and pass on the shipped build.

Mutations (each on a scratch copy; shipped files untouched):
  R28a-1 caveat sentence removed -> R28a fails
  R28a-2 bezout->division-algorithm edge removed from EDGES
         -> shipped blastRadius diverges from model BFS
  R28a-3 Collapse all button text removed -> R28a fails
  R28b-1 an unverified route flipped verified:true -> R28b
  R28b-2 a route dropped from a multi-route theorem -> R28b
  R28c-1 Learn link retargeted to MN-THM-999999 -> R28c
  R28c-2 affirmative "human checked" inserted -> R28c
  R28c-3 uncovered symbol added to model text -> R28c
  R28d-1 example attestation confirmed:true -> R28d
  R28d-2 rogue ATT-FAKE.json shipped -> R28d
  R27-1  setAllFieldsCollapsed clusterChange removed
         (call-site count 5 -> 4) -> R27 fails
  T18b-1 Path C EVT step moved before BW -> T18b fails
         (only when EVT admitted)
  T16-1  comp script mutated without re-pin -> T16 fails
  T6a-1  proof dim3 evidence_ref pointed at another
         proof's VRF -> T6a fails (Fix C1, Gemini verdict)

Run after the v23 build:
  python3 cycle23-work/coordinator/breakproofs23.py
Exit 0 iff every mutation is caught by its named guard and
the unmutated build passes those guards.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MODEL = ROOT / "model/mathnet-model-v1.json"
HTML = ROOT / "model/generated-prototype-v23.html"
TEST_PROTO = ROOT / "model/test_prototype.py"
TEST_MODEL = ROOT / "model/test_model.py"

results = []


def record(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + ((" :: " + detail) if detail and not ok else ""))


def run_proto(html_path, model_path):
    r = subprocess.run(
        [sys.executable, str(TEST_PROTO), str(html_path),
         str(model_path)],
        capture_output=True, text=True)
    return r.stdout + r.stderr


def guard_failed(out, guard):
    return bool(re.search(
        r"FAIL\s+" + guard + r"\b", out))


def main():
    if not HTML.exists():
        print("v23 HTML missing — build first")
        sys.exit(1)
    html = HTML.read_text(encoding="utf-8")
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp(prefix="bp23-"))

    def mutated_html(name, transform):
        p = tmp / name
        p.write_text(transform(html), encoding="utf-8")
        return p

    # Baseline: shipped build passes R27/R28a-d.
    base_out = run_proto(HTML, MODEL)
    for g in ("R27", "R28a", "R28b", "R28c", "R28d"):
        record(f"baseline {g} passes",
               not guard_failed(base_out, g)
               and f"PASS {g}" in base_out)

    # R28a-1: caveat removed.
    p = mutated_html("r28a1.html", lambda h: h.replace(
        "Independent proof routes outside the recorded "
        "chain may still exist.", "Routes may exist.", 1))
    record("R28a-1 caveat removal caught",
           guard_failed(run_proto(p, MODEL), "R28a"))

    # R28a-2: drop bezout->division-algorithm from EDGES.
    def drop_edge(h):
        m = re.search(r"var EDGES = (\[.*?\]);", h, re.S)
        edges = json.loads(m.group(1))
        edges = [e for e in edges if not (
            e["from"] == "bezout"
            and e["to"] == "division-algorithm")]
        return h[:m.start(1)] + json.dumps(edges) + h[m.end(1):]
    p = mutated_html("r28a2.html", drop_edge)
    record("R28a-2 EDGES tamper caught",
           guard_failed(run_proto(p, MODEL), "R28a"))

    # R28a-3: Collapse all removed.
    p = mutated_html("r28a3.html", lambda h: h.replace(
        "Collapse all", "Fold all"))
    record("R28a-3 collapse-all removal caught",
           guard_failed(run_proto(p, MODEL), "R28a"))

    # R28b-1: flip an unverified route to verified.
    def flip_route(h):
        m = re.search(r"var PROOFS = \[(.*?)\n\];", h, re.S)
        proofs = json.loads("[" + m.group(1) + "]")
        for pr in proofs:
            for rt in pr.get("routes", []):
                if rt["verified"] is False:
                    rt["verified"] = True
                    return (h[:m.start(1)]
                            + json.dumps(proofs)[1:-1]
                            + h[m.end(1):])
        return h
    p = mutated_html("r28b1.html", flip_route)
    record("R28b-1 false verified flag caught",
           guard_failed(run_proto(p, MODEL), "R28b"))

    # R28b-2: drop a route.
    def drop_route(h):
        m = re.search(r"var PROOFS = \[(.*?)\n\];", h, re.S)
        proofs = json.loads("[" + m.group(1) + "]")
        for pr in proofs:
            if len(pr.get("routes", [])) >= 2:
                pr["routes"] = pr["routes"][:-1]
                break
        return (h[:m.start(1)] + json.dumps(proofs)[1:-1]
                + h[m.end(1):])
    p = mutated_html("r28b2.html", drop_route)
    record("R28b-2 dropped route caught",
           guard_failed(run_proto(p, MODEL), "R28b"))

    # R28c-1: dangling Learn link.
    p = mutated_html("r28c1.html", lambda h: h.replace(
        'data-learn-goto="MN-THM-000025"',
        'data-learn-goto="MN-THM-999999"', 1))
    record("R28c-1 dangling Learn link caught",
           guard_failed(run_proto(p, MODEL), "R28c"))

    # R28c-2: affirmative human-checked claim.
    p = mutated_html("r28c2.html", lambda h: h.replace(
        "do not label the collection",
        "proudly label the collection human checked and "
        "do not label the collection", 1))
    record("R28c-2 affirmative human-checked caught",
           guard_failed(run_proto(p, MODEL), "R28c"))

    # R28c-3: uncovered symbol in model text (scratch model).
    m3 = json.loads(json.dumps(model))
    m3["theorems"][0]["plain"] += " The symbol ∝ appears."
    mp3 = tmp / "model-r28c3.json"
    mp3.write_text(json.dumps(m3, ensure_ascii=False),
                   encoding="utf-8")
    record("R28c-3 uncovered symbol caught",
           guard_failed(run_proto(HTML, mp3), "R28c"))

    # R28d-1/2: attestation mutations (scratch attestations
    # dir swap, restored after).
    att = ROOT / "model/attestations"
    backup = tmp / "attestations-backup"
    shutil.copytree(att, backup)
    try:
        ex = att / "ATT-EXAMPLE.json"
        exj = json.loads(ex.read_text(encoding="utf-8"))
        exj["independent_party_confirmed"] = True
        ex.write_text(json.dumps(exj), encoding="utf-8")
        record("R28d-1 confirmed example caught",
               guard_failed(run_proto(HTML, MODEL), "R28d"))
        shutil.copytree(backup, att, dirs_exist_ok=True)
        (att / "ATT-FAKE.json").write_text(
            json.dumps(exj), encoding="utf-8")
        record("R28d-2 rogue attestation caught",
               guard_failed(run_proto(HTML, MODEL), "R28d"))
    finally:
        shutil.rmtree(att)
        shutil.copytree(backup, att)

    # R27-1: remove one cb.clusterChange(); call site.
    p = mutated_html("r27.html", lambda h: h.replace(
        "cb.clusterChange();", "/* removed */", 1))
    record("R27-1 clusterChange removal caught",
           guard_failed(run_proto(p, MODEL), "R27"))

    # T18b-1: Path C EVT before BW (EVT admitted only).
    gpc = next((g for g in model["guided_paths"]
                if g["id"] == "MN-GP-000003"), None)
    nodes = [s["node"] for s in gpc["steps"]] if gpc else []
    if "MN-THM-000031" in nodes:
        m4 = json.loads(json.dumps(model))
        g4 = next(g for g in m4["guided_paths"]
                  if g["id"] == "MN-GP-000003")
        steps = g4["steps"]
        evt = next(s for s in steps
                   if s["node"] == "MN-THM-000031")
        steps.remove(evt)
        idx = next(i for i, s in enumerate(steps)
                   if s["node"] == "MN-THM-000026")
        steps.insert(idx, evt)
        mp4 = tmp / "model-t18b.json"
        mp4.write_text(json.dumps(m4, ensure_ascii=False),
                       encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(TEST_MODEL), str(mp4)],
            capture_output=True, text=True)
        record("T18b-1 EVT-before-BW caught",
               guard_failed(r.stdout + r.stderr, "T18b"))
    else:
        record("T18b-1 skipped (EVT deferred)", True)

    # T16-1: comp script mutation without re-pin.
    script = ROOT / "model/run_comp_checks.py"
    orig = script.read_bytes()
    try:
        script.write_bytes(orig + b"\n# bp23 mutation\n")
        r = subprocess.run(
            [sys.executable, str(TEST_MODEL), str(MODEL)],
            capture_output=True, text=True)
        record("T16-1 comp script drift caught",
               guard_failed(r.stdout + r.stderr, "T16"))
    finally:
        script.write_bytes(orig)

    # T6a-1 (Fix C1): point MN-PRF-000049's dim3 evidence_ref
    # at MN-VRF-000042 (RH's run, formal_proof_id
    # MN-FML-000041) — a successful run with standard axioms
    # that belongs to a DIFFERENT proof. The tightened T6a
    # must fail it by name; the old T6a passed exactly this
    # shape (MN-PRF-000059 -> MN-VRF-000032).
    m5 = json.loads(json.dumps(model))
    _p5 = next(p for p in m5["proofs"]
               if p["id"] == "MN-PRF-000049")
    _p5["evidence"]["formal_lean_verification"][
        "evidence_ref"] = "MN-VRF-000042"
    mp5 = tmp / "model-t6a.json"
    mp5.write_text(json.dumps(m5, ensure_ascii=False),
                   encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(TEST_MODEL), str(mp5)],
        capture_output=True, text=True)
    _out5 = r.stdout + r.stderr
    record("T6a-1 cross-proof evidence_ref caught",
           guard_failed(_out5, "T6a")
           and "MN-PRF-000049" in _out5
           and "MN-FML-000041" in _out5)

    shutil.rmtree(tmp, ignore_errors=True)
    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)}/{len(results)} "
          "break-proofs caught")
    if bad:
        print("UNCAUGHT: " + ", ".join(bad))
        sys.exit(1)
    print("ALL BREAK-PROOFS CAUGHT")


if __name__ == "__main__":
    main()

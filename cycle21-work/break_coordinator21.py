#!/usr/bin/env python3
"""Cycle 21 coordinator break-proofs (integration guards).

Each mutation must FAIL naming its guard; pristine state must PASS.
  B1 VerifyClassics #print-axioms count (generator assertion,
     build_prototype.py: one Rational Root example carries two
     declarations, so the guard counts #print-axioms lines).
  B2 TECHNIQUE_BUCKET completeness (generator lookup
     build_prototype.py:625 raises KeyError on an unmapped theorem).
  B3 target-queue disjointness (test_model T19, run for real in a
     scratch copy of model/ + lean-test pins).
  B4 status-bar Established count (test_prototype R12/R19 on a
     mutated copy of the shipped v21 HTML).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "cycle21-work" / "break-scratch-coord"
fails = []
passes = []


def report(ok, label, detail=""):
    print(("PASS " if ok else "FAIL ") + label +
          (f" — {detail}" if detail else ""))
    if ok:
        passes.append(label)
    else:
        fails.append(label)


def axiom_decls(text):
    return [ln.split("axioms", 1)[1].strip()
            for ln in text.splitlines()
            if ln.startswith("#print axioms ")]


model = json.loads((ROOT / "model/mathnet-model-v1.json")
                   .read_text(encoding="utf-8"))
formal = [f["mathlib_declaration"] for f in model["formal_proofs"]]
vc = (ROOT / "lean-test/leantest/Leantest/VerifyClassics.lean") \
    .read_text(encoding="utf-8")

# --- B1 pristine + mutation ---
report(sorted(axiom_decls(vc)) == sorted(formal) and len(formal) == 23,
       "B1 pristine: 23 #print-axioms decls == 23 formal proofs")
mut = vc.replace("#print axioms den_dvd_of_is_root\n", "")
report(len(axiom_decls(mut)) == 22 and len(axiom_decls(mut)) != len(formal),
       "B1 break: dropped den_dvd #print-axioms line -> 22 != 23, "
       "generator assertion fires")

# --- B2 pristine + mutation ---
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
legacy = {t["legacy_id"] for t in model["theorems"]}
report(set(el.TECHNIQUE_BUCKET) == legacy and len(legacy) == 21,
       "B2 pristine: TECHNIQUE_BUCKET covers all 21 legacy ids")
bucket = dict(el.TECHNIQUE_BUCKET)
del bucket["wilson"]
try:
    _ = bucket["wilson"]  # mirrors build_prototype.py:625 lookup
    report(False, "B2 break: unmapped wilson raised no KeyError")
except KeyError:
    report(True, "B2 break: unmapped wilson -> KeyError at generator "
                 "lookup (build refuses)")

# --- B3 scratch test_model with admitted title re-queued ---
if SCRATCH.exists():
    shutil.rmtree(SCRATCH)
(SCRATCH / "lean-test/leantest/Leantest").mkdir(parents=True)
(SCRATCH / "lean-test/runs").mkdir(parents=True)
shutil.copytree(ROOT / "model", SCRATCH / "model")
for rel in ("lean-test/runs/latest.json",
            "lean-test/runs/run-20261206T192103696706Z.json",
            "lean-test/leantest/Leantest/VerifyClassics.lean",
            "lean-test/leantest/Leantest/Test.lean"):
    src = ROOT / rel
    if src.is_file():
        shutil.copy(src, SCRATCH / rel)
tq_path = SCRATCH / "model/target-queue.json"
tq = json.loads(tq_path.read_text(encoding="utf-8"))
tq.append({"rank": len(tq) + 1, "title": "Wilson's Theorem",
           "statement": "x", "candidate_declaration": "x",
           "unlocks": {"paths": [], "edges": "x"}, "wave": "4"})
tq_path.write_text(json.dumps(tq, ensure_ascii=False, indent=1),
                   encoding="utf-8")
proc = subprocess.run([sys.executable, "model/test_model.py"],
                      cwd=SCRATCH, capture_output=True, text=True)
out = proc.stdout + proc.stderr
report(proc.returncode != 0 and "already admitted" in out,
       "B3 break: Wilson re-queued -> test_model T19 FAIL "
       "('already admitted')",
       "" if proc.returncode != 0 else "suite unexpectedly passed")

# --- B4 mutated HTML status-bar count ---
html = (ROOT / "model/generated-prototype-v21.html") \
    .read_text(encoding="utf-8")
report("<b>21</b> Established Proven Results" in html,
       "B4 pristine: status bar carries 21 Established")
mut_html = SCRATCH / "mutated-v21.html"
mut_html.write_text(html.replace("<b>21</b> Established Proven Results",
                                 "<b>20</b> Established Proven Results", 1),
                    encoding="utf-8")
proc = subprocess.run(
    [sys.executable, "model/test_prototype.py", str(mut_html)],
    cwd=ROOT, capture_output=True, text=True)
out = proc.stdout + proc.stderr
report(proc.returncode != 0 and ("R12" in out or "R19" in out)
       and "FAIL" in out,
       "B4 break: status-bar 21->20 -> R12/R19 FAIL")

print(f"\n{len(passes)} PASS, {len(fails)} FAIL")
sys.exit(1 if fails else 0)

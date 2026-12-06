#!/usr/bin/env python3
"""Cycle 22 live-fix break-proofs.

Every guard added/changed by the live-fix must FAIL on a
mutated input naming the defect, and PASS on the real input.
Mutations are applied to scratch copies only; canonical files
are SHA-verified untouched at the end.

  BP-1  init-order harness mutations (counter/chips/callback)
  BP-2  R22 docs-URL dot-form regression
  BP-3  R2 bare-8 tightening (banned + lawful controls)
  BP-4  T18b concept-step bypass (old rule passes, new fails)
  BP-5  R27 source-shape fragments
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LF = ROOT / "cycle22-work" / "livefix"
SCRATCH = LF / "scratch"
SCRATCH.mkdir(exist_ok=True)
HTML = ROOT / "model" / "generated-prototype-v22.html"
MODEL = ROOT / "model" / "mathnet-model-v1.json"
HARNESS = LF / "test_init_order.js"

results = []


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def record(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name +
          ((" :: " + detail) if detail else ""))


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       cwd=str(ROOT))
    return r.returncode, r.stdout + r.stderr


def mutate_html(name, old, new, count=1):
    text = HTML.read_text(encoding="utf-8")
    assert text.count(old) >= 1, f"{name}: anchor missing"
    out = SCRATCH / f"{name}.html"
    out.write_text(text.replace(old, new, count), encoding="utf-8")
    return out


def harness_fails_with(path, *needles):
    code, out = run(["node", str(HARNESS), str(path)])
    return code != 0 and all(n in out for n in needles), out


canonical_before = {str(p): sha(p) for p in
                    (HTML, MODEL, ROOT / "model" / "graph_v2.js",
                     ROOT / "model" / "graph_wiring.js",
                     ROOT / "model" / "test_prototype.py",
                     ROOT / "model" / "test_model.py")}

# ---------- BP-1: init-order harness mutations ----------
# M1: drop the cluster-toggle counter refresh (Gemini catch a).
m1 = mutate_html(
    "bp1-m1-no-toggle-refresh",
    "  /* Cycle 22 live-fix (Gemini Cycle 23 catch): a chip/pill\n"
    "     toggle changes the drawn counts, so the \"(Y in collapsed\n"
    "     clusters)\" counter refreshes immediately, not on the\n"
    "     next filter/search event. */\n"
    "  cb.clusterChange();",
    "  /* mutated: toggle refresh removed */")
ok, out = harness_fails_with(
    m1, "FAIL A5 counter refreshes immediately on chip toggle")
record("BP-1 M1 toggle-refresh removal caught", ok,
       "" if ok else out[-400:])

# M2: drop the chips-container re-attach (live defect 2).
m2 = mutate_html(
    "bp1-m2-no-reattach",
    "  if (stage && stage.parentNode && !clustersEl.isConnected)\n"
    "    stage.parentNode.insertBefore(clustersEl, stage.nextSibling);",
    "  /* mutated: re-attach removed */")
ok, out = harness_fails_with(
    m2, "FAIL A3 clusters container connected to document")
record("BP-1 M2 re-attach removal caught", ok,
       "" if ok else out[-400:])

# M3: drop the pre-init readiness null (live defect 1).
m3 = mutate_html(
    "bp1-m3-no-readiness",
    "  if (!layout) return null;\n"
    "  return clusterSummary(pos, NODES, visibleSet, collapsedFields);",
    "  return clusterSummary(pos, NODES, visibleSet, collapsedFields);")
ok, out = harness_fails_with(
    m3, "FAIL A1 counter correct pre-init",
    "Showing 0 of 26 theorems")
record("BP-1 M3 readiness removal caught (counter 0 returns)", ok,
       "" if ok else out[-400:])

# M4: drop the loadLayout refresh notification.
m4 = mutate_html(
    "bp1-m4-no-loadlayout-notify",
    "  /* Cycle 22 live-fix: the layout just became real (pos is\n"
    "     populated), so the drawn counts changed — refresh the\n"
    "     counter now instead of leaving the pre-init value on\n"
    "     screen until the next filter/search interaction. */\n"
    "  cb.clusterChange();",
    "  /* mutated: loadLayout notification removed */")
ok, out = harness_fails_with(
    m4, "FAIL A2 onClusterChange fired on layout load")
record("BP-1 M4 loadLayout notification removal caught", ok,
       "" if ok else out[-400:])

# M5: drop the wiring callback definition.
m5 = mutate_html(
    "bp1-m5-no-callback",
    "window.onClusterChange = function () {\n"
    "  refreshGraphCount();\n"
    "};",
    "/* mutated: onClusterChange removed */")
ok, out = harness_fails_with(
    m5, "FAIL A1b wiring defines onClusterChange")
record("BP-1 M5 callback removal caught", ok,
       "" if ok else out[-400:])

# Control: real HTML passes the harness.
code, out = run(["node", str(HARNESS), str(HTML)])
record("BP-1 control: fixed HTML passes harness",
       code == 0 and "32 passed, 0 failed" in out,
       out.strip().splitlines()[-1] if out.strip() else "")

# ---------- BP-2: R22 docs-URL regression ----------
def proto_check(path, check_id):
    code, out = run([sys.executable, "model/test_prototype.py",
                     str(path)])
    for line in out.splitlines():
        if check_id in line:
            return line.startswith("PASS"), line
    return False, "check line not found"

# Replace EVERY occurrence: the URL appears in both the
# PROOFS data and the Lean Centre queue, and R22's per-FML
# absence check must fire alongside the pattern sweep.
m = mutate_html(
    "bp2-core-dotform",
    "mathlib4_docs/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod",
    "mathlib4_docs/Init.Data.Nat.Div.Basic.html#Nat.div_add_mod",
    count=99)
passed, line = proto_check(m, "R22 View-in-Lean")
record("BP-2 core dot-form docs URL caught by R22",
       not passed and "MN-FML-000026" in line, line[:200])

m = mutate_html(
    "bp2-mathlib-dotform",
    "mathlib4_docs/Mathlib/Data/Nat/Factors.html"
    "#Nat.primeFactorsList_unique",
    "mathlib4_docs/Mathlib.Data.Nat.Factors.html"
    "#Nat.primeFactorsList_unique",
    count=99)
passed, line = proto_check(m, "R22 View-in-Lean")
record("BP-2 Mathlib dot-form docs URL caught by R22",
       not passed and "MN-FML-000006" in line
       and "dot-form" in line, line[:200])

passed, line = proto_check(HTML, "R22 View-in-Lean")
record("BP-2 control: fixed HTML passes R22", passed, line[:120])

# ---------- BP-3: R2 bare-8 tightening ----------
for name, inject, expect_pass in (
        ("bp3-theorem-8-sentence", "Theorem 8.", False),
        ("bp3-theorem-8-7", "Theorem 8.7", False),
        ("bp3-theorem-8-3-lawful", "Theorem 8.3", True),
        ("bp3-theorem-81-lawful", "Theorem 81", True)):
    m = mutate_html(
        name, "Established Proven Results",
        "Established Proven Results (" + inject + ")")
    passed, line = proto_check(m, "R2 0 quarantine")
    record(f"BP-3 R2 {'passes' if expect_pass else 'bans'} "
           f"{inject!r}", passed == expect_pass, line[:200])

# ---------- BP-4: T18b concept-step bypass ----------
def model_check(path, test_py="model/test_model.py"):
    code, out = run([sys.executable, test_py, str(path)])
    for line in out.splitlines():
        if line.startswith(("PASS T18b", "FAIL T18b")):
            return line.startswith("PASS"), line
    return False, "T18b line not found: " + out[-300:]


def mutate_model(name, fn):
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    fn(m)
    out = SCRATCH / f"{name}.json"
    out.write_text(json.dumps(m, ensure_ascii=False),
                   encoding="utf-8")
    return out


def gp(m, gid):
    return next(g for g in m["guided_paths"] if g["id"] == gid)


# M-T1: Well-Ordering -> c-div -> Bézout (no tt edge
# Bézout->Well-Ordering): the exact bypass Gemini named.
def mut_t1(m):
    steps = gp(m, "MN-GP-000002")["steps"]
    steps[2] = {"node": "c-div",
                "note": "mutated: concept replaces Division"}
mt1 = mutate_model("bp4-t1-adjacency-bypass", mut_t1)
passed_new, line_new = model_check(mt1)
passed_old, line_old = model_check(
    mt1, "cycle22-work/livefix/baseline/test_model.py")
record("BP-4 T1 adjacency-across-concept: old T18b passed it "
       "(bypass proven)", passed_old, line_old[:160])
record("BP-4 T1 adjacency-across-concept: new T18b fails it",
       not passed_new and "adjacent theorems" in line_new,
       line_new[:200])

# M-T2: Pythagoras -> c-cont -> √2: tt edge exists but √2 has
# no theorem->concept edge to c-cont.
def mut_t2(m):
    steps = gp(m, "MN-GP-000001")["steps"]
    gp(m, "MN-GP-000001")["steps"] = (
        steps[:2] + [{"node": "c-cont",
                      "note": "mutated: wrong concept bridge"}]
        + steps[4:])
mt2 = mutate_model("bp4-t2-concept-link", mut_t2)
passed, line = model_check(mt2)
record("BP-4 T2 unbacked concept bridge caught",
       not passed and "not a prerequisite concept" in line,
       line[:200])

# M-T3: trailing concept step.
def mut_t3(m):
    gp(m, "MN-GP-000003")["steps"].append(
        {"node": "c-prime", "note": "mutated: trailing concept"})
mt3 = mutate_model("bp4-t3-trailing", mut_t3)
passed, line = model_check(mt3)
record("BP-4 T3 trailing concept caught",
       not passed and "trailing concept" in line, line[:200])

# M-T4: direct adjacency regression (swap Euclid/Bézout).
def mut_t4(m):
    steps = gp(m, "MN-GP-000002")["steps"]
    steps[3], steps[4] = steps[4], steps[3]
mt4 = mutate_model("bp4-t4-direct-swap", mut_t4)
passed, line = model_check(mt4)
record("BP-4 T4 direct adjacency swap caught",
       not passed and "adjacent theorems" in line, line[:200])

passed, line = model_check(MODEL)
record("BP-4 control: canonical model passes T18b", passed,
       line[:120])

# ---------- BP-5: R27 source-shape fragments ----------
m = mutate_html(
    "bp5-callback-renamed",
    "window.onClusterChange = function",
    "window.onClusterChangeRenamed = function")
passed, line = proto_check(m, "R27 Cycle 22 live-fix")
record("BP-5 renamed callback caught by R27", not passed,
       line[:200])

m = mutate_html(
    "bp5-callsite-removed",
    "  cb.clusterChange(); /* auto-expand changed the drawn counts */",
    "  /* mutated: call site removed */")
passed, line = proto_check(m, "R27 Cycle 22 live-fix")
record("BP-5 removed call site caught by R27 (count)",
       not passed and "call sites" in line, line[:200])

passed, line = proto_check(HTML, "R27 Cycle 22 live-fix")
record("BP-5 control: fixed HTML passes R27", passed, line[:120])

# ---------- canonical files untouched ----------
untouched = all(sha(p) == h for p, h in canonical_before.items())
record("Canonical files SHA-unchanged by break-proofs",
       untouched, "")

n_fail = sum(1 for _, ok in results if not ok)
print(f"\nBREAK-PROOFS: {len(results) - n_fail}/{len(results)} "
      f"as expected")
sys.exit(1 if n_fail else 0)

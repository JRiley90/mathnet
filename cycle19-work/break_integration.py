#!/usr/bin/env python3
"""Cycle 19 integration break-proofs: every guard added/changed
by the integration pass (R2 rescope, R12 status-bar/manifesto/
avatar, R14 fragments, R17, R18) must FAIL the suite (naming
the problem) when its invariant is mutated, and the pristine
v19 must PASS. Two inverse cases prove the R2 regex scope:
lawful "Jensen's inequality" / "78.7%" content must still PASS.

HTML cases mutate a copy of the built v19; JSON cases mutate
copies of the three model JSONs in a scratch tree (with the
lean-test/runs/latest.json the suite resolves relative to the
model path). The shipped files are never touched.

Usage: python3 cycle19-work/break_integration.py [html]
(default: model/generated-prototype-v19.html)"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    ROOT / "model" / "generated-prototype-v19.html"
WORK = ROOT / "cycle19-work" / "break-mutant.html"
SCRATCH = ROOT / "cycle19-work" / "break-scratch"
SUITE = ROOT / "model" / "test_prototype.py"

pristine = HTML.read_text(encoding="utf-8")
results = []


def run_suite(html_path, model_path=None):
    cmd = [sys.executable, str(SUITE), str(html_path)]
    if model_path:
        cmd.append(str(model_path))
    r = subprocess.run(cmd, capture_output=True, text=True,
                       cwd=str(ROOT / "model"))
    return r.returncode, r.stdout + r.stderr


def case(name, mutate, expect_substr):
    mutant = mutate(pristine)
    assert mutant != pristine, f"{name}: mutation did not change the HTML"
    WORK.write_text(mutant, encoding="utf-8")
    rc, out = run_suite(WORK)
    named = expect_substr in out
    failed = rc != 0 and "FAIL" in out
    ok = failed and named
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: suite rc={rc}, "
          f"named={named} (looking for {expect_substr!r})")
    if not ok:
        for line in out.splitlines():
            if "FAIL" in line:
                print("   ", line[:220])


def pass_case(name, mutate):
    mutant = mutate(pristine)
    assert mutant != pristine, f"{name}: mutation did not change the HTML"
    WORK.write_text(mutant, encoding="utf-8")
    rc, out = run_suite(WORK)
    ok = rc == 0
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: suite rc={rc} "
          "(pristine-equivalent content must still pass)")
    if not ok:
        for line in out.splitlines():
            if "FAIL" in line:
                print("   ", line[:220])


def json_case(name, which, mutate, expect_substr):
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    (SCRATCH / "model").mkdir(parents=True)
    (SCRATCH / "lean-test" / "runs").mkdir(parents=True)
    for f in ("mathnet-model-v1.json", "research-preprints.json",
              "ai-breakthroughs.json"):
        shutil.copy(ROOT / "model" / f, SCRATCH / "model" / f)
    shutil.copy(ROOT / "lean-test" / "runs" / "latest.json",
                SCRATCH / "lean-test" / "runs" / "latest.json")
    target = SCRATCH / "model" / which
    data = json.loads(target.read_text(encoding="utf-8"))
    mutate(data)
    target.write_text(json.dumps(data), encoding="utf-8")
    rc, out = run_suite(HTML, SCRATCH / "model" / "mathnet-model-v1.json")
    named = expect_substr in out
    failed = rc != 0 and "FAIL" in out
    ok = failed and named
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: suite rc={rc}, "
          f"named={named} (looking for {expect_substr!r})")
    if not ok:
        for line in out.splitlines():
            if "FAIL" in line:
                print("   ", line[:220])


def in_region(html, start_marker, end_marker, old, new):
    a = html.index(start_marker)
    b = html.index(end_marker, a)
    seg = html[a:b]
    assert old in seg, f"region mutation target missing: {old[:60]!r}"
    return html[:a] + seg.replace(old, new, 1) + html[b:]


# --- R2 rescope ---
case("R2 NQE label injected",
     lambda h: h.replace("</main>", "<p>NQE</p></main>", 1),
     "FAIL R2")
case("R2 Jensen stability injected",
     lambda h: h.replace("</main>", "<p>Jensen stability</p></main>", 1),
     "FAIL R2")
case("R2 Theorem 8.7 injected",
     lambda h: h.replace("</main>", "<p>Theorem 8.7</p></main>", 1),
     "FAIL R2")
pass_case("R2 scope: Jensen's inequality stays lawful",
          lambda h: in_region(h, 'id="view-lab"', 'id="view-ai"',
                              "How the paper proves it",
                              "How the paper proves it (Jensen's "
                              "inequality, 78.7%)"))

# --- R12 status bar / manifesto / avatar ---
case("R12 evidence depth altered",
     lambda h: h.replace("4.1 of 5 layers", "4.2 of 5 layers", 1),
     "status bar missing derived item")
case("R12 last-verification altered",
     lambda h: h.replace("1:42pm UTC", "1:43pm UTC", 1),
     "status bar missing derived item")
case("R12 manifesto altered",
     lambda h: h.replace("earn the right to glow",
                         "earn the right to shine", 1),
     "manifesto text missing or altered")
case("R12 avatar duplicated",
     lambda h: h.replace('class="banzai-avatar"',
                         'class="banzai-avatar" style="background-image:'
                         'url(data:image/webp;base64,AAAA)"', 1),
     "avatar data URI embedded")
case("R12 subtitle altered",
     lambda h: h.replace("A living map of only what has been proven.",
                         "A living map of proven mathematics.", 1),
     "subtitle 'A living map of only what has been proven.' missing")

# --- R14 fragments ---
case("R14 labFilter removed",
     lambda h: h.replace("function labFilter(", "function labFilterX(", 1),
     "FAIL R14")
case("R14 aria-current removed",
     lambda h: h.replace("aria-current", "aria-curernt"),
     "FAIL R14")

# --- R17 ---
case("R17 banner altered",
     lambda h: in_region(h, 'id="view-lab"', 'id="view-ai"',
                         "NOT HUMAN-REFEREED", "NOT REVIEWED"),
     "lab banner text missing/altered")
case("R17 RL-036 chip flipped",
     lambda h: in_region(h, 'id="lab-RL-036"', 'id="lab-RL-037"',
                         "Present — does not compile as published",
                         "Compiled"),
     "FAIL R17")
case("R17 lab strip count altered",
     lambda h: h.replace("<b>39</b> preprints", "<b>40</b> preprints", 1),
     "lab strip missing")
case("R17 quarantine token in lab",
     lambda h: in_region(h, 'id="view-lab"', 'id="view-ai"',
                         "How to check this", "How to check this (NQE)"),
     "quarantine regex")
case("R17 lab card deleted",
     lambda h: re.sub(r'<article class="lab-card" id="lab-RL-005".*?</article>',
                      "", h, count=1, flags=re.S),
     "lab cards rendered")
json_case("R17 human_refereed flipped", "research-preprints.json",
          lambda d: d["items"][0]["verification"].update(
              {"human_refereed": True}),
          "human_refereed is not false")
json_case("R17 RL id in canonical model", "mathnet-model-v1.json",
          lambda d: d["theorems"][0].update(
              {"title": d["theorems"][0]["title"] + " RL-001"}),
          "canonical model references an RL id")

# --- R18 ---
case("R18 bubble text altered",
     lambda h: in_region(h, 'id="ai-AI-004"', 'id="ai-AI-005"',
                         "taught machines to see", "taught machines to hear"),
     "rendered bubble != banzai_line")
case("R18 bubble digit added",
     lambda h: in_region(h, 'id="ai-AI-004"', 'id="ai-AI-005"',
                         "never the same.", "never the same in 2012."),
     "FAIL R18")
case("R18 proof language injected",
     lambda h: in_region(h, 'id="view-ai"', "<footer>",
                         "Why it matters", "Why it matters (Lean-verified)"),
     "breakthrough section contains")
case("R18 caveats removed",
     lambda h: re.sub(r'<div class="ai-caveats">.*?</div>', "", h,
                      count=1, flags=re.S),
     "caveats not rendered")
json_case("R18 corroborating URL duplicated", "ai-breakthroughs.json",
          lambda d: d[0]["corroborating_source"].update(
              {"url": d[0]["primary_source"]["url"]}),
          "source URLs missing/not distinct")
json_case("R18 source_ref broken", "ai-breakthroughs.json",
          lambda d: d[0]["key_numbers"][0].update(
              {"source_ref": "additional_sources[9]"}),
          "unresolved")
json_case("R18 status out of enum", "ai-breakthroughs.json",
          lambda d: d[0].update({"status": "verified"}),
          "not in enum")

print()
bad = [n for n, ok in results if not ok]
print(f"{len(results) - len(bad)}/{len(results)} break cases behaved")
if bad:
    print("MISBEHAVED:", bad)
    sys.exit(1)
print("ALL BREAK-PROOFS PASS")

#!/usr/bin/env python3
"""Cycle 19 live-fix break-proofs, Gemini hardening (ii) R18
exact-token digit check: a banzai_line digit must be an exact
token of key_numbers, not merely a substring.

Cases (scratch model tree + matching HTML bubble mutation, so
only the digit check can fail):
  1. AI-004 banzai_line gains "12" — a substring of the sourced
     token "2012" but not itself a token. The old substring
     check passed this; the token-set check must FAIL.
  2. AI-004 banzai_line gains "7" — wholly unsourced -> FAIL.
  3. Positive control: AI-004 banzai_line gains "2012" — an
     exact sourced token -> suite still PASSES.
  4. Pristine scratch tree -> PASS.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "model" / "generated-prototype-v19.html"
SCRATCH = ROOT / "cycle19-work" / "break-scratch-livefix"
SUITE = ROOT / "model" / "test_prototype.py"

pristine = HTML.read_text(encoding="utf-8")
results = []


def run_suite(html_path, model_path):
    r = subprocess.run([sys.executable, str(SUITE), str(html_path),
                        str(model_path)],
                       capture_output=True, text=True,
                       cwd=str(ROOT / "model"))
    return r.returncode, r.stdout + r.stderr


def make_scratch():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    (SCRATCH / "model").mkdir(parents=True)
    (SCRATCH / "lean-test" / "runs").mkdir(parents=True)
    for name in ("mathnet-model-v1.json", "research-preprints.json",
                 "ai-breakthroughs.json"):
        shutil.copy(ROOT / "model" / name, SCRATCH / "model" / name)
    shutil.copy(ROOT / "lean-test" / "runs" / "latest.json",
                SCRATCH / "lean-test" / "runs" / "latest.json")
    # R9 hashes the pipeline files named in the model
    # environment from disk — copy them so a pristine scratch
    # tree passes the whole suite.
    _model = json.loads((ROOT / "model" / "mathnet-model-v1.json")
                        .read_text(encoding="utf-8"))
    for _rel in (_model["environment"]["verify_file"],
                 _model["environment"]["test_file"]):
        _dst = SCRATCH / _rel
        _dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / _rel, _dst)
    return SCRATCH / "model" / "mathnet-model-v1.json"


def mutate_case(name, new_line, expect_fail, expect_substr=""):
    model_path = make_scratch()
    ai_path = SCRATCH / "model" / "ai-breakthroughs.json"
    ai = json.loads(ai_path.read_text(encoding="utf-8"))
    entry = next(e for e in ai if e["id"] == "AI-004")
    old_line = entry["banzai_line"]
    entry["banzai_line"] = new_line
    ai_path.write_text(json.dumps(ai, ensure_ascii=False, indent=1),
                       encoding="utf-8")
    html = pristine.replace(
        f'<div class="speech-bubble"><p>{old_line}</p></div>',
        f'<div class="speech-bubble"><p>{new_line}</p></div>')
    assert html != pristine, f"{name}: bubble mutation did not apply"
    html_path = SCRATCH / "mutant.html"
    html_path.write_text(html, encoding="utf-8")
    rc, out = run_suite(html_path, model_path)
    if expect_fail:
        ok = rc != 0 and expect_substr in out
    else:
        ok = rc == 0 and "RESULT: ALL CHECKS PASS" in out
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: suite rc={rc}"
          + (f", named={expect_substr in out}" if expect_fail else ""))
    if not ok:
        for line in out.splitlines():
            if "FAIL" in line:
                print("   ", line[:240])


_ai = json.loads((ROOT / "model" / "ai-breakthroughs.json")
                 .read_text(encoding="utf-8"))
_e4 = next(e for e in _ai if e["id"] == "AI-004")
_kn = " ".join(str(k.get("label", "")) + " " + str(k.get("value", ""))
               for k in _e4["key_numbers"])
_tokens = set(re.findall(r"\d[\d,.]*", _kn))
assert "2012" in _tokens and "12" not in _tokens and "7" not in _tokens, \
    f"AI-004 token preconditions unmet: {_tokens}"
_base = _e4["banzai_line"]

mutate_case("substring digit '12' (of sourced '2012')",
            _base + " All 12 of them.", True,
            "banzai_line digit 12 not in key_numbers")
mutate_case("unsourced digit '7'",
            _base + " All 7 of them.", True,
            "banzai_line digit 7 not in key_numbers")
mutate_case("exact sourced token '2012' (positive control)",
            _base + " That was 2012.", False)

model_path = make_scratch()
rc, out = run_suite(HTML, model_path)
ok = rc == 0 and "RESULT: ALL CHECKS PASS" in out
results.append(("pristine scratch tree passes", ok))
print(f"{'PASS' if ok else 'FAIL'}  pristine scratch tree passes: rc={rc}")

bad = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(bad)}/{len(results)} break-proofs pass")
sys.exit(1 if bad else 0)

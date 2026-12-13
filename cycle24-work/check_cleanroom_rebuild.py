#!/usr/bin/env python3
"""Clean-room rebuild gate (RSI: CI-ENVIRONMENT PATH ASSUMPTION).

Failure class (11 Dec 2026, CI run #98): the generator baked in a
VM-only filesystem path (workspace/your_files/...), so every local
check passed while a clean CI checkout died at open(TEMPLATE).
Local-green proved nothing about the runner environment.

Gate: simulate the CI runner layout in a temp dir —

    <tmp>/work/mathnet/mathnet/   <- repo-only copy
    <tmp>/work/your_files/...     <- materialised by
                                     materialize_ci_template.py,
                                     exactly as the workflow does

— then run model/check_committed_html.py inside the copy. PASS only
if it prints RESULT: FRESH (byte rebuild cmp-identical to the
committed HTML) in that clean room. The copy excludes __pycache__
and .tmp build artefacts; nothing outside the repo copy is read
except the materialised template (which comes from repo bytes).

Sabotage proof (--sabotage): rewrite the copy's build_prototype.py
TEMPLATE to a nonexistent path; the gate MUST then FAIL. A gate
that passes under sabotage is vacuous and this script exits 1.

Usage:
    python3 check_cleanroom_rebuild.py            # gate run
    python3 check_cleanroom_rebuild.py --sabotage # expect FAIL
    python3 check_cleanroom_rebuild.py --self-test
        # run both; PASS only if clean=PASS and sabotage=FAIL

Exit 0 on PASS, 1 on FAIL.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent          # cycle24-work/
ROOT = HERE.parent                               # repo root

COPY_DIRS = ("model",)
# lean-test/ is gigabytes of .olean cache on the operator VM; the
# build only reads lean-test/runs/latest.json (+ the run file it
# names). Copy just runs/ — that is also all CI needs for the
# freshness step (the workflow's pipeline unit suite runs from the
# full checkout, but this gate simulates the freshness rebuild).
# cycle24-work/ carries 440MB of logs/exports; the rebuild needs
# only base-template/ + the materialise script from it.
IGNORE = shutil.ignore_patterns("__pycache__", "*.tmp", "*.pyc",
                                "*.olean")


def build_cleanroom(sabotage) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="mathnet-cleanroom-"))
    repo = tmp / "work" / "mathnet" / "mathnet"
    repo.mkdir(parents=True)
    for d in COPY_DIRS:
        shutil.copytree(ROOT / d, repo / d, ignore=IGNORE)
    cw = repo / "cycle24-work"
    cw.mkdir()
    shutil.copytree(ROOT / "cycle24-work" / "base-template",
                    cw / "base-template", ignore=IGNORE)
    for f in ("check_cleanroom_rebuild.py",):
        shutil.copyfile(ROOT / "cycle24-work" / f, cw / f)
    (repo / "lean-test").mkdir()
    shutil.copytree(ROOT / "lean-test" / "runs",
                    repo / "lean-test" / "runs", ignore=IGNORE)
    # The build also reads lean-test/Test.lean and the
    # VerifyClassics examples from
    # lean-test/leantest/Leantest/VerifyClassics.lean (sources
    # only; the .olean/.lake caches beside them are not read).
    for f in (ROOT / "lean-test").iterdir():
        if f.is_file():
            shutil.copyfile(f, repo / "lean-test" / f.name)
    (repo / "lean-test" / "leantest").mkdir()
    shutil.copytree(ROOT / "lean-test" / "leantest" / "Leantest",
                    repo / "lean-test" / "leantest" / "Leantest",
                    ignore=IGNORE)
    if sabotage == "no-template":
        for _t in (cw / "base-template").iterdir():
            if _t.is_file():
                _t.unlink()
    if sabotage is True:
        bp = repo / "model" / "build_prototype.py"
        src = bp.read_text(encoding="utf-8")
        # RSI-47 (U2): TEMPLATE resolves repo-local first.
        # Sabotage breaks the repo-local path; the
        # your_files fallback does not exist in the clean
        # room, so the build must fail.
        needle = ('_REPO_TEMPLATE = (_HERE.parent / '
                  '"cycle24-work" / "base-template"')
        assert needle in src, "sabotage needle not found"
        bp.write_text(src.replace(
            needle,
            '_REPO_TEMPLATE = (_HERE.parent / '
            '"cycle24-work" / "base-template-gone"'),
            encoding="utf-8")
    return repo


def run_gate(sabotage) -> bool:
    repo = build_cleanroom(sabotage)
    try:
        # RSI-47: no materialisation bridge — the build
        # resolves the repo-local template directly.
        chk = subprocess.run(
            [sys.executable, "model/check_committed_html.py"],
            capture_output=True, text=True, cwd=str(repo))
        print(chk.stdout, end="")
        if chk.returncode != 0 or "RESULT: FRESH" not in chk.stdout:
            print(chk.stderr, end="", file=sys.stderr)
            print("CLEANROOM GATE FAIL: committed-HTML freshness "
                  "did not pass in clean room")
            return False
        print("CLEANROOM GATE PASS: repo-only copy rebuilds "
              "byte-identical (RESULT: FRESH)")
        return True
    finally:
        shutil.rmtree(repo.parent.parent.parent, ignore_errors=True)


def main() -> int:
    args = sys.argv[1:]
    if "--self-test" in args:
        clean_ok = run_gate(sabotage=False)
        print("--- sabotage run (gate must FAIL) ---")
        sabotage_ok = run_gate(sabotage=True)
        print("--- no-template run (gate must FAIL) ---")
        notpl_ok = run_gate(sabotage="no-template")
        if clean_ok and not sabotage_ok and not notpl_ok:
            print("CLEANROOM SELF-TEST 3/3 PASS: clean=PASS, "
                  "sabotage=FAIL, no-template=FAIL "
                  "(gate is non-vacuous)")
            return 0
        print(f"CLEANROOM SELF-TEST FAIL: clean={clean_ok} "
              f"sabotage_passed={sabotage_ok} "
              f"no_template_passed={notpl_ok}")
        return 1
    if "--sabotage" in args:
        return 0 if run_gate(sabotage=True) else 1
    return 0 if run_gate(sabotage=False) else 1


if __name__ == "__main__":
    sys.exit(main())

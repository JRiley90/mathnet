#!/usr/bin/env python3
"""MATHNET committed-HTML freshness check (Cycle 6, MN-BL-13 precursor;
Cycle 8: default output is v10, and the banner wording rule is now
per-result — R9 in test_prototype.py. Cycle 10: default output is
v11; R9 now also asserts the banner result/timestamp groups and
the dim3 lawfulness of a FAIL banner. Cycle 12: default output is
v12. Cycle 14: default output is v14 (Euclid's lemma admitted).
Cycle 17: default output is v17 (Wave 1 completion code + test work;
the two theorem admissions land once the Lean pipeline re-runs).
Cycle 24: default output is v24 (copyright/licence footer +
public proof submission channel; model untouched).

Checks that the COMMITTED generated prototype HTML on disk is fresh:
its footer latest-Lean-run line matches lean-test/runs/latest.json
exactly (result + run file + run_finished_utc + SHA prefix, banner
iff FAIL/ERROR with the result wording — R9 in test_prototype.py)
and the whole generated suite passes on it.

  python3 check_committed_html.py [generated-prototype-v17.html]

Exit 0 only if fresh; exit 1 otherwise, with the failing check
named. Pre-commit / CI-ready: a hook or workflow can run this
script before a commit or push. CI runs this script on every push
(backlog item MN-BL-13, live since Cycle 8, first green run #9 on
6 Dec 2026).

No model file, prototype HTML or GitHub state is changed by this
script — it only reads them and runs test_prototype.py.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v25.html"

# A path given on the command line is taken as given (relative to the
# caller's working directory, exactly as typed — the workflow passes
# "model/generated-prototype-v12.html" from the repo root). A bare
# filename with no directory part falls back to this script's own
# directory, so a bare `python3 check_committed_html.py` still finds
# the committed prototype. (Cycle 12 shipped HERE / HTML
# unconditionally, which doubled the directory — model/model/... —
# and failed CI run #8 while the local FRESH check, run without the
# argument, passed.)
_given = Path(HTML)
# Resolve to an ABSOLUTE path: the generated suite below is run with
# cwd=model/, so a relative path would be re-resolved against model/
# and break (that is what CI run #8 hit inside test_prototype.py even
# after this script found the file).
html_path = (_given.resolve() if _given.is_file()
             else (HERE / HTML).resolve())
if not html_path.is_file():
    print(f"FAIL committed HTML not found: {html_path}")
    sys.exit(1)

latest_path = HERE.parent / "lean-test" / "runs" / "latest.json"
try:
    latest = json.loads(latest_path.read_text(encoding="utf-8"))
except (OSError, ValueError) as exc:
    print(f"FAIL latest.json unreadable ({latest_path}): {exc}")
    sys.exit(1)
print(f"latest.json: {latest.get('result')} — "
      f"{latest.get('run_file')} "
      f"({latest.get('run_finished_utc')})")

suite = subprocess.run([sys.executable, "test_prototype.py", str(html_path)],
                       capture_output=True, text=True, cwd=str(HERE))
print(suite.stdout, end="")
if suite.returncode != 0:
    print(suite.stderr, end="", file=sys.stderr)
    print("RESULT: STALE — committed HTML fails the generated suite; "
          "regenerate with build_prototype.py before committing.")
    sys.exit(1)
print(f"RESULT: FRESH — {HTML} matches the model and latest.json.")

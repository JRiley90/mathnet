#!/usr/bin/env python3
"""Materialise the legacy base-template path for clean checkouts.

CI fix (11 Dec 2026, run #98): model/build_prototype.py resolves its
TEMPLATE as

    (model/../../../your_files/mathnet-mathematical-intelligence-network/
     mathnet-mathematical-intelligence-network.html).resolve()

That export path exists only on the operator VM, so a clean CI
checkout died at open(TEMPLATE) with FileNotFoundError in the
"Committed HTML freshness" step. Fix U1-3 put a byte-identical copy
of the template in the repo at
cycle24-work/base-template/mathnet-mathematical-intelligence-network.html
(SHA-256 27bc06eb...).

Why not just repoint build_prototype.py at the repo-local copy? The
RSI-14 build marker hashes build_prototype.py's own bytes, so any
source edit moves the marker and changes the generated HTML bytes —
voiding the Gemini clearance on the shipped build (20cdaa82...). The
repo-local TEMPLATE resolution therefore lands with the U2 build,
where the marker moves anyway. Until then, this script bridges the
gap honestly: it copies the REPO-LOCAL template bytes to the legacy
path the generator expects, so CI rebuilds from exactly the template
bytes committed in the repo — never from VM-only state.

Behaviour:
  * Computes the legacy path exactly as build_prototype.py does
    (relative to model/, then resolved).
  * If the legacy file already exists: verifies its SHA-256 equals
    the repo-local template's; mismatch FAILS LOUDLY (exit 1) —
    a divergent VM export must never silently feed a build.
  * If absent: creates the directory and copies the repo-local
    template there, then verifies the copy's SHA-256.
  * Never overwrites an existing file.

Used by: .github/workflows (before the freshness step) and
cycle24-work/check_cleanroom_rebuild.py (runner simulation).
Exit 0 on success; exit 1 with the failing condition named.
"""
import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # cycle24-work/
ROOT = HERE.parent                               # repo root
MODEL_DIR = ROOT / "model"
REPO_TEMPLATE = (HERE / "base-template"
                 / "mathnet-mathematical-intelligence-network.html")
EXPECTED_SHA = ("27bc06eb66b7d63bf6ff1d32d5c66e45739c51429fde4ba5"
                "13ffc411e652c29a")
LEGACY = (MODEL_DIR / "../../../your_files"
          "/mathnet-mathematical-intelligence-network"
          "/mathnet-mathematical-intelligence-network.html").resolve()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    if not REPO_TEMPLATE.is_file():
        print(f"FAIL repo-local template missing: {REPO_TEMPLATE}")
        return 1
    repo_sha = sha256(REPO_TEMPLATE)
    if repo_sha != EXPECTED_SHA:
        print(f"FAIL repo-local template SHA {repo_sha} != "
              f"pinned {EXPECTED_SHA}")
        return 1
    if LEGACY.is_file():
        legacy_sha = sha256(LEGACY)
        if legacy_sha != repo_sha:
            print(f"FAIL legacy template at {LEGACY} has SHA "
                  f"{legacy_sha}, repo-local is {repo_sha} — "
                  "divergent template must never feed a build")
            return 1
        print(f"PASS template already materialised: {LEGACY} "
              f"(SHA-256 {repo_sha})")
        return 0
    LEGACY.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REPO_TEMPLATE, LEGACY)
    copied_sha = sha256(LEGACY)
    if copied_sha != repo_sha:
        print(f"FAIL materialised copy SHA {copied_sha} != "
              f"repo-local {repo_sha}")
        return 1
    print(f"PASS template materialised: {REPO_TEMPLATE} -> "
          f"{LEGACY} (SHA-256 {copied_sha})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

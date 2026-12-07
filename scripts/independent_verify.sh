#!/usr/bin/env bash
# MATHNET — turnkey independent Lean replay (Cycle 23, MN-BL-11).
#
# Re-runs the exact Lean verification MATHNET's Established
# collection rests on (lean-test/leantest/Leantest/
# VerifyClassics.lean against the pinned Mathlib revision) and
# writes a machine-readable attestation to model/attestations/.
# The attestation is what earns evidence layer L4 (Independent
# re-verification) — but only after MATHNET maintainers confirm
# the reviewer is genuinely independent and record that
# confirmation in the attestation (see model/attestations/
# README.md). This script NEVER marks a run as confirmed:
# independent_party_confirmed is always false in its output.
# Runs by MATHNET's own builders (Muse, Gemini) are test runs,
# never independent verification.
#
# Failures are preserved, not hidden (Directive v2.0): a failed
# replay still writes an attestation with result FAIL and an
# error excerpt, and the script exits 1.
set -euo pipefail

usage() {
  cat <<'EOF'
MATHNET independent Lean replay — produce an L4 attestation

Usage:
  bash scripts/independent_verify.sh ["Your name / affiliation"]
  bash scripts/independent_verify.sh --help

The optional argument is recorded as verifier_identity in the
attestation (default: anonymous-external-verifier). Run it from
the repository root or from scripts/ — paths resolve from the
script's own location.

What it does:
  1. Hashes model/mathnet-model-v1.json and
     lean-test/leantest/Leantest/VerifyClassics.lean (SHA-256).
  2. Records the Lean version (lake env lean --version).
  3. Replays the verification:
       (cd lean-test/leantest && lake env lean Leantest/VerifyClassics.lean)
  4. Parses the #print axioms report and checks every
     declaration's axioms are within {propext, Classical.choice,
     Quot.sound}, with no sorry / sorryAx anywhere, and that the
     report covers exactly the declarations VerifyClassics.lean
     asks about.
  5. Writes model/attestations/ATT-<UTC>.json (schema_version 1)
     and prints its path.

Prerequisites: bash, python3, and the pinned Lean toolchain
(Lean 4.36.0, Mathlib v4.36.0 rev fc4f59e) via lake/elan, with
the leantest project's Mathlib cache available (prebuilt .lake
cache, or run `lake exe cache get` in lean-test/leantest first).
If lake is not on PATH but ~/.elan/bin/lake exists, the script
uses it and says so.

Result PASS requires ALL of: Lean exit 0; verify-file SHA-256
equal to the pin in the model; Lean version matching the pinned
toolchain; complete axiom report; standard axioms only.
Anything else writes a FAIL attestation (failures are preserved)
and exits 1.

After a PASS, send the attestation JSON to the MATHNET
maintainers. L4 is earned only once they verify your
independence out-of-band and commit the attestation with
independent_party_confirmed=true plus confirmed_by/confirmed_at.
Full flow: model/attestations/README.md

Exit codes: 0 = PASS attestation written; 1 = FAIL attestation
written; 2 = could not run at all (e.g. python3 missing).
EOF
}

case "${1:-}" in
  -h|--help) usage; exit 0 ;;
esac
if [ "$#" -gt 1 ]; then
  echo "error: expected at most one argument (verifier identity)" >&2
  usage >&2
  exit 2
fi
VERIFIER_IDENTITY="${1:-anonymous-external-verifier}"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname -- "$SCRIPT_DIR")"
MODEL="$ROOT/model/mathnet-model-v1.json"
VERIFY_REL="lean-test/leantest/Leantest/VerifyClassics.lean"
VERIFY="$ROOT/$VERIFY_REL"
LAKE_DIR="$ROOT/lean-test/leantest"
ATT_DIR="$ROOT/model/attestations"

echo "MATHNET independent replay"
echo "  repository root : $ROOT"
echo "  model           : $MODEL"
echo "  verify file     : $VERIFY"
echo "  verifier        : $VERIFIER_IDENTITY"

if ! command -v python3 >/dev/null 2>&1; then
  echo "error: python3 not found — it is required to parse the" >&2
  echo "axiom report and write the attestation JSON." >&2
  exit 2
fi

if ! command -v lake >/dev/null 2>&1; then
  if [ -x "$HOME/.elan/bin/lake" ]; then
    export PATH="$HOME/.elan/bin:$PATH"
    echo "  note: lake not on PATH; using $HOME/.elan/bin/lake"
  fi
fi

sha256_of() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"
  fi
}

START_EPOCH="$(date +%s)"
LOG="$(mktemp "${TMPDIR:-/tmp}/mathnet-replay.XXXXXX.log")"
trap 'rm -f "$LOG"' EXIT

PREFLIGHT_ERROR=""
MODEL_SHA=""
VERIFY_SHA=""
LEAN_VERSION=""
LEAN_EXIT="not-run"

if [ -f "$MODEL" ]; then
  MODEL_SHA="$(sha256_of "$MODEL")"
else
  PREFLIGHT_ERROR="model file not found: $MODEL"
fi
if [ -f "$VERIFY" ]; then
  VERIFY_SHA="$(sha256_of "$VERIFY")"
elif [ -z "$PREFLIGHT_ERROR" ]; then
  PREFLIGHT_ERROR="verify file not found: $VERIFY"
fi
if [ ! -d "$LAKE_DIR" ] && [ -z "$PREFLIGHT_ERROR" ]; then
  PREFLIGHT_ERROR="lake project not found: $LAKE_DIR"
fi
if ! command -v lake >/dev/null 2>&1 && [ -z "$PREFLIGHT_ERROR" ]; then
  PREFLIGHT_ERROR="lake not found on PATH or in ~/.elan/bin (install elan + Lean 4.36.0)"
fi

if [ -z "$PREFLIGHT_ERROR" ]; then
  set +e
  LEAN_VERSION="$(cd "$LAKE_DIR" && lake env lean --version 2>&1 | head -n 1)"
  VERSION_EXIT=$?
  set -e
  if [ "$VERSION_EXIT" -ne 0 ] || [ -z "$LEAN_VERSION" ]; then
    PREFLIGHT_ERROR="lake env lean --version failed in $LAKE_DIR (is the Mathlib cache present? try: cd lean-test/leantest && lake exe cache get)"
    LEAN_VERSION=""
  fi
fi

if [ -z "$PREFLIGHT_ERROR" ]; then
  echo "  lean            : $LEAN_VERSION"
  echo "  replaying       : (cd lean-test/leantest && lake env lean Leantest/VerifyClassics.lean)"
  set +e
  (cd "$LAKE_DIR" && lake env lean Leantest/VerifyClassics.lean) >"$LOG" 2>&1
  LEAN_EXIT=$?
  set -e
  echo "  lean exit code  : $LEAN_EXIT"
fi

GIT_COMMIT="$(git -C "$ROOT" rev-parse HEAD 2>/dev/null || echo "no-git")"

rc=0
VERIFIER_IDENTITY="$VERIFIER_IDENTITY" \
MODEL_PATH="$MODEL" VERIFY_PATH="$VERIFY" ATT_DIR="$ATT_DIR" \
MODEL_SHA="$MODEL_SHA" VERIFY_SHA="$VERIFY_SHA" \
LEAN_VERSION="$LEAN_VERSION" LEAN_EXIT="$LEAN_EXIT" \
LOG_PATH="$LOG" PREFLIGHT_ERROR="$PREFLIGHT_ERROR" \
GIT_COMMIT="$GIT_COMMIT" START_EPOCH="$START_EPOCH" \
python3 - <<'PYEOF' || rc=$?
import json
import os
import platform
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NAME = r"([\w.]+(?:'[\w.]*)*)"
DEPENDS_RE = re.compile(r"'" + NAME + r"'\s+depends on axioms:\s*\[([^\]]*)\]")
NONE_RE = re.compile(r"'" + NAME + r"'\s+does not depend on any axioms")
EXPECTED_RE = re.compile(r"^#print axioms\s+(\S+)\s*$", re.M)

model_path = Path(os.environ["MODEL_PATH"])
verify_path = Path(os.environ["VERIFY_PATH"])
att_dir = Path(os.environ["ATT_DIR"])
log_path = Path(os.environ["LOG_PATH"])
preflight = os.environ.get("PREFLIGHT_ERROR", "")
lean_exit = os.environ.get("LEAN_EXIT", "not-run")
lean_version = os.environ.get("LEAN_VERSION", "")
verify_sha = os.environ.get("VERIFY_SHA", "")
start_epoch = float(os.environ["START_EPOCH"])

reasons = []
if preflight:
    reasons.append(preflight)

# Pins from the model (the replay must match what MATHNET ships).
pinned_sha = pinned_rev = pinned_toolchain = None
try:
    env = json.loads(model_path.read_text(encoding="utf-8"))["environment"]
    pinned_sha = env.get("verify_file_sha256")
    pinned_rev = env.get("mathlib_rev")
    pinned_toolchain = env.get("lean_toolchain")
except Exception as exc:  # unreadable model: FAIL, preserved
    reasons.append(f"could not read pins from model: {exc}")

if pinned_sha and verify_sha != pinned_sha:
    reasons.append(
        f"verify file SHA-256 {verify_sha or '(missing)'} does not "
        f"match the model pin {pinned_sha} — this replay ran on a "
        f"different VerifyClassics.lean than MATHNET ships")
if pinned_toolchain and lean_version \
        and pinned_toolchain not in lean_version:
    reasons.append(
        f"Lean version {lean_version!r} does not contain the "
        f"pinned toolchain {pinned_toolchain!r}")
if lean_exit == "not-run":
    reasons.append("lake env lean did not run (see preflight "
                   "failure above)")
elif lean_exit != "0":
    reasons.append(f"lake env lean exited {lean_exit}")

log_text = ""
if log_path.is_file():
    log_text = log_path.read_text(encoding="utf-8", errors="replace")

if "sorryAx" in log_text:
    reasons.append("log mentions sorryAx")
if re.search(r"\bsorry\b", log_text):
    reasons.append("log mentions sorry (incomplete proof)")

axioms = {}
for name, listed in DEPENDS_RE.findall(log_text):
    parsed = [a.strip() for a in listed.split(",") if a.strip()]
    if name in axioms and axioms[name] != parsed:
        reasons.append(f"conflicting axiom reports for {name}")
    axioms[name] = parsed
for name in NONE_RE.findall(log_text):
    if name in axioms and axioms[name] != []:
        reasons.append(f"conflicting axiom reports for {name}")
    axioms[name] = []

expected = []
if verify_path.is_file():
    expected = EXPECTED_RE.findall(
        verify_path.read_text(encoding="utf-8", errors="replace"))
if expected and set(axioms) != set(expected):
    missing = sorted(set(expected) - set(axioms))
    extra = sorted(set(axioms) - set(expected))
    reasons.append(
        f"axiom report covers {len(axioms)} declarations but "
        f"VerifyClassics.lean asks for {len(expected)}"
        + (f"; missing: {', '.join(missing)}" if missing else "")
        + (f"; unexpected: {', '.join(extra)}" if extra else ""))
if not expected and not preflight:
    reasons.append("no #print axioms lines found in VerifyClassics.lean")

for decl in sorted(axioms):
    bad = sorted(set(axioms[decl]) - ALLOWED_AXIOMS)
    if bad:
        reasons.append(
            f"{decl} uses non-standard axioms: {', '.join(bad)}")

result = "PASS" if not reasons else "FAIL"
now = datetime.now(timezone.utc)
timestamp_utc = now.strftime("%Y-%m-%dT%H:%M:%SZ")
error_excerpt = None
if reasons:
    tail = "\n".join(log_text.splitlines()[-40:])[-4000:]
    error_excerpt = ("; ".join(reasons)
                     + "\n--- lean log tail ---\n" + tail)

attestation = {
    "schema_version": 1,
    "attestation_type": "independent_lean_replay",
    "verifier_identity": os.environ["VERIFIER_IDENTITY"],
    "independent_party_confirmed": False,
    "timestamp_utc": timestamp_utc,
    "git_commit": os.environ.get("GIT_COMMIT", "no-git"),
    "model_sha256": os.environ.get("MODEL_SHA", ""),
    "verify_file_sha256": verify_sha,
    "lean_version": lean_version,
    "mathlib_rev": pinned_rev or "",
    "platform": platform.platform(),
    "declarations_checked": len(axioms),
    "axioms": {k: axioms[k] for k in sorted(axioms)},
    "result": result,
    "duration_seconds": round(time.time() - start_epoch, 1),
    "error_excerpt": error_excerpt,
}

att_dir.mkdir(parents=True, exist_ok=True)
stem = "ATT-" + now.strftime("%Y%m%dT%H%M%SZ")
out_path = att_dir / f"{stem}.json"
suffix = 2
while out_path.exists():
    out_path = att_dir / f"{stem}-{suffix}.json"
    suffix += 1
out_path.write_text(
    json.dumps(attestation, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8")

print(f"  result          : {result}")
print(f"  declarations    : {len(axioms)} checked "
      f"(VerifyClassics.lean asks for {len(expected)})")
for reason in reasons:
    print(f"  FAIL reason     : {reason}")
print(f"  attestation     : {out_path}")
if result == "PASS":
    print("  next step       : send the attestation to the MATHNET")
    print("                    maintainers for independence")
    print("                    confirmation (see model/attestations/README.md).")
    print("                    L4 is not earned until confirmed.")
sys.exit(0 if result == "PASS" else 1)
PYEOF

exit "$rc"

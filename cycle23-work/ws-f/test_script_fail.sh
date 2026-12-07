#!/usr/bin/env bash
# WS-F: FAIL-path tests for scripts/independent_verify.sh.
# Builds throwaway fake repository roots in /tmp with a stub
# `lake`, so failure modes are exercised without touching the
# real tree or the real Lean install. Asserts each run writes a
# FAIL attestation (failures preserved) and exits 1.
set -uo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
WSF="$ROOT/cycle23-work/ws-f"
FAILED=0

note() { echo "$1"; }
fail() { echo "FAIL  $1"; FAILED=1; }
pass() { echo "PASS  $1"; }

make_fake_root() {
  local fake="$1"
  mkdir -p "$fake/scripts" "$fake/model" \
    "$fake/lean-test/leantest/Leantest" "$fake/bin"
  cp "$ROOT/scripts/independent_verify.sh" "$fake/scripts/"
  cp "$ROOT/lean-test/leantest/Leantest/VerifyClassics.lean" \
    "$fake/lean-test/leantest/Leantest/"
  python3 - "$fake" <<'PYEOF'
import hashlib, json, sys
from pathlib import Path
fake = Path(sys.argv[1])
verify = fake / "lean-test/leantest/Leantest/VerifyClassics.lean"
sha = hashlib.sha256(verify.read_bytes()).hexdigest()
model = {"environment": {
    "verify_file_sha256": sha,
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "lean_toolchain": "4.36.0"}}
(fake / "model/mathnet-model-v1.json").write_text(
    json.dumps(model, indent=1))
PYEOF
  cat >"$fake/bin/lake" <<'STUBEOF'
#!/usr/bin/env bash
# Stub lake: version OK; replay log + exit code from env.
if [ "${1:-} ${2:-} ${3:-}" = "env lean --version" ]; then
  echo "Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)"
  exit 0
fi
printf '%s\n' "${STUB_LOG:-}"
exit "${STUB_LEAN_EXIT:-0}"
STUBEOF
  chmod +x "$fake/bin/lake"
}

assert_fail_attestation() {
  # $1 fake root, $2 expected substring in error_excerpt, $3 label
  python3 - "$1" "$2" "$3" <<'PYEOF'
import glob, json, sys
fake, needle, label = sys.argv[1], sys.argv[2], sys.argv[3]
files = sorted(glob.glob(fake + "/model/attestations/ATT-*.json"))
assert files, f"{label}: no attestation written"
att = json.load(open(files[-1]))
assert att["result"] == "FAIL", f"{label}: result={att['result']}"
assert att["independent_party_confirmed"] is False
assert needle in (att["error_excerpt"] or ""), (
    f"{label}: {needle!r} not in error_excerpt: "
    f"{att['error_excerpt']!r}")
print(f"      attestation: {files[-1]}")
print(f"      excerpt head: {att['error_excerpt'].splitlines()[0][:110]}")
PYEOF
}

TMPBASE="$(mktemp -d /tmp/mathnet-wsf-fail.XXXXXX)"
trap 'rm -rf "$TMPBASE"' EXIT

# --- FAIL-A: sorryAx in log, Lean exit 0 ---
FA="$TMPBASE/a"; make_fake_root "$FA"
STUB_LOG="'Nat.infinite_setOfPred_prime' depends on axioms: [propext, sorryAx]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]" \
STUB_LEAN_EXIT=0 PATH="$FA/bin:$PATH" \
  bash "$FA/scripts/independent_verify.sh" "fail-test-A" \
  >"$FA/run.log" 2>&1
rc=$?
if [ "$rc" -eq 1 ] && assert_fail_attestation "$FA" "sorryAx" "FAIL-A"; then
  pass "FAIL-A sorryAx log -> FAIL attestation + exit 1"
  cp "$FA"/model/attestations/ATT-*.json \
    "$WSF/fail-attestation-sorryax.json"
else
  fail "FAIL-A (rc=$rc)"; cat "$FA/run.log"
fi

# --- FAIL-B: lake missing entirely (preflight) ---
FB="$TMPBASE/b"; make_fake_root "$FB"
rm "$FB/bin/lake"
mkdir -p "$TMPBASE/nohome"
HOME="$TMPBASE/nohome" PATH="/usr/local/bin:/usr/bin:/bin" \
  bash "$FB/scripts/independent_verify.sh" "fail-test-B" \
  >"$FB/run.log" 2>&1
rc=$?
if [ "$rc" -eq 1 ] && assert_fail_attestation "$FB" "lake not found" "FAIL-B"; then
  pass "FAIL-B lake missing -> FAIL attestation + exit 1"
  cp "$FB"/model/attestations/ATT-*.json \
    "$WSF/fail-attestation-no-lake.json"
else
  fail "FAIL-B (rc=$rc)"; cat "$FB/run.log"
fi

# --- FAIL-C: Lean exits nonzero with a clean-looking log ---
FC="$TMPBASE/c"; make_fake_root "$FC"
CLEAN_LOG="$(python3 - "$WSF/test-attestation-repo-root.json" <<'PYEOF'
import json, sys
att = json.load(open(sys.argv[1]))
for decl, axs in sorted(att["axioms"].items()):
    if axs:
        print(f"'{decl}' depends on axioms: [{', '.join(axs)}]")
    else:
        print(f"'{decl}' does not depend on any axioms")
PYEOF
)"
STUB_LOG="$CLEAN_LOG" STUB_LEAN_EXIT=1 PATH="$FC/bin:$PATH" \
  bash "$FC/scripts/independent_verify.sh" "fail-test-C" \
  >"$FC/run.log" 2>&1
rc=$?
if [ "$rc" -eq 1 ] && assert_fail_attestation "$FC" "exited 1" "FAIL-C"; then
  pass "FAIL-C Lean exit 1 -> FAIL attestation + exit 1"
  cp "$FC"/model/attestations/ATT-*.json \
    "$WSF/fail-attestation-lean-exit.json"
else
  fail "FAIL-C (rc=$rc)"; cat "$FC/run.log"
fi

# --- FAIL-D: verify-file SHA drifted from model pin ---
FD="$TMPBASE/d"; make_fake_root "$FD"
echo "-- drift" >>"$FD/lean-test/leantest/Leantest/VerifyClassics.lean"
STUB_LOG="$CLEAN_LOG" STUB_LEAN_EXIT=0 PATH="$FD/bin:$PATH" \
  bash "$FD/scripts/independent_verify.sh" "fail-test-D" \
  >"$FD/run.log" 2>&1
rc=$?
if [ "$rc" -eq 1 ] && assert_fail_attestation "$FD" "does not match the model pin" "FAIL-D"; then
  pass "FAIL-D SHA drift -> FAIL attestation + exit 1"
else
  fail "FAIL-D (rc=$rc)"; cat "$FD/run.log"
fi

# --- PASS-stub: clean log + exit 0 -> PASS attestation, exit 0 ---
FE="$TMPBASE/e"; make_fake_root "$FE"
STUB_LOG="$CLEAN_LOG" STUB_LEAN_EXIT=0 PATH="$FE/bin:$PATH" \
  bash "$FE/scripts/independent_verify.sh" "pass-stub" \
  >"$FE/run.log" 2>&1
rc=$?
if [ "$rc" -eq 0 ] && python3 - "$FE" <<'PYEOF'
import glob, json, sys
files = sorted(glob.glob(sys.argv[1] + "/model/attestations/ATT-*.json"))
att = json.load(open(files[-1]))
assert att["result"] == "PASS", att["result"]
assert att["declarations_checked"] == 30, att["declarations_checked"]
assert att["axioms"]["Nat.find_min'"] == []
assert att["error_excerpt"] is None
print(f"      attestation: {files[-1]} (30 declarations, primed name parsed)")
PYEOF
then
  pass "PASS-stub clean log -> PASS attestation + exit 0"
else
  fail "PASS-stub (rc=$rc)"; cat "$FE/run.log"
fi

if [ "$FAILED" -eq 0 ]; then
  echo "ALL SCRIPT FAIL-PATH TESTS PASS"
else
  echo "SOME SCRIPT TESTS FAILED"
  exit 1
fi

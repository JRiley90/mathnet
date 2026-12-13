#!/usr/bin/env python3
"""RSI-48 gate: workflow-file sync + CI-observation binding.

Failure class: UNRECONCILED WEBSITE-COMMIT SYNC + UNOBSERVED-CI AT LOOP
BOUNDARY. Workflow files under .github/workflows/ cannot push via the
GitHub connector (WORKFLOW_FORBIDDEN), so they land via the GitHub
website. That creates three cross-boundary facts no artefact gate saw:
  1. the website commit that carries the workflow bytes,
  2. byte drift between the local file and the website-edited file
     (e.g. a stripped blank line — semantically identical, byte-different),
  3. the CI run outcome on the new HEAD.

This gate binds all three mechanically:
  - local workflow git-blob SHA == remote blob SHA == sync-record blob SHA
  - sync record names a synced-base commit (the website commit)
  - with --require-ci-green: a CI observation record exists whose
    head_sha == synced-base commit and conclusion == "success"

Exit codes: 0 PASS, 1 criteria unmet (named), 2 malformed/missing
(fail-closed). Self-test: --self-test (clean PASS; blank-line drift
FAIL; missing record FAIL-CLOSED; stale CI head FAIL; red CI FAIL).
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW_REL = ".github/workflows/mathnet-ci.yml"
SYNC_RECORD = ROOT / "cycle24-work" / "workflow-sync.json"
CI_RECORD = ROOT / "cycle24-work" / "ci-observation.json"


def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\x00" + data).hexdigest()


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError(f"malformed JSON in {path}: {exc}") from exc


def check(root: Path, sync_path: Path, ci_path: Path, require_ci_green: bool):
    """Return (exit_code, messages)."""
    msgs = []
    wf = root / WORKFLOW_REL
    if not wf.is_file():
        return 2, [f"FAIL-CLOSED: workflow file missing on disk: {WORKFLOW_REL}"]
    local_bytes = wf.read_bytes()
    local_blob = git_blob_sha1(local_bytes)
    local_sha256 = hashlib.sha256(local_bytes).hexdigest()

    try:
        sync = load_json(sync_path)
    except ValueError as exc:
        return 2, [f"FAIL-CLOSED: {exc}"]
    if sync is None:
        return 2, [f"FAIL-CLOSED: sync record missing: {sync_path} "
                   "(website commit unreconciled; run read-back + write record)"]
    for field in ("path", "synced_base_commit", "remote_blob_sha", "sha256"):
        if not sync.get(field):
            return 2, [f"FAIL-CLOSED: sync record missing field {field!r}"]
    if sync["path"] != WORKFLOW_REL:
        return 1, [f"FAIL: sync record path {sync['path']!r} != {WORKFLOW_REL!r}"]

    errors = []
    if local_blob != sync["remote_blob_sha"]:
        errors.append(
            f"WORKFLOW_DRIFT: local blob {local_blob} != remote blob "
            f"{sync['remote_blob_sha']} (base {sync['synced_base_commit']}); "
            "reconcile local bytes to the website commit before any snapshot")
    if local_sha256 != sync["sha256"]:
        errors.append(
            f"WORKFLOW_SHA256_DRIFT: local sha256 {local_sha256} != record {sync['sha256']}")

    if require_ci_green:
        try:
            ci = load_json(ci_path)
        except ValueError as exc:
            return 2, [f"FAIL-CLOSED: {exc}"]
        if ci is None:
            return 2, [f"FAIL-CLOSED: CI observation record missing: {ci_path} "
                       "(never deploy on unobserved CI)"]
        for field in ("head_sha", "run_id", "conclusion", "observed_at_utc"):
            if not ci.get(field):
                return 2, [f"FAIL-CLOSED: CI record missing field {field!r}"]
        if ci["head_sha"] != sync["synced_base_commit"]:
            errors.append(
                f"CI_STALE_HEAD: CI observed on {ci['head_sha']} != synced base "
                f"{sync['synced_base_commit']}; observe CI on current HEAD")
        if ci["conclusion"] != "success":
            errors.append(
                f"CI_NOT_GREEN: run {ci['run_id']} conclusion {ci['conclusion']!r} "
                "!= 'success'; never deploy on red CI")

    if errors:
        return 1, [f"FAIL: {e}" for e in errors]
    msgs.append(
        f"PASS: workflow synced (blob {local_blob}, base {sync['synced_base_commit']}"
        + (", CI green bound to base" if require_ci_green else "") + ")")
    return 0, msgs


def self_test() -> int:
    cases = []

    def run_case(name, setup, require_ci, expect_code, expect_substr):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            wf = root / WORKFLOW_REL
            wf.parent.mkdir(parents=True)
            sync_path = root / "workflow-sync.json"
            ci_path = root / "ci-observation.json"
            setup(wf, sync_path, ci_path)
            code, msgs = check(root, sync_path, ci_path, require_ci)
            ok = code == expect_code and any(expect_substr in m for m in msgs)
            cases.append((name, ok, code, msgs))

    body = b"name: MATHNET CI\n\njobs:\n  mathnet:\n    runs-on: ubuntu-latest\n"
    blob = git_blob_sha1(body)
    sha = hashlib.sha256(body).hexdigest()
    base = "6e7092866f85fdaa93f9f3b8da84cf74c0728a4f"

    def clean(wf, sync_path, ci_path):
        wf.write_bytes(body)
        sync_path.write_text(json.dumps({
            "path": WORKFLOW_REL, "synced_base_commit": base,
            "remote_blob_sha": blob, "sha256": sha}))
        ci_path.write_text(json.dumps({
            "head_sha": base, "run_id": 99, "conclusion": "success",
            "observed_at_utc": "2026-12-11T17:00:00Z"}))

    def drift(wf, sync_path, ci_path):
        clean(wf, sync_path, ci_path)
        wf.write_bytes(body.replace(b"\n\njobs", b"\n\n\njobs"))  # blank-line drift

    def no_record(wf, sync_path, ci_path):
        wf.write_bytes(body)

    def stale_ci(wf, sync_path, ci_path):
        clean(wf, sync_path, ci_path)
        ci = json.loads(ci_path.read_text())
        ci["head_sha"] = "8081e3db01833ee55abbc6f6f6e315d8b48736e8"
        ci_path.write_text(json.dumps(ci))

    def red_ci(wf, sync_path, ci_path):
        clean(wf, sync_path, ci_path)
        ci = json.loads(ci_path.read_text())
        ci["conclusion"] = "failure"
        ci_path.write_text(json.dumps(ci))

    def no_ci(wf, sync_path, ci_path):
        clean(wf, sync_path, ci_path)
        ci_path.unlink()

    run_case("clean+ci-green", clean, True, 0, "PASS")
    run_case("clean-no-ci-required", clean, False, 0, "PASS")
    run_case("blank-line-drift", drift, False, 1, "WORKFLOW_DRIFT")
    run_case("missing-sync-record", no_record, False, 2, "FAIL-CLOSED")
    run_case("stale-ci-head", stale_ci, True, 1, "CI_STALE_HEAD")
    run_case("red-ci", red_ci, True, 1, "CI_NOT_GREEN")
    run_case("missing-ci-record", no_ci, True, 2, "FAIL-CLOSED")

    failed = [c for c in cases if not c[1]]
    for name, ok, code, msgs in cases:
        print(f"{'PASS' if ok else 'FAIL'} {name} (exit {code}): {msgs[0] if msgs else ''}")
    print(f"self-test: {len(cases) - len(failed)}/{len(cases)}")
    return 0 if not failed else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    code, msgs = check(ROOT, SYNC_RECORD, CI_RECORD, "--require-ci-green" in argv)
    for m in msgs:
        print(m)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

# Cycle 23 WS-B execution plan (awaiting approval to run code)

Status at drafting (6 Dec 2026 ~22:05 GMT): all read-only
verification and all drafts complete. Execution is paused at
an execution-risk approval gate (see WS-B report): no Lean,
Lake, pipeline, unit-test or comp-check code has been run for
Cycle 23 yet. On approval, run the steps below in order.
Workdir: ~/workspace/commercial/mathnet. PATH prepend
~/.elan/bin for Lean steps (verify_pipeline.py does this
itself via env_with_elan; direct runs need it manually).

## Step 1 — direct scratch type-check (observe axioms)

    cp cycle23-work/ws-b/VerifyClassics.lean \
       lean-test/leantest/Leantest/VerifyClassics23Temp.lean
    cd lean-test/leantest
    PATH="$HOME/.elan/bin:$PATH" lake env lean \
       Leantest/VerifyClassics23Temp.lean
    (record command, start/finish UTC, duration, exit code,
     full stdout/stderr -> cycle23-work/ws-b/direct-lean-run.txt
     with header lines:
       command: lake env lean Leantest/VerifyClassics23Temp.lean (...)
       verifyclassics_sha256: <sha256 of draft>
       exit_code: 0
       duration_seconds: <n>
     mirroring cycle22-work/ws-b/direct-lean-run.txt)
    rm Leantest/VerifyClassics23Temp.lean   (after PASS)

Require exit 0. Parse stdout #print axioms lines (38) ->
cycle23-work/ws-b/axioms-observed.json. Expected: standard
three or fewer per declaration; any sorryAx/custom axiom or
non-zero exit stops the cycle for diagnosis (fallbacks noted
in WS-B report: squeeze Pi.le form; Real.sqrt (p:ℝ) form).

## Step 2 — tighten bounds from observation

In cycle23-work/ws-b/verify_pipeline.py VERIFY_MAX_AXIOMS:
replace each DRAFT bound with the observed set; remove DRAFT
notes; update the Cycle 23 docstring block with observed
values. In cycle23-work/ws-b/test_verify_pipeline.py: replace
DRAFT fixture lines with observed axiom lines; finalise
test_cycle23_bounds_match_observed_axioms; add a
Classical.choice creep test for every declaration observed
below the full standard set. Recompute draft SHAs.

## Step 3 — stage + pipeline unit tests + pipeline run

    python3 cycle23-work/ws-b/build_stage23.py
    cd cycle23-work/ws-b/stage/lean-test
    python3 -m pytest test_verify_pipeline.py -q
       (or python3 test_verify_pipeline.py if pytest absent;
        record output -> ../../test-pipeline-output.txt)
    python3 verify_pipeline.py
       (record stdout -> ../../pipeline-run-stdout.txt)

Require: unit tests all pass; pipeline RESULT PASS with
55 checks (17 fixed + 38 declarations), 0 failures.
Run file: stage/lean-test/runs/run-<ts>.json (+ latest.json
byte-identical). If EVT had to be dropped in Step 1, expected
checks = 53 (36 declarations) and FML-37/38 + VRF-38/39 are
removed everywhere first.

## Step 4 — mint VRFs from the run file

    python3 cycle23-work/ws-b/mint_vrf23.py

Produces cycle23-work/ws-b/vrf-mints.json (MN-VRF-000032..39)
+ pipeline-run.json, numbers read from the run file only.

## Step 5 — install canonical files (backups in baseline/)

    cp cycle23-work/ws-b/VerifyClassics.lean \
       lean-test/leantest/Leantest/VerifyClassics.lean
    cp cycle23-work/ws-b/verify_pipeline.py lean-test/
    cp cycle23-work/ws-b/test_verify_pipeline.py lean-test/
    cp cycle23-work/ws-b/stage/lean-test/runs/run-<ts>.json \
       lean-test/runs/
    cp cycle23-work/ws-b/stage/lean-test/runs/latest.json \
       lean-test/runs/latest.json

Verify installed VerifyClassics SHA == pipeline-run.json
verifyclassics_sha256. (Canonical model pin update is the
coordinator's merge step — WS-B does not edit the model.)

## Step 6 — L5 comp checks

    cp cycle23-work/ws-b/run_comp_checks.py model/
    python3 model/run_comp_checks.py --self-test
       (require: 16 correct pass incl. 5 new; 16 wrong FAIL
        incl. 5 new; record -> cycle23-work/ws-b/comp-check-selftest.txt)
    python3 model/run_comp_checks.py
       (record stdout -> cycle23-work/ws-b/comp-check-stdout.txt)

Require: 31 results (30 pass + Cantor not_applicable), 0 fail;
the 26 pre-existing result entries byte-identical to
baseline/comp-checks-run.json results (compare dicts; only
script_sha256 / run_utc / python_version header fields and
the 5 new entries may differ). Record new script SHA-256
(T16 pin for coordinator to update in model/test_model.py).
Draft script SHA at planning time: see WS-B report (final
SHA recomputed after Step 2/6 edits, if any).

## Step 7 — final WS-B report

Declarations (file:line), axioms observed, run file + checks
+ duration, VRF ids, comp results + script SHA, VI.31 grep
evidence (euclid-vi31-grep.txt), status arithmetic
(status-bar-arithmetic.txt), files changed, honest limits.

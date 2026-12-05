# MATHNET — Cycle 6 Evidence Pack (for Gemini Cycle 7 challenge)

**Purpose:** the full files Gemini needs to certify Cycle 6 — pasted in full so the
challenge works from the files, not from summaries. Cycle 5 failed on exactly this:
the Cycle 4 files were NOT in evidence in Gemini's chat, so its FAIL verdict was
uncertified. Do not challenge from the cycle-06-log summary alone; use these files.

**Cycle:** 6, 5 Dec 2026. **Prototype:** v9 on disk only (NOT deployed; live is still v7).
**Model:** mathnet-model-v1.json, model_version 1 (content edits only — no version bump;
the revision_chain covers the edits). **Pipeline:** v4. **Tests:** test_model T1–T13,
test_verify_pipeline 55 tests, test_prototype R0–R9.

## File inventory (SHA-256, counted on disk 5 Dec 2026)
- `model/test_model.py` — 332 lines, SHA-256 `3a503e500a15dd8c77c09d601c013a4b0c412e08a235bf61428dc0bd5f6d47d4`
- `model/test_prototype.py` — 366 lines, SHA-256 `4e0b04eeb064d16eff930a37241b40dd5e972daf5f7586cc48c383cf23135f81`
- `lean-test/verify_pipeline.py` — 898 lines, SHA-256 `34ea2497078671a7cb4aefb4ac63b8c0d8bf8d86982f5dfd94e91e6a4c14d149`
- `model/mathnet-model-v1.json` — 3006 lines, SHA-256 `4e04d7393edd98d52f31ff62f3f315ca7fb59a246e3f71904fa7a8b33000978d`
- `02-technical-specification.md` (excerpts below) — SHA-256 `e5f8d1fe8ba666a76ab8fd9cafde541f9d70318319dfe9b7746a584483d0e224`
- `model/generated-prototype-v9.html` — 694 lines, 75,126 bytes, SHA-256 `d47f6ad570fa3d1971903be82e7f0e3ea76c26e6ebf7226353fcf6c882d82bfd`
- `lean-test/runs/latest.json` — run `run-20261205T214403561977Z.json`, result PASS, SHA-256 `6357de88c8e5d65d88e69b2a0fd0b0c110221cd739f883f673c3d34a54436ffb`

## 1. Model environment + manifest + tombstones + revision chain (from mathnet-model-v1.json)
```json
{
 "environment": {
  "lean_toolchain": "4.36.0",
  "lake": "5.0.0",
  "mathlib_version": "v4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
  "verify_file_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
  "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
  "verification_boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "test_file": "lean-test/Test.lean"
 },
 "record_manifest": {
  "theorems": {
   "count": 4,
   "first_id": "MN-THM-000001",
   "last_id": "MN-THM-000004",
   "ids": [
    "MN-THM-000001",
    "MN-THM-000002",
    "MN-THM-000003",
    "MN-THM-000004"
   ],
   "contiguous_from_1": true
  },
  "proofs": {
   "count": 12,
   "first_id": "MN-PRF-000001",
   "last_id": "MN-PRF-000012",
   "ids": [
    "MN-PRF-000001",
    "MN-PRF-000002",
    "MN-PRF-000003",
    "MN-PRF-000004",
    "MN-PRF-000005",
    "MN-PRF-000006",
    "MN-PRF-000007",
    "MN-PRF-000008",
    "MN-PRF-000009",
    "MN-PRF-000010",
    "MN-PRF-000011",
    "MN-PRF-000012"
   ],
   "contiguous_from_1": true
  },
  "formal_proofs": {
   "count": 5,
   "first_id": "MN-FML-000001",
   "last_id": "MN-FML-000005",
   "ids": [
    "MN-FML-000001",
    "MN-FML-000002",
    "MN-FML-000003",
    "MN-FML-000004",
    "MN-FML-000005"
   ],
   "contiguous_from_1": true
  },
  "verification_runs": {
   "count": 6,
   "first_id": "MN-VRF-000001",
   "last_id": "MN-VRF-000006",
   "ids": [
    "MN-VRF-000001",
    "MN-VRF-000002",
    "MN-VRF-000003",
    "MN-VRF-000004",
    "MN-VRF-000005",
    "MN-VRF-000006"
   ],
   "contiguous_from_1": true
  },
  "sources": {
   "count": 15,
   "first_id": "MN-SRC-000001",
   "last_id": "MN-SRC-000015",
   "ids": [
    "MN-SRC-000001",
    "MN-SRC-000002",
    "MN-SRC-000003",
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000006",
    "MN-SRC-000007",
    "MN-SRC-000008",
    "MN-SRC-000009",
    "MN-SRC-000010",
    "MN-SRC-000011",
    "MN-SRC-000012",
    "MN-SRC-000013",
    "MN-SRC-000014",
    "MN-SRC-000015"
   ],
   "contiguous_from_1": true
  }
 },
 "tombstones": [
  {
   "record": "NQE Theorem 8.7",
   "removed_date": "2026-12-05",
   "removed_by": "Jake Riley",
   "reason": "Pulled from the MATHNET collection pending human review; its only evidence was SymPy (computer algebra), not a formal Lean verification and not human-refereed.",
   "status": "withdrawn-pending-human-review",
   "note": "No MN- record was ever minted for it, so nothing was deleted from the model \u2014 it was never admitted. This tombstone exists so the removal is on the record."
  }
 ],
 "revision_chain_head_tail": [
  {
   "record_id": "MN-THM-000001",
   "version": 1,
   "prev_revision_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
   "record_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8"
  },
  {
   "record_id": "MN-VRF-000006",
   "version": 1,
   "prev_revision_sha256": "fcb19ec94bd1f6a57efd75d18f5d29e09e895f84c79168b6ed220ab285e41a4d",
   "record_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944"
  }
 ],
 "revision_chain_count": 27
}
```

## 2. Spec — §0 scope-change entry (Cycle 6, 5 Dec 2026 ~9:45pm)
5 Dec 2026 ~9:45pm — Error-state policy for the latest-run line, and hardening of the failure/infrastructure split (Cycle 6, Gemini Cycle 5 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) If `lean-test/runs/latest.json` is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, the prototype generator FAILS LOUDLY and ships nothing — a build must never silently carry a stale or unverifiable latest-run line. (2) If the latest run is `ERROR` or `FAIL`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR/FAIL (<timestamp>) — verification status unconfirmed" — and the footer qualifies the verification-runs count, so the per-proof "Formal Lean verification: present" rows (which record the MN-VRF history) and the footer count do not stand unqualified beside a non-PASS latest run. The banner policy is chosen over refusing the build because a transient ERROR should not block the whole page while the MN-VRF history is still on record; the banner makes the non-PASS state unmissable instead. (3) Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, not FAIL; a missing `.olean` cache is detected upfront and treated as ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; `latest.json` is written atomically (tmp + `os.replace`); consecutive ERRORs are counted and >=3 consecutive timeouts on the same pinned SHA escalates as a logged BLOCKER. (4) The Test.lean axiom gate is subset-only: the exact-match check is removed, so a future constructive `Nat.instDecidableDvd` that drops `[propext]` does not fail the pipeline. §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event). Live build v7 has no latest-run line at all and is pre-latest-run-line — it is not marked as anything it is not.

## 3. Spec — §3.2.5 Verification run (MN-VRF)
#### 3.2.5 Verification run (`MN-VRF`)

One material execution of one formal proof against one pinned environment (see §3.6). The run is the unit of evidence for any "verified" claim. Routine re-runs and transient infrastructure errors are logged as standalone run records, not MN-VRFs.

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-VRF-NNNNNN` |
| `formal_proof_id` | `MN-FML` ref | Yes | |
| `formal_proof_version` | integer | Yes | Exact version of the formal proof that was run. |
| `environment` | object | Yes | Full pinned environment: Lean toolchain version, Mathlib commit SHA, dependency manifest hash, worker image ID (§4.2). |
| `build_result` | enum | Yes | `success / failure / timeout / error`. |
| `axioms` | list of strings | On success | Axioms reported by the build (e.g. `propext`, `Classical.choice`, `Quot.sound`). |
| `assumptions` | list of text | Yes | Any additional assumptions the proof relies on (e.g. `sorry` is NOT permitted in a success — see §4.4). |
| `log` | text / log-file ref | Yes | Full build log, stored. |
| `log_hash` | string | Yes | Hash of the stored log, so tampering is detectable. |
| `timestamp` | datetime (UTC) | Yes | When the run executed. |
| `worker_id` | string | Yes | Which isolated worker ran it (§4.1). |
| `duration_seconds` | number | Yes | |
| `status` | enum | Yes | §5 (normally FORMALLY VERIFIED on success, UNVERIFIED on failure — see §4.4). |

## 4. Spec — §3.6 Version history rules (full, as amended Cycle 6)
### 3.6 Version history rules

- **Immutable versions.** No record is ever edited in place. A change creates a new version: `current_version` increments by 1, the previous version is retained in full, and the new version records `previous_version`, `changed_by`, `changed_at`, `change_reason` (required, free text, plain language), and a summary of fields changed.
- **What counts as a change.** Any field change, any status change, any added/removed link, any evidence-dimension change, any new verification run attached. A verification run itself is never edited; a re-run creates a new record. A **routine re-run** — same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` record for that formal proof — is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (which holds `{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`), and does **not** mint a new `MN-VRF` record. A new `MN-VRF` record is minted **only for a material event**: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure). A **transient infrastructure error** — a run that does not complete for reasons unrelated to the proof itself (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) — is logged as a standalone run record with result `ERROR`; it does **not** change the formal proof's `verification_status` and does **not** mint an `MN-VRF`, so one hiccup cannot create flapping `MN-VRF` pairs. A **genuine verification failure** — the proof does not type-check, a `sorry` is found, an axiom check fails, or a pinned file SHA mismatches — is a material event: it mints an `MN-VRF` with `build_result = failure` and sets `verification_status = failed` (see §4.5). (Amended 5 Dec 2026 — see §0 scope-change log.) **Error-state policy (Cycle 6, see §0):** the latest-run pointer (`lean-test/runs/latest.json`) is load-bearing. If it is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, any build that would display a latest-run line FAILS LOUDLY and ships nothing. If the latest run is `ERROR` or `FAIL`, the generated page must render a prominent top-of-page banner stating the latest automated Lean check result and timestamp and that verification status is unconfirmed, and must qualify the footer verification-runs count, so no per-proof "Formal Lean verification: present" row and no footer count stands unqualified beside a non-PASS latest run. Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, never FAIL; a missing `.olean` cache is detected upfront and is ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch. `latest.json` is written atomically. Consecutive ERRORs are counted; >=3 consecutive timeouts on the same pinned SHA escalates as a logged BLOCKER. The mint decision (whether a run requires an `MN-VRF`) is computed in code from the result and the formal proofs' current `verification_status`; only a genuine FAIL on a currently-verified proof requires a mint. The pipeline itself never mints an `MN-VRF` and never edits the model — the mint remains an operator step, and nothing in code can force the operator to perform it (open control gap, recorded Cycle 6).
- **Revision history is part of the record.** `revision_history` lists every version with version number, date, author, reason, and field-change summary. It is visible on the record's page (or one click away) — history is not hidden.
- **IDs are stable across versions.** The public ID never changes; versions are addressed as `MN-THM-000001 v3`.
- **Supersession.** When a record is superseded, its status becomes SUPERSEDED, it keeps its ID, it remains readable, and the superseding record's ID is recorded on it (and vice versa). Nothing is deleted.
- **Withdrawal.** A record found to be wrong is not deleted: status becomes DISPUTED (while investigated) and then SUPERSEDED or withdrawn-with-reason. The reason and evidence are recorded.

## 5. Spec — §4.5 Failure handling (full, as amended Cycle 6)
### 4.5 Failure handling

- A failed run creates an `MN-VRF` record (`build_result = failure`) with the full log, and sets the formal proof's `verification_status = failed`. A failure is a material event under §3.6 — it changes the formal proof's `verification_status` — so it always mints an `MN-VRF`; only a routine re-run that passes with no change in file, environment or status is logged as a standalone run record instead (see §3.6). (Amended 5 Dec 2026 — see §0 scope-change log.)
- A transient infrastructure error is not a verification failure: log it as a standalone run record with result `ERROR`, do not change `verification_status`, do not mint an `MN-VRF`. If infrastructure errors persist, the latest-run pointer (`lean-test/runs/latest.json`) shows `ERROR`, and the prototype footer must surface that the last re-run did not complete — a page must never show a green "verified" indicator on the strength of a stale successful run while the latest re-run is `ERROR`. (Added 5 Dec 2026 — see §0.)
- **Error-state policy (Cycle 6, see §0).** If `lean-test/runs/latest.json` is missing, malformed, or SHA-mismatched against the model pins and the Lean files on disk, the prototype generator fails loudly and ships nothing. If the latest run is `ERROR` or `FAIL`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR/FAIL (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; the per-proof "Formal Lean verification: present" rows record the MN-VRF history and must not stand unqualified beside that banner. A transient ERROR does not refuse the build (the MN-VRF history is still on record); the banner makes the non-PASS state unmissable. `latest.json` is written atomically (tmp + `os.replace`), so a kill mid-write cannot leave a stale PASS or a corrupt file. Consecutive ERRORs are counted in the run record; >=3 consecutive timeouts on the same pinned SHA is a logged BLOCKER, not silent ERROR logging.
- **Test.lean axiom gate is subset-only (Cycle 6).** The old exact-match check on Test.lean declarations is removed. Each declaration's axioms must lie inside the allowed set (`propext`, `Classical.choice`, `Quot.sound`) with a recorded per-declaration reason; the documented expectations (e.g. `[propext]` for `three_dvd_twelve` today) are documentation, not a gate — a future constructive `Nat.instDecidableDvd` that drops `[propext]` must pass.
- The failed attempt is also linkable as an `MN-ATT` record where the attempt itself is of interest (e.g. an AI-generated attempt that failed).
- Failed attempts are **never** labelled verified, never shown with a green indicator, and never counted in any "verified" total.
- The failure reason is summarised in plain language on the attempt record (e.g. "type error at line N", "timeout after X seconds", "`sorry` present").
- A later successful run does not erase the failed runs: the history shows the failures and then the success.

## 6. Final PASS run record (lean-test/runs/latest.json — key fields + checks)
```json
{
 "pipeline": "MATHNET Cycle 6 \u2014 automated Lean verification (Step 2, v4)",
 "run_started_utc": "2026-12-05T21:43:54.409563+00:00",
 "run_finished_utc": "2026-12-05T21:44:03.561876+00:00",
 "result": "PASS",
 "result_kind": "pass",
 "consecutive_errors": 0,
 "consecutive_timeouts": 0,
 "escalation": null,
 "mint_decision": {
  "mint_required": false,
  "reason": "result PASS (pass) is not a status-changing verification failure; no mint."
 },
 "environment": {
  "lean_toolchain": "leanprover/lean4:v4.36.0",
  "pinned_lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "pinned_mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
  "verify_file_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
  "pinned_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
  "test_file": "lean-test/Test.lean",
  "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
  "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
 },
 "run_file": "run-20261205T214403561977Z.json",
 "checks": [
  {
   "name": "verify_file_path_resolves",
   "ok": true,
   "detail": "'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)"
  },
  {
   "name": "test_file_path_resolves",
   "ok": true,
   "detail": "'lean-test/Test.lean' (repo-relative)"
  },
  {
   "name": "verify_file_sha256_matches_model",
   "ok": true,
   "detail": "ad407d7b1531\u2026 vs pinned ad407d7b1531\u2026"
  },
  {
   "name": "lean_toolchain_matches_model",
   "ok": true,
   "detail": "'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'"
  },
  {
   "name": "mathlib_rev_matches_model",
   "ok": true,
   "detail": "fc4f59e577fe\u2026 vs pinned fc4f59e577fe\u2026"
  },
  {
   "name": "test_file_sha256_matches_model",
   "ok": true,
   "detail": "6aba60dad635\u2026 vs pinned 6aba60dad635\u2026"
  },
  {
   "name": "olean_cache_present",
   "ok": true,
   "detail": "2 expected .olean files present"
  },
  {
   "name": "no_sorry_in_verify_file",
   "ok": true,
   "detail": "hits=[]"
  },
  {
   "name": "no_sorry_in_test_file",
   "ok": true,
   "detail": "hits=[]"
  },
  {
   "name": "verifyclassics_exit_0",
   "ok": true,
   "detail": "exit=0 duration=6.6s"
  },
  {
   "name": "axioms_parse",
   "ok": true,
   "detail": "parsed 5 declarations"
  },
  {
   "name": "axioms_Nat.infinite_setOfPred_prime",
   "ok": true,
   "detail": "got=['propext', 'Classical.choice', 'Quot.sound']"
  },
  {
   "name": "axioms_irrational_sqrt_two",
   "ok": true,
   "detail": "got=['propext', 'Classical.choice', 'Quot.sound']"
  },
  {
   "name": "axioms_Finset.sum_range_id",
   "ok": true,
   "detail": "got=['propext', 'Classical.choice', 'Quot.sound']"
  },
  {
   "name": "axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
   "ok": true,
   "detail": "got=['propext', 'Classical.choice', 'Quot.sound']"
  },
  {
   "name": "axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
   "ok": true,
   "detail": "got=['propext', 'Classical.choice', 'Quot.sound']"
  },
  {
   "name": "axioms_all_five_present",
   "ok": true,
   "detail": "found=5"
  },
  {
   "name": "test_lean_exit_0",
   "ok": true,
   "detail": "exit=0 duration=1.2s"
  },
  {
   "name": "test_axioms_parse",
   "ok": true,
   "detail": "parsed 4 declarations"
  },
  {
   "name": "test_axioms_within_allowed",
   "ok": true,
   "detail": "axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} reasons={'two_plus_two': 'rfl on a closed Nat equality \u2014 no axioms.', 'three_dvd_twelve': \"`by decide` on 3 \u2223 12: propext enters via Nat's Decidable instance for (\u2223) (decidable_of_iff), not via of_decide_eq_true (probe-verified axiom-free, Cycle 4).\", 'add_comm_example': 'Nat.add_comm is a core-Lean theorem \u2014 no axioms.', 'sum_first_three': 'rfl on a closed Nat equality \u2014 no axioms.'} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})"
  }
 ],
 "failures": [],
 "infra_failures": []
}
```

## 7. v9 footer line (from generated-prototype-v9.html — no banner: latest run PASS)
```html
<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, 12 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs. The model is the source of truth; this page is generated from it.</p>
    <p>Latest Lean verification re-run: <strong>PASS</strong> — run-20261205T214403561977Z.json (5 Dec 2026, 21:44 UTC; run_finished_utc 2026-12-05T21:44:03.561876+00:00; verify_file_sha256 ad407d7b1531…). Routine re-runs are logged in <code>lean-test/runs/</code>; formal MN-VRF records are minted only for material events (spec §3.6).</p>
```

The ERROR banner was proven live in the Cycle 6 break test (real timeout run record
`run-20261205T214310747845Z.json` as latest.json, v9 regenerated, R9 PASS):
```html
<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;padding:14px 18px;font-weight:bold;font-size:1.05rem;">Latest automated Lean check: <strong>ERROR</strong> (2026-12-05T21:43:10.747742+00:00) — verification status unconfirmed. The per-proof “Formal Lean verification: present” rows below record the MN-VRF history, not this latest re-run.</div>
```
The footer count was qualified in that build with: “Note: the latest re-run did not pass
— the 6 verification runs above are the recorded MN-VRF records, not the latest re-run
outcome; per-proof “Formal Lean verification: present” rows record that same MN-VRF history.”
The banner implementation is generator step 12b (§8 below).

## 8. Generator step 12b (model/build_prototype.py — fail-loud + banner + SHA cross-check)
```python
# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. If the latest run is ERROR/FAIL, the
# page renders a prominent top-of-page banner and the footer qualifies
# the verification-runs count, so the per-proof "Formal Lean
# verification: present" rows (which record the MN-VRF history) and
# the footer count do not stand unqualified beside a non-PASS latest
# run. Idempotent: any previous latest-run paragraph is removed
# first, then the current one is inserted after the Data model
# paragraph. If no run record exists, the build fails (it does not
# imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, "
                 "12 proof records, 8 dependency edges (1 theorem→theorem), "
                 "5 formal proofs, 6 verification runs. The model is the source "
                 "of truth; this page is generated from it.</p>")
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Qualify the footer count: the 6 verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace(
        "</p>",
        " <em>Note: the latest re-run did not pass — the 6 verification runs "
        "above are the recorded MN-VRF records, not the latest re-run "
        "outcome; per-proof “Formal Lean verification: present” rows record "
        "that same MN-VRF history.</em></p>", 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— verification status unconfirmed. The per-proof “Formal Lean "
               f"verification: present” rows below record the MN-VRF history, "
               f"not this latest re-run.</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, "
            "12 proof records, 8 dependency edges (1 theorem→theorem), "
            "5 formal proofs, 6 verification runs. The model is the source "
            "of truth; this page is generated from it.</p>")
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)
```

## 9. model/test_model.py (full)
```python
#!/usr/bin/env python3
"""MATHNET model tests — Gemini evidence (2) and (3), plus the Two-Person,
Two-Source Rule. Run: python3 test_model.py [model.json]

Tests (build fails — exit 1 — if any fails):
  T1  Every dependency edge has a source reference that resolves to a source
      record in the model. (Gemini evidence 3: 0 edges without a source.)
  T2  At least one theorem→theorem edge exists. (Gemini evidence 2.)
  T3  Two-Person, Two-Source Rule: every theorem's status label (PROVED) is
      supported by at least two INDEPENDENT sources — two distinct
      source_party values among its status_sources.
  T4  Referential integrity: every MN- ID referenced anywhere in the model
      resolves to a record that exists; no duplicate IDs.
  T5  Every theorem has at least one main proof and at least one proof
      record; every proof belongs to a theorem in the model; every
      alternative proof has its own ancestry and its own evidence dimensions.
  T6  Every proof's dimension 3 = present has a verification run that exists
      and succeeded with no sorryAx; every formal proof's axioms are only
      the standard three (propext, Classical.choice, Quot.sound).
  T7  No NQE / Theorem 8.7 content anywhere in the model.
  T8  Every proof's ai_discovery is 'none' unless human_review_status is
      'reviewed' (spec §3.4: AI-discovery claims require human review).
  T9  Source↔theorem binding: a source listed in a theorem's
      status_sources must actually support that theorem
      (source.supports_theorems contains it); a "verified" formal
      proof must have a passing MN-VRF for its formal_proof_id.
  T10 Append-only revision integrity: record_manifest counts match the
      model; MN-PRF / MN-VRF ids are contiguous from 1; every
      revision_history runs 1..n with no gaps; the revision_chain
      hash chain recomputes; intentional removals carry a dated
      tombstone (NQE 8.7).
  T11 Publication-reference integrity: every publication_reference
      entry is a resolvable MN-SRC key whose source has a canonical
      URL; a "present" peer-reviewed-publication claim must be
      backed by a source whose source_type is peer_reviewed_journal,
      published_monograph or critical_edition (never repo, lecture
      notes, wiki or other).
  T12 Latest-run freshness: lean-test/runs/latest.json exists, parses,
      and its result/SHAs cross-check against the model AND the
      Lean files on disk — a format-only 64-hex dummy SHA in the
      model environment must FAIL.
  T13 Statement/author/date integrity + dependency endpoints: every
      theorem's statement is non-empty and distinct, its author
      resolves to a contributor or 'unknown', its date is present;
      every dependency endpoint resolves to a theorem or concept.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

path = sys.argv[1] if len(sys.argv) > 1 else "mathnet-model-v1.json"
m = json.load(open(path))
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


# --- index ---
def index(key):
    return {r["id"]: r for r in m[key]}

srcs, thms, prfs = index("sources"), index("theorems"), index("proofs")
fmls, vrfs = index("formal_proofs"), index("verification_runs")
cons = {c["id"]: c for c in m["concepts"]}
all_ids = []
for k in ["theorems", "proofs", "formal_proofs", "verification_runs",
          "dependencies", "sources", "contributors", "ai_agents", "pathways"]:
    all_ids += [r["id"] for r in m[k]]
all_ids += list(cons)

# T4 referential integrity + duplicates
check("T4a no duplicate IDs", len(all_ids) == len(set(all_ids)),
      f"{len(all_ids)} ids, {len(set(all_ids))} unique")
idset = set(all_ids)
mn_re = re.compile(r"MN-(?:THM|PRF|FML|VRF|DEP|SRC|CON|AGT|PTH)-\d{6}")
missing = set()

def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, str):
        for x in mn_re.findall(o):
            yield x

for x in walk(m):
    if x not in idset:
        missing.add(x)
check("T4b every MN- reference resolves", not missing, f"missing: {sorted(missing)}")

# T1 every edge has a source
no_source = [d["id"] for d in m["dependencies"]
             if not d.get("source") or d["source"] not in srcs]
check("T1 every edge has a resolvable source", not no_source,
      f"{len(m['dependencies'])} edges, 0 without a source" if not no_source else f"bad: {no_source}")

# T2 at least one theorem→theorem edge
tt = [d for d in m["dependencies"] if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
check("T2 at least one theorem→theorem edge", len(tt) >= 1,
      f"{len(tt)} found: {[d['id'] for d in tt]}")

# T3 Two-Person, Two-Source Rule
for t in m["theorems"]:
    parties = {srcs[s]["source_party"] for s in t.get("status_sources", []) if s in srcs}
    check(f"T3 two-source rule {t['id']} ({t['status']})", len(parties) >= 2,
          f"{len(parties)} independent parties: {sorted(parties)}")

# T5 proofs
for t in m["theorems"]:
    ps = [p for p in m["proofs"] if p["theorem_id"] == t["id"]]
    mains = [p for p in ps if p["route_class"] == "main"]
    check(f"T5a {t['id']} has exactly one main proof", len(mains) == 1, f"{len(mains)} main, {len(ps)} total")
    for p in ps:
        ok = bool(p.get("ancestry_logical")) and bool(p.get("evidence")) and len(p["evidence"]) == 5
        check(f"T5b {p['id']} has own ancestry + 5 evidence dims", ok)
orphans = [p["id"] for p in m["proofs"] if p["theorem_id"] not in thms]
check("T5c no orphan proofs", not orphans, f"orphans: {orphans}")

# T6 dimension 3 present => successful run, standard axioms only
STD = {"propext", "Classical.choice", "Quot.sound"}
for p in m["proofs"]:
    d3 = p["evidence"]["formal_lean_verification"]
    if d3["value"] == "present":
        v = vrfs.get(d3["evidence_ref"])
        ok = bool(v) and v["build_result"] == "success" and set(v["axioms"]) <= STD
        check(f"T6a {p['id']} dim3 present has a successful run, standard axioms", ok,
              f"run {d3['evidence_ref']}")
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        ok = bool(f) and set(f["axioms_used"]) <= STD and f["verification_status"] == "verified"
        check(f"T6b {p['id']} formalisation {p['formalisation']} verified, standard axioms", ok)

# T7 no NQE as content. The model's scope_note names "NQE Theorem 8.7" once,
# explicitly to say it is EXCLUDED — that mention is allowed. What must be
# absent is any NQE/Jensen record, title, proof, or dependency.
content_fields = []
for t in m["theorems"]:
    content_fields += [t["title"], t["informal_statement"]]
for p in m["proofs"]:
    content_fields += [p["title"]] + p["proof"]
for d in m["dependencies"]:
    content_fields.append(d["notes"])
blob_content = " ".join(content_fields)
check("T7 no NQE / Theorem 8.7 as content", "NQE" not in blob_content and "Jensen" not in blob_content,
      "scope_note exclusion mention only" if "NQE" not in blob_content else "NQE found in content")
check("T7b no theorem/proof record for NQE",
      not any("nqe" in t["id"].lower() or "nqe" in t.get("legacy_id", "") for t in m["theorems"])
      and not any("nqe" in p["id"].lower() for p in m["proofs"]))

# T8 AI discovery requires human review
bad_ai = [p["id"] for p in m["proofs"]
          if p["ai_contribution"]["ai_discovery"]["value"] == "evidenced"
          and p["human_review_status"] != "reviewed"]
check("T8 AI-discovery claims require human review", not bad_ai, f"bad: {bad_ai}")

# T9 source<->theorem binding
for t in m["theorems"]:
    bad_bind = [s for s in t.get("status_sources", [])
                if s not in srcs
                or t["id"] not in srcs[s].get("supports_theorems", [])]
    check(f"T9a every status_source of {t['id']} actually supports it",
          not bad_bind, f"bad bindings: {bad_bind}" if bad_bind else
          f"{len(t.get('status_sources', []))} sources all support {t['id']}")
for f in m["formal_proofs"]:
    if f["verification_status"] == "verified":
        runs = [vrfs.get(v) for v in f.get("verification_logs", [])]
        ok = bool(runs) and all(v and v["build_result"] == "success" for v in runs)
        check(f"T9b verified formal proof {f['id']} has a passing MN-VRF",
              ok, f"logs={f.get('verification_logs')}")
for p in m["proofs"]:
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        check(f"T9c {p['id']} formalisation belongs to this proof",
              bool(f) and f["proof_id"] == p["id"],
              f"formal proof {p['formalisation']} proof_id="
              f"{f['proof_id'] if f else None}")

# T10 append-only revision integrity
manifest = m.get("record_manifest", {})
for key, coll in (("theorems", m["theorems"]), ("proofs", m["proofs"]),
                  ("formal_proofs", m["formal_proofs"]),
                  ("verification_runs", m["verification_runs"]),
                  ("sources", m["sources"])):
    man = manifest.get(key, {})
    ids = sorted(r["id"] for r in coll)
    check(f"T10a manifest count matches {key}",
          man.get("count") == len(coll) and man.get("ids") == ids,
          f"manifest={man.get('count')} actual={len(coll)}")
    if key in ("proofs", "verification_runs", "theorems", "formal_proofs"):
        nums = [int(i.rsplit("-", 1)[1]) for i in ids]
        check(f"T10b {key} ids contiguous from 1 (deletion breaks this)",
              nums == list(range(1, len(ids) + 1)), f"ids={ids}")
all_records = (m["theorems"] + m["proofs"] + m["formal_proofs"]
               + m["verification_runs"])
for r in all_records:
    vers = [h["version"] for h in r.get("revision_history", [])]
    check(f"T10c revision_history of {r['id']} contiguous from 1",
          vers == list(range(1, len(vers) + 1)) and bool(vers),
          f"versions={vers}")
# revision_chain recomputation (canonical JSON, sort_keys)
def _canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()

_chain = m.get("revision_chain", [])
_prev = "0" * 64
_chain_ok = len(_chain) == len(all_records)
for entry in _chain:
    rec = next((r for r in all_records if r["id"] == entry["record_id"]), None)
    if rec is None:
        _chain_ok = False
        break
    rec_sha = hashlib.sha256(_canon(rec)).hexdigest()
    if rec_sha != entry["record_sha256"] or entry["prev_revision_sha256"] != _prev:
        _chain_ok = False
        break
    _prev = rec_sha
check("T10d revision_chain recomputes (hash chain over current versions)",
      _chain_ok, f"{len(_chain)} entries, {len(all_records)} records")
tombs = m.get("tombstones", [])
nqe_tomb = [t for t in tombs if "8.7" in t.get("record", "")
            and t.get("removed_date") and t.get("reason")]
check("T10e dated tombstone for the intentional NQE 8.7 removal",
      bool(nqe_tomb), f"{len(tombs)} tombstone(s)")

# T11 publication-reference integrity
SRC_RE = re.compile(r"^MN-SRC-\d{6}$")
PUB_OK_TYPES = {"peer_reviewed_journal", "published_monograph",
                "critical_edition"}
for t in m["theorems"]:
    bad_pub = []
    for ref in t.get("publication_reference", []):
        if not SRC_RE.match(ref) or ref not in srcs:
            bad_pub.append(ref)
        elif not str(srcs[ref].get("source_url", "")).startswith(("http://", "https://")):
            bad_pub.append(ref + " (no canonical URL)")
    check(f"T11a publication_reference of {t['id']} resolves to MN-SRC keys with URLs",
          not bad_pub, f"bad: {bad_pub}" if bad_pub else
          f"{t.get('publication_reference')}")
for p in m["proofs"]:
    dim = p["evidence"]["peer_reviewed_publication"]
    if dim["value"] == "present":
        ref = dim.get("evidence_ref")
        src = srcs.get(ref) if ref else None
        ok = bool(src) and src.get("source_type") in PUB_OK_TYPES
        check(f"T11b {p['id']} peer-reviewed 'present' backed by a qualifying source",
              ok, f"ref={ref} source_type={src.get('source_type') if src else None}")

# T12 latest-run freshness (cross-check latest.json vs model AND disk)
_model_path = Path(path).resolve()
_repo_root = _model_path.parent.parent
_latest_path = _repo_root / "lean-test" / "runs" / "latest.json"
try:
    _latest = json.loads(_latest_path.read_text(encoding="utf-8"))
    _latest_err = ""
except (OSError, ValueError) as _e:
    _latest = None
    _latest_err = str(_e)
check("T12a latest.json exists and parses", _latest is not None, _latest_err)
if _latest is not None:
    check("T12b latest.json result is PASS/FAIL/ERROR",
          _latest.get("result") in ("PASS", "FAIL", "ERROR"),
          f"result={_latest.get('result')}")
    _run_file = _latest.get("run_file")
    check("T12c latest.json run_file exists in runs/",
          bool(_run_file) and (_repo_root / "lean-test" / "runs" / _run_file).is_file(),
          f"run_file={_run_file}")
    try:
        from datetime import datetime as _dt
        _dt.fromisoformat(_latest.get("run_finished_utc", ""))
        _ts_ok = True
    except ValueError:
        _ts_ok = False
    check("T12d latest.json run_finished_utc is a valid ISO timestamp", _ts_ok,
          f"run_finished_utc={_latest.get('run_finished_utc')}")
    _env = m.get("environment", {})
    _lat_env = _latest.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk = (_repo_root / _rel).read_bytes() if _rel else b""
        _disk_sha = hashlib.sha256(_disk).hexdigest() if _disk else ""
        # A format-only 64-hex dummy in the model env fails here: it
        # cannot equal the on-disk file hash.
        check(f"T12e latest.json {_field} == model pin == on-disk file hash",
              _lat_env.get(_field) == _env.get(_field) == _disk_sha
              and bool(_disk_sha),
              f"latest={str(_lat_env.get(_field))[:12]} "
              f"model={str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")

# T13 statement/author/date integrity + dependency endpoints
_statements = [t["informal_statement"] for t in m["theorems"]]
check("T13a theorem statements non-empty and distinct",
      all(len(s) > 20 for s in _statements)
      and len(set(_statements)) == len(_statements),
      f"{len(_statements)} statements, {len(set(_statements))} distinct")
for t in m["theorems"]:
    _auth = t.get("author")
    _auth_ok = (_auth == "unknown" or
                (isinstance(_auth, list)
                 and all(a in {c["id"] for c in m["contributors"]}
                         for a in _auth)))
    check(f"T13b {t['id']} author resolves to a contributor or 'unknown'",
          _auth_ok, f"author={_auth}")
    check(f"T13c {t['id']} date present",
          bool(str(t.get("date", "")).strip()), f"date={t.get('date')}")
    check(f"T13d {t['id']} statement is not another record's title/author/date",
          t["informal_statement"] not in
          [o["title"] for o in m["theorems"] if o["id"] != t["id"]],
          "statement looks swapped with another record's title")
for d in m["dependencies"]:
    def _endpoint_ok(kind, rid):
        return (rid in thms if kind == "theorem" else
                rid in cons if kind == "concept" else False)
    check(f"T13e dependency {d['id']} endpoints resolve",
          _endpoint_ok(d["from_kind"], d["from_id"])
          and _endpoint_ok(d["to_kind"], d["to_id"]),
          f"{d['from_kind']}:{d['from_id']} -> {d['to_kind']}:{d['to_id']}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
    sys.exit(1)
print("RESULT: ALL TESTS PASS")
```

## 10. model/test_prototype.py (full)
```python
#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (that is MN-BL-03,
blocked — it needs a browser task). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v8.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Exactly 4 theorems, with MN- IDs matching the model.
  R2  0 "NQE" / "Theorem 8.7" / "Jensen" strings in the page
      (case-insensitive).
  R3  Dependency edges: count derived from the model, every endpoint
      resolving to a theorem (legacy id) or concept id; the
      theorem->theorem edge sqrt2 -> pythagoras is present.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration CODE present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail) — code-presence only, not a rendering check.
  R6  Wrapping CSS code present: `.term pre` wraps
      (white-space:pre-wrap, overflow-wrap:anywhere,
      word-break:break-word) and `td.note` wraps
      (overflow-wrap:anywhere, word-break:break-word) —
      code-presence only, not a rendering check.
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS visit arrays and POS (actually parsed, not substring
      search) contain all 4 theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS.
  R9  Footer surfaces the latest Lean verification re-run from
      lean-test/runs/latest.json — result, run file, run_finished_utc
      and verify_file_sha256 prefix must match latest.json EXACTLY.
      If the latest run is ERROR/FAIL, the page must also carry the
      prominent top-of-page banner (and must not carry one when the
      latest run is PASS). If latest.json is missing, malformed or
      SHA-mismatched, R9 FAILS (the generator refuses to ship in
      that case — see build_prototype.py step 12b).
"""
import json
import re
import sys
from pathlib import Path

HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v9.html"
MODEL = sys.argv[2] if len(sys.argv) > 2 else "mathnet-model-v1.json"

DIM_LABELS = [
    "Established literature proof",
    "Peer-reviewed publication",
    "Formal Lean verification",
    "Independent reproduction",
    "AI contribution",
]
DIM_KEYS = [
    "established_proof_in_literature",
    "peer_reviewed_publication",
    "formal_lean_verification",
    "independent_reproduction",
    "ai_contribution",
]
VALUES = {"present", "absent", "unknown"}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def extract_js_array(html, var):
    """Return the parsed JSON value of `var NAME = [...];` in the HTML.

    Returns None if the declaration is absent or unparseable — the
    caller fails a named check instead of crashing.
    """
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except (ValueError, json.JSONDecodeError):
        return None


print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
print(f"  html={HTML} model={MODEL}")

try:
    html = open(HTML, encoding="utf-8").read()
except OSError as e:
    print(f"FAIL cannot read html: {e}")
    sys.exit(1)
try:
    model = json.load(open(MODEL, encoding="utf-8"))
except (OSError, ValueError) as e:
    print(f"FAIL cannot read model: {e}")
    sys.exit(1)

try:
    proofs = extract_js_array(html, "PROOFS")
    concepts = extract_js_array(html, "CONCEPTS")
    edges = extract_js_array(html, "EDGES")
    check("R0 PROOFS/CONCEPTS/EDGES parse as JSON",
          isinstance(proofs, list) and isinstance(concepts, list)
          and isinstance(edges, list),
          f"proofs={type(proofs).__name__} concepts={type(concepts).__name__} "
          f"edges={type(edges).__name__}")
    if not isinstance(proofs, list):
        proofs = []
    if not isinstance(concepts, list):
        concepts = []
    if not isinstance(edges, list):
        edges = []

    model_thm_ids = [t["id"] for t in model["theorems"]]
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    legacy_ids = set(legacy.values())
    concept_ids = {c["id"] for c in concepts if isinstance(c, dict)}

    # --- R1: exactly 4 theorems, MN- IDs match the model ---
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 exactly 4 theorems with MN- IDs matching the model",
          len(proofs) == 4 and sorted(mn_ids) == sorted(model_thm_ids),
          f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

    # --- R2: forbidden strings absent (case-insensitive) ---
    low = html.lower()
    bad = {s: low.count(s.lower()) for s in ("NQE", "Theorem 8.7", "Jensen")}
    check("R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive)",
          all(v == 0 for v in bad.values()), f"counts={bad}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge, None for any missing element.

        A short or non-list edge must fail R3 as unresolved — never
        crash the suite with IndexError (Cycle 4 break test caught
        the first fix missing this: the unresolved comprehension
        itself indexed e[1]).
        """
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    unresolved = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
                     and e[0] == "sqrt2" and e[1] == "pythagoras"
                     for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}")
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) == 1,
          f"model theorem->theorem edges={len(tt_model)}")

    # --- R4: evidence 5 rows per proof, labels + values match the model ---
    main_proof = {}
    for t in model["theorems"]:
        main = next((p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main"), None)
        if main is None:
            check("R4 model main proof exists for every theorem", False,
                  f"no main proof for {t['id']}")
        else:
            main_proof[t["id"]] = main
    r4_ok = True
    r4_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            r4_ok = False
            r4_detail.append(f"non-object PROOFS entry: {p!r}")
            continue
        ev = p.get("evidence")
        if not isinstance(ev, list) or len(ev) != 5:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: {len(ev) if isinstance(ev, list) else 'not-a-list'} rows")
            continue
        labels = [row[0] for row in ev if isinstance(row, list) and len(row) >= 2]
        values = [row[1] for row in ev if isinstance(row, list) and len(row) >= 2]
        if labels != DIM_LABELS or any(v not in VALUES for v in values):
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: labels/values wrong: {labels} {values}")
            continue
        # values must match the model main proof's evidence, in DIM_KEYS order
        if p.get("mnId") not in main_proof:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: no such theorem in the model")
            continue
        expected = [main_proof[p["mnId"]]["evidence"][k]["value"] for k in DIM_KEYS]
        if values != expected:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: page values {values} != model {expected}")
    check("R4 evidence 5 rows per proof, labels + values match model",
          r4_ok and len(proofs) == 4,
          "; ".join(r4_detail) if r4_detail else "4 proofs x 5 rows, values match model")

    # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
    needles = [
        "var detailOrigin = 'explore';",
        "function openDetail(id, origin){",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Explore",
    ]
    missing = [n for n in needles if n not in html]
    check("R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check)",
          not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

    # --- R6: wrapping CSS code present (code-presence only) ---
    term = re.search(r"\.term pre\{([^}]*)\}", html)
    note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
    term_ok = bool(term) and all(s in term.group(1) for s in
                                 ("white-space:pre-wrap", "overflow-wrap:anywhere",
                                  "word-break:break-word"))
    note_ok = bool(note) and all(s in note.group(1) for s in
                                 ("overflow-wrap:anywhere", "word-break:break-word"))
    check("R6 lean code-block wrapping CSS present (.term pre) (code-presence only)",
          term_ok, f"rule={'found' if term else 'MISSING'}")
    check("R6b evidence-cell wrapping CSS present (td.note) (code-presence only)",
          note_ok, f"rule={'found' if note else 'MISSING'}")

    # --- R7: footer model counts match the model ---
    fm = re.search(
        r"Data model:.*?(\d+) theorems, (\d+) proof records, "
        r"(\d+) dependency edges \((\d+) theorem→theorem\), "
        r"(\d+) formal proofs, (\d+) verification runs\.", html)
    expected = (len(model["theorems"]), len(model["proofs"]),
                len(model["dependencies"]), len(tt_model),
                len(model["formal_proofs"]), len(model["verification_runs"]))
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    pos_m = re.search(r"var POS = \{(.*?)\};", html, re.S)
    pos_ids = set()
    pos_ok = False
    if pos_m:
        pos_ids = set(re.findall(r"(\w+):\{x:", pos_m.group(1)))
        pos_ok = pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids",
          levels_ok and pos_ok,
          f"POS ids={sorted(pos_ids)} visit ids={sorted(visit_ids)} "
          f"legacy={sorted(legacy_ids)}")
    check("R8b no duplicate MN- IDs or proof ids",
          len(mn_ids) == len(set(mn_ids)) and
          len({p.get("id") if isinstance(p, dict) else None for p in proofs}) == len(proofs),
          f"mnIds={mn_ids}")

    # --- R9: footer surfaces the latest Lean verification re-run ---
    # Exact equality with latest.json: result, run file,
    # run_finished_utc and verify_file_sha256 prefix. Banner
    # presence must match the result: present iff ERROR/FAIL.
    # Missing / malformed / SHA-mismatched latest.json FAILS R9
    # (the generator refuses to ship in that case, so a committed
    # page that fails R9 here is stale or hand-edited).
    latest_path = (Path(MODEL).resolve().parent.parent / "lean-test"
                   / "runs" / "latest.json")
    r9_ok = False
    r9_detail = ""
    try:
        latest = json.loads(latest_path.read_text(encoding="utf-8"))
        run_result = latest.get("result")
        run_file = latest.get("run_file")
        run_when = latest.get("run_finished_utc")
        lat_env = latest.get("environment", {})
        lat_sha = str(lat_env.get("verify_file_sha256", ""))
        model_env = model.get("environment", {})
        disk_sha = ""
        for _field, _rel in (("verify_file_sha256",
                              model_env.get("verify_file")),
                             ("test_file_sha256",
                              model_env.get("test_file"))):
            if _rel:
                import hashlib as _hl
                disk_sha = _hl.sha256(
                    (Path(MODEL).resolve().parent.parent / _rel
                     ).read_bytes()).hexdigest()
                if not (lat_env.get(_field) == model_env.get(_field)
                        == disk_sha):
                    raise ValueError(
                        f"latest.json {_field} mismatch: latest="
                        f"{str(lat_env.get(_field))[:12]} model="
                        f"{str(model_env.get(_field))[:12]} "
                        f"disk={disk_sha[:12]}")
        fm9 = re.search(
            r"Latest Lean verification re-run: <strong>(PASS|FAIL|ERROR)</strong>"
            r" — (\S+) \([^;]+; run_finished_utc ([^;]+); "
            r"verify_file_sha256 ([0-9a-f]{12})",
            html)
        banner_m = re.search(
            r'<div id="lean-check-banner"[^>]*>.*?Latest automated Lean '
            r"check: <strong>(PASS|FAIL|ERROR)</strong> \(([^)]+)\)"
            r" — verification status unconfirmed",
            html, re.S)
        banner_ok = ((run_result in ("FAIL", "ERROR"))
                     == bool(banner_m))
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR)")
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR)",
          r9_ok, r9_detail)
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
```

## 11. lean-test/verify_pipeline.py (v4, full)
```python
#!/usr/bin/env python3
"""MATHNET Cycle 6 — Automated Lean verification pipeline (Step 2, v4).

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 6 changes (Gemini Cycle 5 challenge, implemented 5 Dec 2026):
  - Negative return codes and 137/143 (OOM / SIGKILL / VM
    interruption) are classified as infrastructure ERROR, not FAIL
    (classify_subprocess_exit); a missing .olean cache is detected
    upfront and treated as ERROR, and the Lean invocations are
    skipped rather than run into a known-broken cache.
  - FAIL keeps precedence over ERROR for sorry/sorryAx and SHA
    mismatch: those are genuine checks, never downgraded; axiom
    parsing is skipped (not failed) when the Lean run itself did
    not complete, so a timeout is never misread as a parse failure.
  - latest.json is written atomically (tmp + os.replace), so a kill
    mid-write cannot leave a stale PASS or a corrupt file; the run
    record file is written atomically the same way.
  - Consecutive ERRORs are counted (consecutive_errors /
    consecutive_timeouts in the record); >=3 consecutive timeouts
    on the same pinned SHA escalates as a logged BLOCKER — a
    genuinely broken proof hiding as a timeout must surface.
  - mint_decision is computed in code from the result and the
    formal proofs' current verification_status: only a genuine
    FAIL on a currently-verified proof requires a mint (transition
    verified -> failed). The pipeline still never mints an MN-VRF
    itself and never edits the model — that remains an operator
    step — but the decision is now asserted by code and unit-tested,
    not just claimed in prose. The remaining structural gap is
    recorded in cycle-06-log.md: nothing in code can force the
    operator to actually mint when mint_required is true.
  - Test.lean axiom gate is subset-only (D): the exact-match check
    (test_axioms_match_expected) is REMOVED — a future constructive
    Nat.instDecidableDvd that drops [propext] must not fail the
    pipeline. TEST_EXPECTED_AXIOMS is now documentation only; the
    gate is test_axioms_within_allowed() with per-decl reasons.

Cycle 4 changes (Gemini Cycle 3 challenge, implemented 5 Dec 2026):
  - Failure vs infrastructure error are now split (spec §3.6/§4.5,
    amended Cycle 4): a genuine verification failure records result
    FAIL (and would mint an MN-VRF on status transition); a transient
    infrastructure error (timeout, missing .olean cache, missing
    toolchain binary, VM interruption) records result ERROR, changes
    no verification_status and mints nothing. The run record carries
    `result_kind`: pass / verification_failure / infrastructure_error
    / pipeline_error, plus the `infra_failures` list.
  - Test.lean axiom comment corrected: [propext] on three_dvd_twelve
    comes from Nat's Decidable instance for (∣) used by `decide` —
    NOT from of_decide_eq_true (probe-verified Cycle 4:
    of_decide_eq_true is axiom-free, decide on a plain Nat equality
    is axiom-free, decide on 3 ∣ 12 pulls in [propext]). Each
    Test.lean declaration now carries a per-declaration reason
    (TEST_AXIOM_REASONS) and is checked as a subset of the allowed
    axiom set.
  - The model environment now pins both Lean files by repo-relative
    path (verify_file + test_file, Cycle 3 challenge item (c)); the
    pipeline verifies both paths resolve and reads them from the
    model instead of hardcoding them.

Cycle 2 changes (Gemini Cycle 1 challenge, implemented 5 Dec 2026):
  - parse_axioms() is a pure function: rejects duplicate declarations,
    parses the zero-axiom form ("'Decl' does not depend on any axioms")
    as [], checks axiom sets order-independently against the allowed
    set, forbids sorryAx / Lean.ofReduceBool / Lean.trustCompiler /
    any custom axiom, asserts the parsed declaration set equals the
    expected set, and fails on sorry/error text in stderr.
  - strip_comments() handles Lean block comments (/- ... -/, nested)
    and "--" inside string literals; the old line-split version did
    neither.
  - lean-toolchain, mathlib_rev and test_file_sha256 are pinned
    against the model environment; the BOUNDARY string is derived
    from the model's verification_boundary (Lean version no longer
    hardcoded).
  - Test.lean is checked the same way as VerifyClassics.lean
    (sorry/sorryAx, #print axioms on a temp copy, stdout/stderr
    recorded). The Test.lean step is a LOCAL re-run, not an
    independent one — the old "independent re-run" wording is gone.
  - Startup and subprocess errors write a FAIL run record instead of
    crashing with no record; --timeout applies to Test.lean too;
    run filenames use microsecond resolution plus a collision counter.
  - MN-VRF policy (frozen spec §3.6/§4.5 tension, see cycle-02-log):
    routine re-runs are logged as standalone run records and pointed
    to by lean-test/runs/latest.json; MN-VRF minting is reserved for
    material events (new theorem, changed Lean file SHA, toolchain /
    Mathlib upgrade, independent re-run). No MN-VRF is minted per
    routine run, and this script never edits the model.

Boundary (from the model environment.verification_boundary): this
type-checks locally against the Mathlib pre-built .olean cache;
upstream Mathlib proofs are NOT recompiled from source. The run
record states that boundary verbatim — it never claims a
from-source recompile.

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them and writes its own run log plus
latest.json.

Usage:
  python3 verify_pipeline.py [--timeout 900]
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEANTEST = HERE / "leantest"
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
VERIFY_FILE = LEANTEST / "Leantest" / "VerifyClassics.lean"
TEST_FILE = HERE / "Test.lean"
RUNS_DIR = HERE / "runs"

ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
FORBIDDEN_AXIOMS = frozenset(
    {"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"}
)
EXPECTED_DECLS = [
    "Nat.infinite_setOfPred_prime",
    "irrational_sqrt_two",
    "Finset.sum_range_id",
    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
]
TEST_DECLS = [
    "two_plus_two",
    "three_dvd_twelve",
    "add_comm_example",
    "sum_first_three",
]
# Test.lean theorems are core-Lean only. Three depend on no axioms;
# three_dvd_twelve depends on [propext] — the `decide` tactic's proof
# pulls propext in through Nat's Decidable instance for (∣)
# (decidable_of_iff), NOT through of_decide_eq_true: probe-verified
# Cycle 4 (5 Dec 2026) that of_decide_eq_true is axiom-free, that
# `decide` on a plain Nat equality is axiom-free, and that `decide`
# on 3 ∣ 12 reports [propext]. Cycle 2's comment blamed
# of_decide_eq_true — that was wrong; the [propext] expectation
# itself was and remains correct (the hardened parser caught the
# original "all four axiom-free" assumption honestly).
TEST_EXPECTED_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# Why each Test.lean declaration has the axioms it has — recorded in
# the run record so a future change is explained, not just flagged.
TEST_AXIOM_REASONS = {
    "two_plus_two": "rfl on a closed Nat equality — no axioms.",
    "three_dvd_twelve": "`by decide` on 3 ∣ 12: propext enters via "
        "Nat's Decidable instance for (∣) (decidable_of_iff), not via "
        "of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
    "add_comm_example": "Nat.add_comm is a core-Lean theorem — no axioms.",
    "sum_first_three": "rfl on a closed Nat equality — no axioms.",
}

ELAN_BIN = Path.home() / ".elan" / "bin"


def env_with_elan():
    env = dict(os.environ)
    if ELAN_BIN.is_dir():
        env["PATH"] = str(ELAN_BIN) + os.pathsep + env.get("PATH", "")
    return env


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def strip_comments(text):
    """Remove Lean comments, honouring string literals and nesting.

    - Line comments: -- to end of line.
    - Block comments: /- ... -/, nestable in Lean.
    - String literals "..." (with \\ escapes) are preserved verbatim,
      so "--" or "/-" inside a string is NOT treated as a comment.
    Newlines are preserved so line numbers survive stripping.
    """
    out = []
    i, n = 0, len(text)
    block_depth = 0
    while i < n:
        if block_depth:
            if text.startswith("/-", i):
                block_depth += 1
                i += 2
            elif text.startswith("-/", i):
                block_depth -= 1
                i += 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            block_depth = 1
            i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i)
            if j == -1:
                break
            out.append("\n")
            i = j + 1
        elif text[i] == '"':
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(text[i:j])
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def parse_axioms(stdout, stderr="", expected=EXPECTED_DECLS,
                 allowed=ALLOWED_AXIOMS):
    """Parse Lean `#print axioms` output into {declaration: [axioms]}.

    Pure function — no I/O. Raises ValueError on any of:
      - sorry/error text in stderr,
      - a declaration reported twice (duplicate),
      - a declaration outside `expected` (extra) or missing from it,
      - an axiom outside `allowed` (includes sorryAx,
        Lean.ofReduceBool, Lean.trustCompiler and any custom axiom).

    Understands both Lean 4 forms:
      'Decl' depends on axioms: [a, b, c]
      'Decl' does not depend on any axioms   -> []
    Long lines may wrap mid-list: the output is whitespace-normalised
    before parsing, so wrapping cannot split a declaration's list.
    """
    if stderr:
        m = re.search(r"\bsorry\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains sorry text: {stderr.strip()[:200]!r}")
        m = re.search(r"\berror\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains error text: {stderr.strip()[:200]!r}")
    flat = re.sub(r"\s+", " ", stdout or "")
    axioms = {}
    for pattern, is_zero in (
        (r"'([^']+)' depends on axioms: \[([^\]]*)\]", False),
        (r"'([^']+)' does not depend on any axioms", True),
    ):
        for m in re.finditer(pattern, flat):
            decl = m.group(1)
            if decl in axioms:
                raise ValueError(f"duplicate axiom report for {decl!r}")
            if is_zero:
                axioms[decl] = []
            else:
                axioms[decl] = [a.strip() for a in m.group(2).split(",")
                                if a.strip()]
    missing = sorted(set(expected) - set(axioms))
    extra = sorted(set(axioms) - set(expected))
    if missing or extra:
        raise ValueError(
            f"axiom declarations do not match expected set: "
            f"missing={missing} extra={extra}"
        )
    for decl, ax_list in axioms.items():
        bad = sorted(set(ax_list) - set(allowed))
        if bad:
            raise ValueError(
                f"forbidden/custom axioms for {decl!r}: {bad} "
                f"(allowed: {sorted(allowed)})"
            )
        forbidden = sorted(set(ax_list) & FORBIDDEN_AXIOMS)
        if forbidden:
            raise ValueError(
                f"forbidden axioms for {decl!r}: {forbidden}"
            )
    return axioms


def classify_subprocess_exit(exit_code, timed_out=False):
    """Classify a subprocess outcome as pass / infra / genuine.

    Pure function — no I/O.
      - timed out, negative return code (killed by a signal, e.g.
        -9 SIGKILL), or 137/143 (OOM-kill / SIGTERM under a
        supervisor, the exit-code form of a VM interruption) are
        infrastructure errors, never verification failures.
      - any other non-zero exit code is a genuine verification
        failure (the proof did not type-check).
      - 0 is a pass.
    """
    if timed_out:
        return "infra"
    if exit_code is None:
        return "infra"
    if exit_code == 0:
        return "pass"
    if exit_code < 0 or exit_code in (137, 143):
        return "infra"
    return "genuine"


def test_axioms_within_allowed(axioms, allowed=ALLOWED_AXIOMS):
    """Subset-only Test.lean axiom gate (Cycle 6, D).

    True iff every declaration's axiom list is a subset of the
    allowed set. Deliberately NOT an exact match: a future
    constructive Nat.instDecidableDvd that drops [propext] from
    three_dvd_twelve must pass, not fail the pipeline.
    Pure function — no I/O.
    """
    return all(set(ax or []) <= set(allowed)
               for ax in (axioms or {}).values())


def mint_decision(result, result_kind, formal_statuses):
    """Decide, in code, whether this run requires an MN-VRF mint.

    Returns {"mint_required": bool, "reason": str}. Only a genuine
    verification FAIL on a formal proof that is currently
    "verified" requires a mint (the status transition
    verified -> failed, spec §3.6/§4.5). PASS and ERROR never
    require one; a FAIL when nothing is currently verified is
    still recorded as mint_required (the operator must confirm
    the transition — the pipeline never mints itself and never
    edits the model, so the mint remains an operator step).
    Pure function — no I/O.
    """
    if result == "FAIL" and result_kind == "verification_failure":
        if "verified" in (formal_statuses or []):
            return {"mint_required": True,
                    "reason": "genuine verification failure on a "
                    "currently-verified formal proof: status "
                    "transition verified -> failed (spec §3.6/§4.5); "
                    "operator must mint an MN-VRF — this script "
                    "never mints one itself."}
        return {"mint_required": True,
                "reason": "genuine verification failure; no formal "
                "proof is currently 'verified' — operator must "
                "confirm the status transition and mint an MN-VRF "
                "if one applies."}
    return {"mint_required": False,
            "reason": f"result {result} ({result_kind}) is not a "
            "status-changing verification failure; no mint."}


def consecutive_error_count(runs_dir, pinned_sha=None):
    """Count trailing ERROR run records (and trailing timeouts).

    Scans run-*.json in runs_dir in filename order (microsecond
    stamps, so filename order is time order) and counts the
    trailing run of result == "ERROR" records, restricted to the
    same pinned verify_file SHA when pinned_sha is given and the
    record carries it. Returns (error_count, timeout_count):
    timeout_count counts trailing ERRORs whose infra_failures or
    detail mention a timeout. Pure function apart from reads.
    """
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        return 0, 0
    files = sorted(p for p in runs_dir.glob("run-*.json"))
    errors = timeouts = 0
    for path in reversed(files):
        try:
            rec = json.loads(path.read_text())
        except (OSError, ValueError):
            break
        if rec.get("result") != "ERROR":
            break
        if pinned_sha:
            env = rec.get("environment", {}) or {}
            sha = env.get("verify_file_sha256") or env.get("pinned_sha256")
            if sha and sha != pinned_sha:
                break
        errors += 1
        blob = json.dumps(rec.get("infra_failures", [])) + " " + \
            json.dumps(rec.get("checks", []))
        if "timeout" in blob.lower():
            timeouts += 1
    return errors, timeouts


def classify_result(failures, infra_failures):
    """Classify a run's result from its failure lists (spec §3.6/§4.5).

    Returns (result, result_kind):
      - a genuine verification failure -> ("FAIL", "verification_failure")
      - infrastructure-only failures  -> ("ERROR", "infrastructure_error")
      - a pipeline_error only         -> ("ERROR", "pipeline_error")
      - no failures                  -> ("PASS", "pass")
    A genuine failure outranks an infrastructure error, so a run that
    both timed out and failed a check is FAIL, not ERROR.
    Pure function — no I/O.
    """
    genuine = [f for f in failures if f not in infra_failures
               and f != "pipeline_error"]
    if genuine:
        return "FAIL", "verification_failure"
    if infra_failures:
        return "ERROR", "infrastructure_error"
    if "pipeline_error" in failures:
        return "ERROR", "pipeline_error"
    return "PASS", "pass"


def boundary_from_model(environment):
    """Derive the run-record boundary from the pinned model environment.

    Uses environment.verification_boundary verbatim when present; the
    Lean/Mathlib version is never hardcoded in this script.
    """
    boundary = (environment or {}).get("verification_boundary")
    if boundary:
        return boundary
    lean = (environment or {}).get("lean_toolchain", "unknown")
    mathlib = (environment or {}).get("mathlib_version", "unknown")
    return (
        f"Type-checked locally against Mathlib {mathlib} "
        f"(Lean {lean}) pre-built .olean cache, "
        f"upstream proofs not recompiled from source."
    )


def run(cmd, cwd, timeout):
    start = time.monotonic()
    proc = subprocess.run(
        cmd, cwd=str(cwd), env=env_with_elan(),
        capture_output=True, text=True, timeout=timeout,
    )
    return proc, time.monotonic() - start


def unique_run_path():
    """Collision-safe run-record path (microsecond stamp + counter)."""
    RUNS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    candidate = RUNS_DIR / f"run-{stamp}.json"
    counter = 1
    while candidate.exists():
        candidate = RUNS_DIR / f"run-{stamp}-{counter}.json"
        counter += 1
    return candidate


def _atomic_write(path, text):
    """Write text to path atomically (tmp file in the same directory
    + os.replace), so a kill mid-write cannot leave a stale PASS or
    a corrupt file. Pure helper — no pipeline logic."""
    path = Path(path)
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    tmp.write_text(text)
    os.replace(tmp, path)


def write_record(record):
    """Write a run record, update latest.json, return (path, sha256).

    Both files are written atomically (tmp + os.replace). The run
    file name is injected into the record as `run_file` BEFORE
    serialising, so the stored record and latest.json both carry
    it (Cycle 4 fix — the Cycle 3 version added `run_record_file`
    to the in-memory dict only after writing, so the stored file
    had no file name at all). `run_record_sha256` is a post-write
    value (the hash of the stored file) and is NOT inside the file
    itself — it is returned for the caller to log.
    """
    RUNS_DIR.mkdir(exist_ok=True)
    out = unique_run_path()
    record = dict(record)
    record["run_file"] = out.name
    text = json.dumps(record, indent=2) + "\n"
    _atomic_write(out, text)
    _atomic_write(RUNS_DIR / "latest.json", text)
    return out, sha256_text(text)


def main():
    timeout = 900
    if "--timeout" in sys.argv:
        timeout = int(sys.argv[sys.argv.index("--timeout") + 1])

    checks = []
    failures = []
    # Transient infrastructure errors (timeout, missing cache/binary,
    # VM interruption) are tracked separately from genuine verification
    # failures — see spec §3.6/§4.5 (Cycle 4). A name lands in
    # infra_failures only via check_infra().
    infra_failures = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        if not ok:
            failures.append(name)
        print(f"  {'PASS' if ok else 'FAIL'} {name} {detail}")

    def check_infra(name, detail=""):
        """Record a transient infrastructure error (result ERROR)."""
        checks.append({"name": name, "ok": False, "detail": str(detail)})
        failures.append(name)
        infra_failures.append(name)
        print(f"  ERROR {name} {detail}")

    print("MATHNET Lean verification pipeline — Cycle 6 (Step 2, v4)")
    started = datetime.now(timezone.utc).isoformat()

    # Defaults so a startup failure still produces a complete record.
    boundary = "unknown (model could not be read)"
    environment_record = {}
    formal_statuses = []
    olean_ok = True
    axioms = {}
    test_axioms = {}
    verify_stdout, verify_stderr = "", ""
    test_stdout, test_stderr = "", ""
    test_axiom_stdout, test_axiom_stderr = "", ""
    verify_exit, verify_dur = None, 0.0
    test_exit, test_dur = None, 0.0
    test_axiom_exit = None

    try:
        # --- 0. Load model pins (toolchain / Mathlib / file SHAs) ---
        model = json.loads(MODEL.read_text())
        env = model.get("environment", {})
        boundary = boundary_from_model(env)
        pinned_verify_sha = env["verify_file_sha256"]
        pinned_toolchain = env["lean_toolchain"]
        pinned_mathlib_rev = env["mathlib_rev"]
        pinned_test_sha = env.get("test_file_sha256")
        if pinned_test_sha is None:
            check("test_file_sha256_pinned_in_model", False,
                  "environment.test_file_sha256 absent from model")
        actual_verify_sha = sha256(VERIFY_FILE)
        actual_test_sha = sha256(TEST_FILE)

        # Both Lean files are pinned by repo-relative path in the model
        # environment (Cycle 3 challenge item (c)); the model is the
        # single source of truth, and both paths must resolve.
        verify_rel = env.get("verify_file")
        test_rel = env.get("test_file")
        repo_root = HERE.parent
        check("verify_file_path_resolves",
              bool(verify_rel) and (repo_root / verify_rel).is_file(),
              f"{verify_rel!r} (repo-relative)")
        check("test_file_path_resolves",
              bool(test_rel) and (repo_root / test_rel).is_file(),
              f"{test_rel!r} (repo-relative)")

        check("verify_file_sha256_matches_model",
              actual_verify_sha == pinned_verify_sha,
              f"{actual_verify_sha[:12]}… vs pinned {pinned_verify_sha[:12]}…")

        # --- 1. Lean toolchain / Mathlib rev pinned against the model ---
        toolchain = (LEANTEST / "lean-toolchain").read_text().strip()
        expected_toolchain = f"leanprover/lean4:v{pinned_toolchain}"
        check("lean_toolchain_matches_model", toolchain == expected_toolchain,
              f"{toolchain!r} vs pinned {expected_toolchain!r}")
        manifest = json.loads((LEANTEST / "lake-manifest.json").read_text())
        mathlib_rev = next(
            (p["rev"] for p in manifest.get("packages", [])
             if p.get("name") == "mathlib"), "unknown")
        check("mathlib_rev_matches_model", mathlib_rev == pinned_mathlib_rev,
              f"{mathlib_rev[:12]}… vs pinned {pinned_mathlib_rev[:12]}…")
        if pinned_test_sha is not None:
            check("test_file_sha256_matches_model",
                  actual_test_sha == pinned_test_sha,
                  f"{actual_test_sha[:12]}… vs pinned {pinned_test_sha[:12]}…")

        environment_record = {
            "lean_toolchain": toolchain,
            "pinned_lean_toolchain": pinned_toolchain,
            "mathlib_rev": mathlib_rev,
            "pinned_mathlib_rev": pinned_mathlib_rev,
            "verify_file": verify_rel,
            "verify_file_sha256": actual_verify_sha,
            "pinned_sha256": pinned_verify_sha,
            "test_file": test_rel,
            "test_file_sha256": actual_test_sha,
            "pinned_test_file_sha256": pinned_test_sha,
        }
        # Formal proofs' current statuses — needed for the in-code
        # mint decision (Cycle 6): only a genuine FAIL on a
        # currently-verified proof requires a mint.
        formal_statuses = [f.get("verification_status")
                           for f in model.get("formal_proofs", [])]

        # --- 1b. .olean cache present? (Cycle 6) ---
        # A missing pre-built cache is an infrastructure error, not
        # a verification failure — detect it upfront and skip the
        # Lean invocations instead of running into a known-broken
        # cache and misreading the result.
        olean_paths = [
            LEANTEST / ".lake" / "build" / "lib" / "lean" / "Leantest"
            / "VerifyClassics.olean",
            LEANTEST / ".lake" / "packages" / "mathlib" / ".lake"
            / "build" / "lib" / "lean" / "Mathlib" / "Data" / "Nat"
            / "PrimeFin.olean",
        ]
        missing_olean = [str(p) for p in olean_paths if not p.is_file()]
        olean_ok = not missing_olean
        if not olean_ok:
            check_infra("olean_cache_present",
                        f"missing: {missing_olean} — infrastructure "
                        "error; Lean runs skipped, not failed")
        else:
            check("olean_cache_present", True,
                  f"{len(olean_paths)} expected .olean files present")

        # --- 2. No sorry in code (block comments / strings honoured) ---
        code = strip_comments(VERIFY_FILE.read_text())
        sorry_hits = re.findall(r"\bsorry\b|\bsorryAx\b", code)
        check("no_sorry_in_verify_file", not sorry_hits, f"hits={sorry_hits}")
        test_code = strip_comments(TEST_FILE.read_text())
        test_sorry = re.findall(r"\bsorry\b|\bsorryAx\b", test_code)
        check("no_sorry_in_test_file", not test_sorry, f"hits={test_sorry}")

        # --- 3. Run VerifyClassics.lean ---
        # Exit-code classification (Cycle 6): a negative code or
        # 137/143 (OOM / SIGKILL / VM interruption) is infrastructure
        # ERROR, not a verification FAIL. A missing binary is the
        # same. Only a plain non-zero exit is a genuine failure.
        # FAIL keeps precedence over ERROR for sorry / SHA mismatch
        # — those are genuine checks above/below and are never
        # downgraded by this classification.
        if not olean_ok:
            print("  SKIP verifyclassics (no .olean cache — see ERROR above)")
        else:
            try:
                proc, verify_dur = run(
                    ["lake", "env", "lean", "Leantest/VerifyClassics.lean"],
                    LEANTEST, timeout)
                verify_exit = proc.returncode
                verify_stdout = proc.stdout or ""
                verify_stderr = proc.stderr or ""
                kind = classify_subprocess_exit(verify_exit)
                if kind == "pass":
                    check("verifyclassics_exit_0", True,
                          f"exit=0 duration={verify_dur:.1f}s")
                elif kind == "infra":
                    check_infra("verifyclassics_exit_0",
                                f"exit={verify_exit} (killed/interrupted) "
                                f"duration={verify_dur:.1f}s — infrastructure "
                                "error, not a verification failure")
                else:
                    check("verifyclassics_exit_0", False,
                          f"exit={verify_exit} duration={verify_dur:.1f}s")
            except subprocess.TimeoutExpired:
                verify_dur = float(timeout)
                check_infra("verifyclassics_exit_0",
                            f"timeout after {timeout}s — infrastructure error, "
                            "not a verification failure (spec §3.6/§4.5)")
            except (FileNotFoundError, OSError) as exc:
                check_infra("verifyclassics_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")

        # --- 4. Parse #print axioms lines (pure function) ---
        # Only parsed when the Lean run completed (exit 0). If it
        # timed out or was killed, parsing empty output would add a
        # spurious genuine failure and misread a timeout as a parse
        # failure — so the parse is skipped, not failed.
        if verify_exit == 0:
            try:
                axioms = parse_axioms(verify_stdout, verify_stderr)
                check("axioms_parse", True, f"parsed {len(axioms)} declarations")
                for decl in EXPECTED_DECLS:
                    got = axioms.get(decl)
                    check(f"axioms_{decl}", set(got or []) == set(ALLOWED_AXIOMS),
                          f"got={got}")
                check("axioms_all_five_present", len(axioms) == 5,
                      f"found={len(axioms)}")
            except ValueError as exc:
                check("axioms_parse", False, str(exc))
                axioms = {}
        elif verify_exit is not None:
            print("  SKIP axioms_parse (VerifyClassics did not complete)")

        # --- 5. Core-Lean smoke test (Test.lean, LOCAL re-run) ---
        if not olean_ok:
            print("  SKIP test_lean (no .olean cache — see ERROR above)")
        else:
            try:
                tproc, test_dur = run(["lean", "Test.lean"], HERE, timeout)
                test_exit = tproc.returncode
                test_stdout = tproc.stdout or ""
                test_stderr = tproc.stderr or ""
                kind = classify_subprocess_exit(test_exit)
                if kind == "pass":
                    check("test_lean_exit_0", True,
                          f"exit=0 duration={test_dur:.1f}s")
                elif kind == "infra":
                    check_infra("test_lean_exit_0",
                                f"exit={test_exit} (killed/interrupted) "
                                f"duration={test_dur:.1f}s — infrastructure "
                                "error, not a verification failure")
                else:
                    check("test_lean_exit_0", False,
                          f"exit={test_exit} duration={test_dur:.1f}s")
            except subprocess.TimeoutExpired:
                test_dur = float(timeout)
                check_infra("test_lean_exit_0",
                            f"timeout after {timeout}s — infrastructure error, "
                            "not a verification failure (spec §3.6/§4.5)")
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_lean_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")

        # --- 6. Test.lean axioms: run a temp copy with #print axioms ---
        # Only probed when Test.lean itself completed (exit 0); a
        # timeout/kill skips the probe instead of failing it.
        # Gate is SUBSET-ONLY (Cycle 6, D): the old exact-match check
        # is removed, so a future constructive Nat.instDecidableDvd
        # that drops [propext] from three_dvd_twelve passes.
        if test_exit != 0:
            print("  SKIP test_axioms probe (Test.lean did not complete)")
        else:
            try:
                with tempfile.NamedTemporaryFile(
                        mode="w", suffix=".lean", delete=False,
                        prefix="mathnet-test-axioms-") as tmp:
                    tmp.write(TEST_FILE.read_text())
                    tmp.write("\n")
                    for decl in TEST_DECLS:
                        tmp.write(f"#print axioms {decl}\n")
                    tmp_path = Path(tmp.name)
                try:
                    aproc, _adur = run(["lean", str(tmp_path)], HERE, timeout)
                    test_axiom_exit = aproc.returncode
                    test_axiom_stdout = aproc.stdout or ""
                    test_axiom_stderr = aproc.stderr or ""
                    kind = classify_subprocess_exit(test_axiom_exit)
                    if kind == "infra":
                        check_infra("test_axioms_parse",
                                    f"axiom probe exit={test_axiom_exit} "
                                    "(killed/interrupted) — infrastructure error")
                    elif test_axiom_exit != 0:
                        check("test_axioms_parse", False,
                              f"axiom probe exit={test_axiom_exit}")
                    else:
                        test_axioms = parse_axioms(
                            test_axiom_stdout, test_axiom_stderr,
                            expected=TEST_DECLS, allowed=ALLOWED_AXIOMS)
                        check("test_axioms_parse", True,
                              f"parsed {len(test_axioms)} declarations")
                        # Subset-only gate (Cycle 6, D): every
                        # declaration's axioms must lie inside the
                        # allowed set, with a recorded reason per
                        # declaration. TEST_EXPECTED_AXIOMS is
                        # documentation only — it is NOT a gate.
                        within = test_axioms_within_allowed(test_axioms)
                        check("test_axioms_within_allowed", within,
                              f"axioms={test_axioms} "
                              f"reasons={TEST_AXIOM_REASONS} "
                              f"(documented expectations, not a gate: "
                              f"{TEST_EXPECTED_AXIOMS})")
                finally:
                    tmp_path.unlink(missing_ok=True)
            except ValueError as exc:
                check("test_axioms_parse", False, str(exc))
                test_axioms = {}
            except subprocess.TimeoutExpired:
                check_infra("test_axioms_parse",
                            f"timeout after {timeout}s — infrastructure error, "
                            "not a verification failure (spec §3.6/§4.5)")
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_axioms_parse",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
    except Exception as exc:  # startup / unexpected failure: record, don't crash
        if isinstance(exc, (subprocess.TimeoutExpired, FileNotFoundError,
                            OSError)):
            check_infra("pipeline_error", f"{type(exc).__name__}: {exc}")
        else:
            check("pipeline_error", f"{type(exc).__name__}: {exc}")

    # Result classification (spec §3.6/§4.5, Cycle 4): a genuine
    # verification failure outranks an infrastructure error; an
    # infrastructure-only run is ERROR, never FAIL, and mints no MN-VRF.
    result, result_kind = classify_result(failures, infra_failures)
    passed = result == "PASS"
    # Consecutive-error escalation (Cycle 6): count the trailing
    # ERROR records on this pinned SHA, including this run if it
    # is one. >=3 consecutive timeouts is a logged BLOCKER — a
    # genuinely broken proof hiding as a timeout must surface,
    # not be logged as ERROR forever.
    _prev_errors, _prev_timeouts = consecutive_error_count(
        RUNS_DIR, pinned_sha=environment_record.get("pinned_sha256"))
    if result == "ERROR":
        _is_timeout = any("timeout" in str(c).lower() for c in checks
                          if not c["ok"]) or \
            "timeout" in json.dumps(infra_failures).lower()
        _consec_errors = _prev_errors + 1
        _consec_timeouts = _prev_timeouts + (1 if _is_timeout else 0)
    else:
        # A PASS (or FAIL) breaks the ERROR streak — the count is
        # consecutive errors, not cumulative ones.
        _consec_errors = 0
        _consec_timeouts = 0
    escalation = None
    if _consec_timeouts >= 3:
        escalation = ("BLOCKER: >=3 consecutive timeouts on pinned "
                      f"verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as a timeout. Do not keep logging ERROR.")
        print(f"\n{escalation}")
    _mint = mint_decision(result, result_kind, formal_statuses)
    record = {
        "pipeline": "MATHNET Cycle 6 — automated Lean verification (Step 2, v4)",
        "run_started_utc": started,
        "run_finished_utc": datetime.now(timezone.utc).isoformat(),
        "result": result,
        "result_kind": result_kind,
        "consecutive_errors": _consec_errors,
        "consecutive_timeouts": _consec_timeouts,
        "escalation": escalation,
        "mint_decision": _mint,
        "boundary": boundary,
        "environment": environment_record,
        "verifyclassics": {
            "exit_code": verify_exit,
            "duration_seconds": round(verify_dur, 1),
            "axioms": axioms,
            "stdout": verify_stdout,
            "stderr": verify_stderr,
        },
        "test_lean": {
            "exit_code": test_exit,
            "duration_seconds": round(test_dur, 1),
            "stdout": test_stdout,
            "stderr": test_stderr,
            "axioms_probe_exit_code": test_axiom_exit,
            "axioms": test_axioms,
            "axiom_reasons": TEST_AXIOM_REASONS,
            "axioms_probe_stdout": test_axiom_stdout,
            "axioms_probe_stderr": test_axiom_stderr,
        },
        "checks": checks,
        "failures": failures,
        "infra_failures": infra_failures,
    }

    try:
        out, record_sha = write_record(record)
        record["run_record_sha256"] = record_sha
        print(f"\nRun record: {out} (sha256 {record_sha[:12]}…) "
              f"+ latest.json")
    except Exception as exc:
        print(f"\nWARNING: could not write run record: {exc}",
              file=sys.stderr)
    print(f"RESULT: {result} ({result_kind}) — {len(checks)} checks, "
          f"{len(failures)} failures: {failures}")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # last-resort ERROR record, never silent
        try:
            RUNS_DIR.mkdir(exist_ok=True)
            record = {
                "pipeline": "MATHNET Cycle 6 — automated Lean verification (Step 2, v4)",
                "run_started_utc": datetime.now(timezone.utc).isoformat(),
                "run_finished_utc": datetime.now(timezone.utc).isoformat(),
                "result": "ERROR",
                "result_kind": "pipeline_error",
                "boundary": "unknown (pipeline crashed before model load)",
                "environment": {},
                "error": f"{type(exc).__name__}: {exc}",
                "checks": [{"name": "pipeline_crash", "ok": False,
                            "detail": str(exc)}],
                "failures": ["pipeline_crash"],
                "infra_failures": [],
            }
            out, _sha = write_record(record)
            print(f"ERROR record written: {out}", file=sys.stderr)
        except Exception:
            pass
        print(f"pipeline crashed: {exc}", file=sys.stderr)
        sys.exit(1)
```

# WS-F test-run log — independent replay script + L4 attestation rule

Date: 2026-12-06 (UTC). Workdir: `~/workspace/commercial/mathnet`.
Machine: this VM (Linux x86_64). Lean 4.36.0 at `~/.elan/bin`
(not on PATH — the script's elan fallback was exercised on every
run below). The workspace is **not** a git checkout, so every
attestation records `git_commit: "no-git"` — recorded honestly,
not worked around.

Shipped script SHA-256:
`23ad7a8969bc18818fcfa13c92096259eae39e2e2e569e47c764747d900abb4b`
(`scripts/independent_verify.sh`). `model/evidence_layers.py`
SHA-256:
`d293e3ad2533c5374371bb9388436d8ed8d83c24f1b1240e355ef086192663d1`.
Model JSON untouched (SHA-256
`315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1`
before and after WS-F).

## Run 1 — repo root (first script version)

Command:

```bash
cd ~/workspace/commercial/mathnet
bash scripts/independent_verify.sh "cycle23-test-run (Muse, not independent)"
```

Output (verbatim):

```
MATHNET independent replay
  repository root : /home/hatch/workspace/commercial/mathnet
  model           : /home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
  verify file     : /home/hatch/workspace/commercial/mathnet/lean-test/leantest/Leantest/VerifyClassics.lean
  verifier        : cycle23-test-run (Muse, not independent)
  note: lake not on PATH; using /home/hatch/.elan/bin/lake
  lean            : Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
  replaying       : (cd lean-test/leantest && lake env lean Leantest/VerifyClassics.lean)
  lean exit code  : 0
  result          : PASS
  declarations    : 30 checked (VerifyClassics.lean asks for 30)
  attestation     : /home/hatch/workspace/commercial/mathnet/model/attestations/ATT-20261206T220522Z.json
```

Exit 0. Wall time 22.9s (`time`); attestation
`duration_seconds: 23.7` (cold cache). Attestation preserved as
`cycle23-work/ws-f/test-attestation-repo-root.json`. Axiom
parsing verified against ground truth: primed name
`Nat.find_min'` parsed; zero-axiom declarations
(`Function.cantor_surjective`, `Nat.find_spec`, `Nat.find_min'`,
`Nat.mod_lt`) parsed from "does not depend on any axioms" lines;
every FML record's `axioms_used` in the model exactly matches
the replay's per-declaration lists (checked programmatically,
no diffs). With this unconfirmed attestation in place,
`collection_stats` still derived L4 absent 0/26 with the note
citing "independence not confirmed" — the confirmation gate
held on a real file, not only synthetics.

## Run 2 — from scripts/ (path independence)

Command:

```bash
cd ~/workspace/commercial/mathnet/scripts
bash independent_verify.sh "cycle23-test-run-2 from-scripts-dir (Muse, not independent)"
```

Exit 0, PASS, 30/30 declarations, wall time 6.3s (warm cache).
Attestation `ATT-20261206T220538Z.json`, preserved as
`cycle23-work/ws-f/test-attestation-scripts-dir.json`. Paths
resolved to the repository root correctly from `scripts/`.

## Script polish + Run 3 — final shipped script, repo root

After the FAIL-path tests (below), one wording fix was made to
a FAIL reason ("lake env lean did not run (see preflight
failure above)"). The PASS path was untouched, but the script
was re-run so the recorded evidence matches the shipped bytes:

```bash
cd ~/workspace/commercial/mathnet
bash scripts/independent_verify.sh "cycle23-test-run (Muse, not independent)"
```

Exit 0, PASS, 30/30 declarations, wall time 6.5s, attestation
`ATT-20261206T220658Z.json` with `duration_seconds: 7.2`,
`independent_party_confirmed: false`, `git_commit: "no-git"`,
`verify_file_sha256` equal to the model pin
`21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190`.
Preserved as `cycle23-work/ws-f/test-attestation-final-script.json`.

## Cleanup (shipped tree)

All three test attestations were **deleted from
`model/attestations/`** after copying to `cycle23-work/ws-f/`
as evidence. The shipped directory contains only `README.md`
and `ATT-EXAMPLE.json` (example built from Run 1's genuine
axiom lists; `independent_party_confirmed: false`, so it earns
nothing). Post-cleanup check: loader reads exactly
`ATT-EXAMPLE.json`; L4 present 0/26; established 26;
mean strength 75; mean depth 4.961538461538462 — identical to
the pre-change baseline
(`cycle23-work/ws-f/baseline/baseline-stats.json`).

## FAIL-path tests (stub lake, fake roots in /tmp)

`cycle23-work/ws-f/test_script_fail.sh` — output in
`script-fail-test-output.txt`. All pass:

- FAIL-A: `sorryAx` in log → FAIL attestation + exit 1
  (evidence: `fail-attestation-sorryax.json`).
- FAIL-B: lake missing → FAIL attestation + exit 1
  (evidence: `fail-attestation-no-lake.json`).
- FAIL-C: Lean exit 1 with clean log → FAIL attestation +
  exit 1 (evidence: `fail-attestation-lean-exit.json`).
- FAIL-D: verify-file SHA drifted from model pin → FAIL
  attestation + exit 1.
- PASS-stub: clean stub log → PASS attestation, 30
  declarations, exit 0.

## L4 break-tests

`cycle23-work/ws-f/break_l4.py` — output in
`break-l4-output.txt`. **40/40 cases pass**, covering: shipped
example earns nothing; confirmed PASS earns L4 26/26 (primes
strength 75→95, depth 5→6; Cantor renormalised 72→94, depth
4→5; mean strength 95, mean depth 155/26; established count
unchanged); SHA mismatch, FAIL result, incomplete confirmation,
uncovered declaration, `sorryAx`, non-standard axiom,
inconsistent `declarations_checked`, Mathlib-rev mismatch all
derive absent with explanatory notes; malformed JSON, unknown
schema version/type, missing fields and ill-typed fields raise;
non-ATT files ignored; missing directory yields none; legacy
route requires a named party + note; multiple attestations
resolve to the latest qualifying one; real
`model/attestations/` untouched by the tests.

## Honest limits observed

- The script assumes the leantest project's Mathlib `.olean`
  cache is present; it does not fetch it (README gives the
  `lake exe cache get` step). On this VM the cache was present.
- `git_commit` is `"no-git"` here because this workspace is not
  a checkout; in a real clone it records the replayed commit.
- Warm-cache replay is ~7s on this VM; cold was ~23s. A
  reviewer without the cache pays the `lake exe cache get`
  download once.
- The replay type-checks against the prebuilt Mathlib cache;
  it does not recompile Mathlib from source (same boundary as
  L3, stated in the README).

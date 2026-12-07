# MATHNET attestations — evidence layer L4 (independent re-verification)

This directory holds independent-replay attestations for MATHNET.
An attestation here is the **only** way a theorem earns evidence
layer **L4 (Independent re-verification)**, worth 20 of the 100
Evidence Strength points and one of the six Layer Depth layers.

## What L4 is, and why it is empty

MATHNET's six evidence layers are derived in
`model/evidence_layers.py`. L1–L3 and L5–L6 rest on literature,
structured proofs, MATHNET's own Lean runs, computational checks
and the challenge log. L4 is different in kind: it records that
**someone independent of MATHNET's builders** re-ran the Lean
verification and got the same result. AI agreeing with AI is not
independent verification, so no run by Muse, Gemini, or anyone
building MATHNET can ever earn this layer — including the test
runs used to develop the replay script itself.

Until a confirmed attestation (below) covers a theorem's formal
declaration, that theorem's L4 is **absent**, shown honestly in
the app. This is backlog item **MN-BL-11**. The words "human
checked" stay held back until L4 is present via a confirmed
attestation; nothing in this directory changes that by itself.

## How an external party produces an attestation

One command, from a checkout of this repository:

```bash
bash scripts/independent_verify.sh "Your Name, Your Affiliation"
```

(Running it from `scripts/` works too; paths resolve from the
script's own location. `--help` prints the full description.)

### Prerequisites — exactly what the script assumes

- `bash` and `python3` on PATH.
- The pinned Lean toolchain: **Lean 4.36.0** with **Mathlib
  v4.36.0, revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`**,
  via `lake`/`elan`. If `lake` is not on PATH but
  `~/.elan/bin/lake` exists, the script uses it and says so.
- The repository's own lake project at `lean-test/leantest`
  (its `lean-toolchain` and `lakefile.toml` already pin the
  versions above) **with Mathlib's prebuilt cache available**.
  The script does *not* download or build Mathlib. If the cache
  is missing, fetch it first:

  ```bash
  cd lean-test/leantest && lake exe cache get
  ```

  Boundary, stated plainly: the replay type-checks
  `VerifyClassics.lean` against Mathlib's prebuilt `.olean`
  cache. It does not recompile Mathlib's proofs from source.
  That is the same boundary MATHNET's own L3 verification
  records.

### What the script does

1. SHA-256 hashes `model/mathnet-model-v1.json` and
   `lean-test/leantest/Leantest/VerifyClassics.lean`.
2. Records `lake env lean --version`.
3. Replays `(cd lean-test/leantest && lake env lean
   Leantest/VerifyClassics.lean)`, capturing the full log.
4. Parses the `#print axioms` report (including primed names
   such as `Nat.find_min'` and "does not depend on any axioms"
   lines) and checks:
   - Lean exited 0;
   - the verify file's SHA-256 equals the pin recorded in
     `model.environment.verify_file_sha256` (a replay of any
     other file proves nothing about what MATHNET ships);
   - the Lean version contains the pinned toolchain `4.36.0`;
   - the axiom report covers **exactly** the declarations
     `VerifyClassics.lean` asks about — no missing, no extra;
   - every declaration's axioms are within
     `{propext, Classical.choice, Quot.sound}`, and the log
     mentions neither `sorry` nor `sorryAx`.
5. Writes `model/attestations/ATT-<UTC>.json` and prints the
   path. Exit code 0 means PASS, 1 means FAIL.

Failures are preserved, never hidden: a failed replay still
writes an attestation with `result: "FAIL"` and an
`error_excerpt` (reasons plus the log tail), and exits 1. A
FAIL attestation earns nothing, but it stays on record.

## From attestation to L4: submission and confirmation

The script always writes `independent_party_confirmed: false`.
Confirmation is a separate human act, because a script cannot
judge its own independence:

1. The external reviewer runs the script and sends the
   resulting `ATT-<UTC>.json` to the MATHNET maintainers.
2. The maintainers verify the reviewer's independence
   out-of-band (who they are, that they are not a MATHNET
   builder, that the run was on their own machine) and re-check
   the attestation's hashes against the model pins.
3. Only then do the maintainers commit the attestation to this
   directory with `independent_party_confirmed: true` and two
   added fields: `confirmed_by` (who confirmed) and
   `confirmed_at` (UTC timestamp). The reviewer's original
   fields are not edited.

L4 is then derived per theorem by `model/evidence_layers.py`.
A confirmed attestation earns L4 **only for the theorems whose
main formal declaration it actually covers**: the attestation's
`axioms` map must contain the theorem's `mathlib_declaration`
with axioms within the standard set and no `sorryAx`. A partial
replay earns L4 for the covered theorems only. The attestation
must also have `result: "PASS"`, `schema_version: 1`,
`attestation_type: "independent_lean_replay"`, a
`verify_file_sha256` equal to the model's pin, a `mathlib_rev`
equal to the model's pin, and `declarations_checked` consistent
with its `axioms` map. When L4 is present, the app note names
the verifier, the replay date, the confirming maintainer and
the attestation file. When it is absent, the note says why —
including which attestations are on record and what blocks
each one.

There is also a legacy route kept for compatibility: a theorem
record may carry `independent_reverification.status: "present"`
(e.g. a second proof-assistant formalisation), but only with a
non-empty note **and** a named external party in one of the
`attestation_ref` / `second_assistant` / `external_party`
fields. An unnamed claim earns nothing.

Malformed attestation files fail loudly: unparseable JSON, an
unknown `schema_version`, or a structurally defective record
makes the build raise an error rather than silently skipping
the file. Fix or remove the file; never edit around it.

## Attestation schema (version 1)

| Field | Meaning |
|---|---|
| `schema_version` | Always `1`. Unknown versions are rejected loudly. |
| `attestation_type` | Always `"independent_lean_replay"`. |
| `verifier_identity` | Who ran the replay (script argument; default `anonymous-external-verifier`). |
| `independent_party_confirmed` | Always `false` from the script. Set `true` only by maintainers after out-of-band confirmation. |
| `confirmed_by` / `confirmed_at` | Added by maintainers at confirmation time. Both required for L4. Absent in script output. |
| `timestamp_utc` | When the replay finished (UTC, `YYYY-MM-DDTHH:MM:SSZ`). |
| `git_commit` | Repository commit replayed, or `"no-git"` outside a checkout. |
| `model_sha256` | SHA-256 of `model/mathnet-model-v1.json` at replay time (provenance; not an L4 gate — the verify-file pin is). |
| `verify_file_sha256` | SHA-256 of `VerifyClassics.lean` replayed. Must equal the model pin to qualify. |
| `lean_version` | Full `lake env lean --version` line. |
| `mathlib_rev` | Mathlib revision from the model pin. Must equal the pin to qualify. |
| `platform` | Reviewer's platform string. |
| `declarations_checked` | Number of declarations in the axiom report. Must equal the size of `axioms`. |
| `axioms` | Map of declaration name → axiom list, exactly as Lean reported (empty list = depends on no axioms). |
| `result` | `"PASS"` or `"FAIL"` (see checks above). |
| `duration_seconds` | Wall time of the replay script run. |
| `error_excerpt` | `null` on PASS; on FAIL, the reasons plus the Lean log tail. |

`ATT-EXAMPLE.json` in this directory is a format specimen: its
axiom lists were copied from a real replay, but its identity is
"EXAMPLE — not a real attestation" and its confirmation flag is
false, so it earns nothing. Its hashes will go stale as the
model evolves; that is harmless precisely because the
confirmation flag gates it.

## Truth bar

- Muse and Gemini runs **never** count as independent
  verification, however they are labelled. Their attestations
  stay `independent_party_confirmed: false` forever.
- A PASS attestation from a genuine external party still earns
  nothing until maintainers confirm independence out-of-band
  and record `confirmed_by` / `confirmed_at`.
- FAIL attestations are kept. Deleting one to make the record
  look cleaner would break the rule this directory exists to
  enforce.
- "Human checked" wording for MATHNET as a whole stays held
  back until L4 is present via a confirmed attestation.

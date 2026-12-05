# MATHNET — Technical Specification

**Project:** MATHNET — Global Mathematical Intelligence Network
**Document:** 02 — Technical Specification (canonical data model + verification architecture)
**Owner:** Jake Riley (UK)
**Date:** 5 December 2026
**Status:** FROZEN — 5 December 2026. No feature expansion until a working prototype exists (see §10).

## 0. Document control

| Item | Detail |
|---|---|
| Purpose | Canonical data model, verification architecture, status taxonomy and proof-page design for MATHNET, plus the record schema for the MVP's initial collection. |
| Constraints | £0 spend. No purchases. No publishing. No invented facts — no invented theorem statements, authors, publications, dates or verification results. Prices in £ first (no prices arise in this spec). |
| Companion docs | 01 — mission/charter (separate document). This spec is the technical companion. |

### Scope-change log

- **5 Dec 2026 ~4:38pm — Proven-only scope (Jake).** MATHNET is ONLY for proven mathematical proofs. Open problems, conjectures and unproven claims are NOT content. Frontier/conjecture material (e.g. Riemann, P vs NP) is OUT. If a record cannot be shown as proven, it does not go in. The status taxonomy (§5) is retained in full for reference, but the MVP collection admits only **PROVED / FORMALLY VERIFIED / INDEPENDENTLY REPRODUCED / PEER REVIEWED** records — no CONJECTURED / OPEN / UNVERIFIED content in the prototype. Verification classifications must be visible on every proof page. Credibility of the mathematics comes first: mathematical maturity, proof ancestry, AI discovery and formal verification are the identity — not collecting every proof available.
- **5 Dec 2026 ~4:39pm — Five evidence dimensions (Jake).** The main collection holds established mathematical results with traceable proofs, but a theorem does NOT need a Lean formalisation to qualify — a theorem can be mathematically established without being Lean-verified. Five separate evidence dimensions are shown on every proof page, never conflated (§3.3). AI discovery history is preserved as three separate things (§3.4); AI formalisation of an existing theorem is NEVER presented as discovery of a new theorem. Credibility and mathematical provenance take priority over database size — a small, fully traceable collection beats a large, unverified one.
- **5 Dec 2026 ~4:40pm — Proof Ancestry Timeline (Jake).** Every theorem page shows a timeline of its ancestry: the definitions, lemmas, earlier theorems and proofs it depends on, in the order they were established, with dates/authors/sources where traceable, and the dependency links between them — what came first, what it rests on, what it then enabled (§3.5, §6.3). Only traceable, sourced ancestry: no invented links, no guessed dates. If an ancestor's date or author is unknown, say so plainly.
- **5 Dec 2026 ~8:45pm — MN-VRF reserve policy (Jake, via "do what you suggest best", ~8:43pm).** Routine Lean re-runs no longer mint a new `MN-VRF` record each time. A routine re-run (same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` for that proof) is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (`{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`). An `MN-VRF` record is minted only for a material event: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure, which always mints an `MN-VRF` under §4.5). Reason: minting a record per routine re-run would inflate verification counts, change the prototype footer and force a model version bump on every run, without adding evidence. Previous wording (§3.6, §4.5) required a new `MN-VRF` per re-run; §3.6 and §4.5 are amended in place to the new rule, and no other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~9:05pm — Failure vs infrastructure error split (correction to the Cycle 3 amendment; authorised under the Autonomous Evolution Directive, Jake 5 Dec 2026).** A genuine verification failure mints an `MN-VRF` on status transition (§4.5). A transient infrastructure error (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) is logged as a standalone run record with result `ERROR` — no status change, no `MN-VRF` minted. §3.2.5 now reads "one material execution … (see §3.6)"; §3.6 and §4.5 are amended in place to the new rule, and the model/prototype must surface a non-`PASS` `lean-test/runs/latest.json` (latest-run pointer) so staleness is visible. Reason: under the Cycle 3 wording a single hiccup would have minted a failure `MN-VRF` and then a success `MN-VRF` on the next re-run — flapping pairs with no evidential value. No other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~9:45pm — Error-state policy for the latest-run line, and hardening of the failure/infrastructure split (Cycle 6, Gemini Cycle 5 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) If `lean-test/runs/latest.json` is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, the prototype generator FAILS LOUDLY and ships nothing — a build must never silently carry a stale or unverifiable latest-run line. (2) If the latest run is `ERROR` or `FAIL`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR/FAIL (<timestamp>) — verification status unconfirmed" — and the footer qualifies the verification-runs count, so the per-proof "Formal Lean verification: present" rows (which record the MN-VRF history) and the footer count do not stand unqualified beside a non-PASS latest run. The banner policy is chosen over refusing the build because a transient ERROR should not block the whole page while the MN-VRF history is still on record; the banner makes the non-PASS state unmissable instead. (3) Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, not FAIL; a missing `.olean` cache is detected upfront and treated as ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; `latest.json` is written atomically (tmp + `os.replace`); consecutive ERRORs are counted and >=3 consecutive timeouts on the same pinned SHA escalates as a logged BLOCKER. (4) The Test.lean axiom gate is subset-only: the exact-match check is removed, so a future constructive `Nat.instDecidableDvd` that drops `[propext]` does not fail the pipeline. §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event). Live build v7 has no latest-run line at all and is pre-latest-run-line — it is not marked as anything it is not.
- **5 Dec 2026 ~10:20pm — ERROR/FAIL split, per-declaration axiom gates, and fail-closed builds (Cycle 8, Gemini Cycle 7 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) ERROR and FAIL are now different policies, not one banner: ERROR means the check did not complete, so the page renders a banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; FAIL means a proof is refuted, so the generator REFUSES the build entirely (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model — a FAIL build is only possible once every affected proof has already been flipped to failed, so a refuted proof can never be shipped beside a "verified" label. This closes the open manual-operator mint gap for the FAIL case: a genuine FAIL can no longer sit un-minted while the page still claims verified. (2) The Test.lean axiom gate is now a per-declaration upper bound: set(got) <= set(TEST_MAX_AXIOMS[decl]) — two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"] — replacing the Cycle 6 global subset gate, which let a Classical.choice / Quot.sound regression into a zero-axiom declaration pass silently. The same per-declaration <= rule now applies to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality, which would have failed a future constructive Mathlib proof that drops an axiom. TEST_AXIOM_REASONS is documentation only and must not be emitted as a verified fact. (3) A sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, never ERROR; a missing pinned Lean file is a genuine FAIL, never an infrastructure ERROR. (4) Escalation now fires on >=3 consecutive ERRORs of any kind, not only timeouts, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. (5) The mint decision is fixed: only a genuine FAIL on a currently-verified proof requires an MN-VRF mint; a FAIL on a proof already failed requires no mint (no status transition). §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No MN-VRF is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~11:30pm — FAIL lifecycle reconciliation, observed-value pins, anchor pins for tombstones/environment, CI fetch-depth (Cycle 10, Gemini Cycle 9 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) The genuine-FAIL flip is one atomic operator step: a formal proof's verification_status goes to "failed" AND its proof's formal_lean_verification dimension goes to "absent", with the MN-VRF mint (§4.5). The generator's FAIL refusal now fires on either condition still un-flipped (§3.6/§4.5 amended in place); test_model.py T6b is reconciled with this lifecycle — a "failed" formal proof passes T6b exactly when the latest run is FAIL and the owning proof's dimension 3 is "absent" (previously T6b required "verified" unconditionally, so the required flip made the model suite fail — a deadlock, not a rule change). The prototype's checkTag is derived from dimension 3 ("lean" iff present, else "none"), never hardcoded. (2) T12g now checks the OBSERVED lean_toolchain / mathlib_rev in latest.json against the model pins, not only the pinned copies; R9 now asserts the banner's result group equals the run result and its timestamp group equals run_finished_utc (Cycle 8 claimed this but only ever checked the wording group). (3) The chain anchor now also pins the tombstones list and environment block hashes plus the tombstone count (high-water mark — tombstones are append-only); test_model.py T10g recomputes them. Residual limit: a tombstone SWAP (delete the real one, add a fake one, keep the count, re-anchor) still passes the automated checks — only the git diff catches it. (4) The pipeline is v6: test_axioms_within_max() no longer vacuously passes on an empty axiom map, and step 4 requires an EXPLICIT max bound for every expected declaration (an unknown declaration must never silently default to the full allowed set). (5) CI: the checkout is full history (fetch-depth: 0) and check_anchor_history.py FAILS LOUDLY when its base ref is missing from the clone instead of silently skipping the history rules; the run-*.json file latest.json points at must be committed with it (T12c/T12f need it on disk in CI). The first live GitHub Actions run is still NOT observed. §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No MN-VRF is minted for this amendment itself (it is not a verification event).

---

## 1. Purpose and scope

MATHNET is a proof repository, knowledge graph, progressive learning system (Levels 1–6), Lean 4 + Mathlib verification platform, and AI research lab.

**In scope (prototype):**
- A repository of **proven** mathematical results with traceable proofs and traceable ancestry.
- Formal verification of proofs in Lean 4 + Mathlib, with reproducible, recorded verification runs.
- A knowledge graph of dependencies between results.
- Progressive learning pathways (Levels 1–6) built only on admitted, proven material.
- Visualisations of the dependency graph and of each theorem's ancestry timeline.
- Honest recording of what AI systems genuinely discovered, formalised, or verified — as three separate things.

**Out of scope (prototype):**
- Open problems, conjectures, unproven claims — as content. They are not collected, listed, or displayed as collection items. (The status taxonomy keeps their definitions for reference only; see §5.)
- Any claim that a result is proven when the evidence does not support it.
- Publishing, selling, or public release — separate go-ahead required.
- Any spend.

## 2. Design principles

1. **Proven only.** Admission to the collection requires proof. A record that cannot be shown as proven does not enter, whatever its interest.
2. **Traceability over size.** Every claim on a proof page points to a source, a verification run, or a named reviewer. A small, fully traceable collection beats a large, unverified one.
3. **Evidence dimensions are separate.** The five dimensions in §3.3 are recorded and displayed independently. A proof may score on literature and peer review without formal verification — and that is fine. No dimension is inferred from another.
4. **Formalisation ≠ discovery.** Translating an existing result into Lean is formalisation, not discovery. The three AI contributions in §3.4 are recorded separately and never conflated.
5. **Verification is reproducible or it does not count.** A "verified" label requires the exact source compiling in the exact declared environment, with the run recorded. Anything less is not labelled verified.
6. **Unknown is a valid value.** Where a date, author, source or evidence state is not known, the record says `unknown` — it is never guessed, interpolated, or filled from a similar record.
7. **No invented facts.** No theorem statement, author, publication, date, or verification result is entered without a source. Placeholder/example values in this spec are marked as examples and are not data.
8. **Immutable history.** Records are never edited in place. Changes create new versions; old versions remain readable.

---

## 3. Canonical data model

### 3.1 Identity and ID scheme

- Every record has a **stable, unique, human-readable public ID**, never reused and never reassigned, even after supersession or withdrawal.
- Format: `MN-<TYPE>-<NNNNNN>` — six-digit zero-padded sequence per type, e.g. `MN-THM-000001`, `MN-PRF-000042`. (These are format examples, not real records.)
- Internal storage may also carry a UUID, but the public ID is the canonical reference used in links, citations and logs.
- IDs are minted at record creation, in creation order. No ID is ever minted for a record that does not yet exist.
- Every record carries: `id`, `created_at` (UTC ISO 8601), `created_by` (contributor ID or AI-agent ID), `current_version` (integer, starts at 1), `status` (see §5), and `revision_history` (see §3.6).

Entity types and ID prefixes:

| Prefix | Entity | One record represents |
|---|---|---|
| `MN-THM` | Theorem / Statement | One mathematical statement (theorem, lemma, corollary, proposition) |
| `MN-PRF` | Proof (informal) | One human-readable proof of one theorem |
| `MN-FML` | Formal proof | One Lean 4 formalisation of one proof |
| `MN-ATT` | Proof attempt | One attempt at a proof (accepted or not; failed attempts kept, never labelled verified) |
| `MN-VRF` | Verification run | One execution of a formal proof against a pinned environment (§4) |
| `MN-DEP` | Ancestry / dependency link | One directed dependency between two records (§3.5) |
| `MN-SRC` | Literature source | One publication, preprint, book, or archival source |
| `MN-CON` | Contributor | One human contributor (author, reviewer, editor) |
| `MN-AGT` | AI agent | One AI system/version that contributed (discovery, formalisation, or verification) |
| `MN-PTH` | Learning pathway | One ordered learning path across Levels 1–6 |
| `MN-VIS` | Visualisation | One generated visual (graph view, ancestry timeline render, diagram) |

### 3.2 Entity schemas

#### 3.2.1 Theorem / Statement (`MN-THM`)

The core collection record. A theorem record exists only for a result that is **established with a traceable proof** (see admission rule, §5.2).

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-THM-NNNNNN` |
| `discipline` | string (controlled list) | Yes | e.g. number theory, analysis, algebra, geometry, topology, logic, combinatorics, probability. List is extensible only by editorial decision; free text is not accepted. |
| `title` | string | Yes | Short human title, as given in the source. |
| `formal_statement` | text (Lean / formal notation) | If formalised | The statement as formalised; empty until a formalisation exists. A theorem does **not** need this to qualify. |
| `informal_statement` | text | Yes | The statement in ordinary mathematical language, quoted or faithfully paraphrased from the source, with source cited. |
| `definitions` | list of text + source refs | Yes | Definitions the statement relies on, each with its own source. |
| `assumptions` | list of text | Yes | Explicit assumptions/hypotheses of the statement. Empty list means none stated — never omitted silently. |
| `difficulty` | enum | No | `introductory / intermediate / advanced / research` (editorial judgement, recorded with the name of who assigned it). |
| `level` | integer 1–6 | Yes for pathway use | Lowest learning level at which the result appears (see §7). |
| `author` | list of `MN-CON` refs | Yes, or `unknown` | Original author(s) of the result. `unknown` is allowed and shown as such. |
| `publication_reference` | `MN-SRC` ref(s) | Yes, or `unknown` | Where the result was established. |
| `source_url` | URL(s) | If available | Link to the source. Must resolve to the cited source; a dead link is recorded as dead, not replaced silently. |
| `date` | date or `unknown` | Yes | Date the result was established (publication date, or earliest traceable date). `unknown` allowed — never guessed. |
| `proofs` | list of `MN-PRF` refs | Yes (≥1) | At least one admitted proof is required for admission. |
| `formalisation_status` | enum | Yes | `none / in_progress / formalised / formalised_and_verified` — see §4. `none` is a legitimate value. |
| `verification_status` | enum | Yes | `not_attempted / pending / verified / failed / superseded` — driven only by `MN-VRF` records (§4). |
| `evidence` | object | Yes | The five evidence dimensions, §3.3. |
| `ai_contribution` | object | Yes | The three-way AI split, §3.4. All three sub-fields default to `none` unless evidenced. |
| `prerequisites` | list of `MN-THM` refs | Yes (may be empty) | Results this theorem directly depends on. Derived from `MN-DEP` records; empty means no traced prerequisites yet, not "none exist". |
| `dependents` | list of `MN-THM` refs | Yes (may be empty) | Results known to depend on this one. |
| `human_review_status` | enum | Yes | `unreviewed / in_review / reviewed / disputed` + reviewer `MN-CON` ref and date when reviewed. |
| `revision_history` | list | Yes | See §3.6. |
| `status` | enum | Yes | Status taxonomy, §5. MVP admission: only PROVED / FORMALLY VERIFIED / INDEPENDENTLY REPRODUCED / PEER REVIEWED. |

#### 3.2.2 Proof — informal (`MN-PRF`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-PRF-NNNNNN` |
| `theorem_id` | `MN-THM` ref | Yes | The statement this proves. |
| `title` | string | Yes | e.g. "Proof via induction (as in [source])". |
| `proof` | text | Yes | Full human-readable proof, with steps. Quoted from source where applicable, with citation. |
| `technique` | string (controlled list) | Yes | e.g. induction, contradiction, construction, diagonalisation, analytic, combinatorial, computational. Extensible by editorial decision. |
| `author` | list of `MN-CON` refs, or `unknown` | Yes | Author(s) of this proof (may differ from the theorem's author). |
| `publication_reference` | `MN-SRC` ref(s) | If available | Where this proof appears. |
| `source_url` | URL(s) | If available | |
| `date` | date or `unknown` | Yes | Date of this proof. |
| `formalisation` | `MN-FML` ref, or none | No | Linked when a formalisation exists. |
| `verification_status` | enum | Yes | As for theorems; driven by verification runs on the linked formalisation. |
| `human_review_status` | enum | Yes | As for theorems. |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.3 Formal proof (`MN-FML`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-FML-NNNNNN` |
| `proof_id` | `MN-PRF` ref | Yes | The informal proof formalised. |
| `lean_source` | text (Lean 4 source) | Yes | Exact source text. Stored verbatim; this is the artefact that is compiled. |
| `lean_version` | string | Yes | Exact Lean toolchain version string as recorded at build time (see §4.2). |
| `mathlib_version` | string | Yes | Exact Mathlib version/commit SHA as recorded at build time (see §4.2). |
| `dependencies` | list | Yes | Dependency manifest: every library + exact version/commit, copied from the build manifest (§4.2). |
| `verification_logs` | list of `MN-VRF` refs | Yes (may be empty) | Every run, pass or fail. |
| `verification_status` | enum | Yes | `not_attempted / pending / verified / failed`. Set only by a recorded run. |
| `axioms_used` | list of strings | On verification | Output of `#print axioms` (or equivalent) from the successful run; empty until verified. |
| `author` | list of `MN-CON` / `MN-AGT` refs | Yes | Who produced the formalisation — human, AI agent, or both, recorded separately. |
| `date` | date | Yes | Date the formalisation was created. |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.4 Proof attempt (`MN-ATT`)

Records work in progress and failed attempts. Attempts are first-class records: they are never deleted, never hidden, and never labelled verified.

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-ATT-NNNNNN` |
| `theorem_id` | `MN-THM` ref | Yes | |
| `attempt_type` | enum | Yes | `human / ai_generated / ai_assisted / ai_formalised` (see §6). |
| `agent_id` | `MN-AGT` ref | If AI-involved | Which AI system/version made or assisted the attempt. |
| `content` | text / Lean source | Yes | The attempt as submitted. |
| `outcome` | enum | Yes | `accepted / rejected / failed_verification / incomplete / withdrawn`. |
| `verification_run` | `MN-VRF` ref | If run | The run that decided the outcome, if any. |
| `failure_reason` | text | If failed/rejected | What went wrong, in plain terms. |
| `author` | `MN-CON` / `MN-AGT` ref | Yes | |
| `date` | date | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. Failed attempts are UNVERIFIED (or as applicable) — never PROVED or FORMALLY VERIFIED. |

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

#### 3.2.6 Ancestry / dependency link (`MN-DEP`)

One directed dependency between two records. This is the record type that powers the Proof Ancestry Timeline (§3.5, §6.3).

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-DEP-NNNNNN` |
| `from_id` | `MN-THM` / `MN-PRF` ref | Yes | The dependent (later) result — "this rests on…". |
| `to_id` | `MN-THM` / `MN-PRF` ref | Yes | The ancestor (earlier) result — "…that". |
| `relationship` | enum | Yes | `depends_on / generalises / specialises / uses_definition / proves_using / enables`. `depends_on` is the default; use the most specific true value. |
| `date_established` | date or `unknown` | Yes | When the dependency itself was established (normally the date of the dependent result). `unknown` allowed — never guessed. |
| `author` | `MN-CON` ref(s), or `unknown` | Yes | Who established the link (usually the author of the dependent result). |
| `source` | `MN-SRC` ref, or `unknown` | Yes | Source evidencing the dependency. `unknown` allowed only with `confidence = low` and an editor's note; a dependency with no source at all is not admitted. |
| `confidence` | enum | Yes | `traced / inferred_from_source / unknown`. `traced` = directly evidenced in the source. Never `traced` without a source. |
| `notes` | text | No | e.g. which lemma/section of the ancestor is used. |
| `created_by` / `created_at` | | Yes | |
| `revision_history` | list | Yes | §3.6. |

#### 3.2.7 Literature source (`MN-SRC`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-SRC-NNNNNN` |
| `type` | enum | Yes | `journal_article / book / preprint / thesis / lecture_notes / archival / other`. |
| `title` | string | Yes | |
| `authors` | list of `MN-CON` refs, or `unknown` | Yes | |
| `publication_reference` | text | Yes | Journal/volume/pages, publisher, or equivalent. |
| `source_url` | URL | If available | DOI preferred where one exists. |
| `date` | date or `unknown` | Yes | Publication date. |
| `peer_reviewed` | enum | Yes | `yes / no / unknown` — drives evidence dimension (2), §3.3. |
| `revision_history` | list | Yes | §3.6. |

#### 3.2.8 Contributor (`MN-CON`) and AI agent (`MN-AGT`)

| Field (`MN-CON`) | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-CON-NNNNNN` |
| `name` | string | Yes | As published. |
| `role` | enum (multi) | Yes | `author / reviewer / editor / formaliser`. |
| `affiliation` | string, or `unknown` | No | As published at the relevant date. |
| `source_url` | URL | If available | Author page / ORCID where available. |

| Field (`MN-AGT`) | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-AGT-NNNNNN` |
| `system_name` | string | Yes | e.g. model/system name. |
| `version` | string | Yes | Exact model/version identifier. |
| `provider` | string, or `unknown` | Yes | Organisation providing the system. |
| `capabilities_recorded` | object | Yes | Which of the three AI contributions (§3.4) this agent has evidenced, with links to the records. |
| `first_seen` / `last_seen` | dates | Yes | |

#### 3.2.9 Learning pathway (`MN-PTH`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-PTH-NNNNNN` |
| `title` | string | Yes | |
| `discipline` | string | Yes | Controlled list, as §3.2.1. |
| `level` | integer 1–6 | Yes | Which level this pathway serves (see §7). |
| `steps` | ordered list of `MN-THM` refs | Yes | Every step must be an admitted (proven) theorem record. No pathway step may point at unadmitted material. |
| `prerequisites` | list of `MN-PTH` / `MN-THM` refs | Yes (may be empty) | |
| `author` / `reviewer` | `MN-CON` refs | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.10 Visualisation (`MN-VIS`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-VIS-NNNNNN` |
| `type` | enum | Yes | `dependency_graph / ancestry_timeline / pathway_map / other`. |
| `subject_id` | `MN-THM` / `MN-PTH` ref | Yes | What it visualises. |
| `generated_from` | object | Yes | Record IDs + versions used to generate it, so it can be regenerated exactly. |
| `generated_at` | datetime | Yes | |
| `generated_by` | `MN-CON` / `MN-AGT` ref | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. A visualisation goes stale (and is flagged) when any source record changes version — see §3.7. |

### 3.3 Five evidence dimensions (per proof record)

Every proof page shows five separate evidence dimensions, never conflated. Each dimension is recorded as `present` / `absent` / `unknown`, with an evidence pointer (record ID, source, or verification run) wherever the value is `present`. A proof can score on dimensions 1 and 2 without dimension 3 — and that is fine. No dimension is ever inferred from another.

| # | Dimension | `present` means | `absent` means | `unknown` means |
|---|---|---|---|---|
| 1 | **Established mathematical proof in recognised literature** | A complete proof of the result exists in recognised literature, cited by `MN-SRC` ref. | No such literature proof is known to the editors. | Whether one exists has not been checked. |
| 2 | **Peer-reviewed publication** | The result (or this proof of it) appeared in a peer-reviewed venue, cited by `MN-SRC` ref with `peer_reviewed = yes`. | The cited source is not peer-reviewed (preprint, notes, book without review — recorded as such). | Peer-review status of the source has not been established. |
| 3 | **Formal Lean verification** | A linked `MN-FML` record has a successful `MN-VRF` run in the declared pinned environment (§4.4). | No formalisation exists, or the latest run failed. | No verification attempt has been recorded. |
| 4 | **Independent reproduction** | The result has been independently reproduced — a separate proof, formalisation, or verification by a party independent of the original author/formaliser, linked by record ref. | No independent reproduction is known. | Not checked. |
| 5 | **AI contribution to discovery or formalisation** | An AI system contributed to the discovery, formalisation, or verification of this result, recorded under the three-way split in §3.4 with an `MN-AGT` ref. | No AI contribution is known. | Not checked. |

Rules:
- Dimensions are stored on the **proof** record (`MN-PRF`), not only on the theorem — because one theorem may have several proofs with different evidence (see §3.5, alternative proofs).
- The theorem page shows the **best-evidenced proof's** dimensions as the headline, and each proof route's own dimensions in its own section.
- A dimension value changes only when its evidence changes (new source, new run, new review), and the change is recorded in `revision_history`.
- `present` on dimension 3 requires a successful verification run — never a claim, a screenshot, or an unverified build.

### 3.4 AI contribution — the three-way split (Jake's wording, verbatim)

The following wording is fixed and must appear verbatim wherever the AI split is explained in the product:

- AI discovery: the AI genuinely helped establish a previously unknown mathematical result.
- AI formalisation: the AI translated an existing mathematical result or proof into a formal system.
- AI verification: the AI system independently checked an existing formal proof or result.

These are fundamentally different achievements — never conflate them.

Recording rules:
- Each proof record carries `ai_contribution` with three separate sub-fields — `ai_discovery`, `ai_formalisation`, `ai_verification` — each `none / evidenced`, with an `MN-AGT` ref and a record ref (theorem, formal proof, or verification run) wherever the value is `evidenced`.
- **AI formalisation of an existing theorem is never presented as discovery of a new theorem.** A formalisation-only contribution leaves `ai_discovery = none`.
- An AI system that independently re-checked a formal proof is recorded under `ai_verification`, not under discovery or formalisation.
- Where an AI genuinely helped establish a previously unknown result, that is recorded under `ai_discovery` with the evidence (what was unknown, what the AI contributed, who verified it). Such claims require human review (`human_review_status = reviewed`) before display.
- The AI-agent record (`MN-AGT`) accumulates, per agent, which of the three contributions it has evidenced and where.

### 3.5 Proof ancestry, dependency order vs discovery order, and alternative proofs

#### 3.5.1 Ancestry

A theorem's ancestry is the set of `MN-DEP` records pointing into it (its prerequisites) plus their own ancestors, transitively. The ancestry timeline (§6.3) renders this chain. Only traceable, sourced ancestry is shown: no invented links, no guessed dates. If an ancestor's date or author is unknown, the timeline says so plainly ("date unknown", "author unknown").

#### 3.5.2 Discovery order is NOT logical dependency order (frozen distinction 1)

Two orderings are shown separately and never merged:

- **Logical dependency order** — what the proof rests on. The order in which results must be established for the proof to work: definitions → lemmas → earlier theorems → this theorem. Derived from `MN-DEP` links (relationship `depends_on` / `uses_definition` / `proves_using`). This is the order that matters for correctness.
- **Historical discovery order** — when things were actually found. Ordered by the `date` field of each ancestor record, earliest first. Dates may be `unknown`; unknown-dated ancestors are placed in a clearly marked "date unknown" group, never slotted into a guessed position.

Rules:
- The timeline displays the two orders in separate, labelled sections (or as two toggleable views). Discovery order is never presented as if it were the dependency order.
- It is normal for the two orders to differ (a result used as a lemma may have been discovered after the theorem that now depends on it, e.g. a later simplification). That difference is shown, not hidden.
- `MN-DEP` records carry `date_established` for the dependency itself; the ancestor's own `date` field drives discovery order. Both may be `unknown`.

#### 3.5.3 Alternative proofs (frozen distinction 2)

- A theorem may have **multiple proof records** (`MN-PRF`), each a genuinely different route to the result (different technique, different prerequisites, different ancestry).
- No proof is chosen as "the" definitive ancestry. Each proof route has **its own ancestry timeline and its own five evidence dimensions**.
- The theorem page lists all admitted proof routes and lets the user explore each one. The headline/default route is the best-evidenced one (most dimensions `present`, then earliest peer-reviewed), chosen by a recorded editorial rule — and the choice is labelled as an editorial default, not as the result having only one proof.
- A new alternative proof is admitted by the same admission rule as any proof (§5.2): it must itself be proven/traceable. An alternative proof that fails verification is kept as an `MN-ATT` record, not as an admitted proof.

### 3.6 Version history rules

- **Immutable versions.** No record is ever edited in place. A change creates a new version: `current_version` increments by 1, the previous version is retained in full, and the new version records `previous_version`, `changed_by`, `changed_at`, `change_reason` (required, free text, plain language), and a summary of fields changed.
- **What counts as a change.** Any field change, any status change, any added/removed link, any evidence-dimension change, any new verification run attached. A verification run itself is never edited; a re-run creates a new record. A **routine re-run** — same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` record for that formal proof — is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (which holds `{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`), and does **not** mint a new `MN-VRF` record. A new `MN-VRF` record is minted **only for a material event**: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure). A **transient infrastructure error** — a run that does not complete for reasons unrelated to the proof itself (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) — is logged as a standalone run record with result `ERROR`; it does **not** change the formal proof's `verification_status` and does **not** mint an `MN-VRF`, so one hiccup cannot create flapping `MN-VRF` pairs. A **genuine verification failure** — the proof does not type-check, a `sorry` is found, an axiom check fails, or a pinned file SHA mismatches — is a material event: it mints an `MN-VRF` with `build_result = failure` and sets `verification_status = failed` (see §4.5). (Amended 5 Dec 2026 — see §0 scope-change log.) **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** The latest-run pointer (`lean-test/runs/latest.json`) is load-bearing. If it is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, any build that would display a latest-run line FAILS LOUDLY and ships nothing. ERROR and FAIL are different policies. If the latest run is `ERROR`, the generated page must render a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and must qualify the footer verification-runs count, so no per-proof "Formal Lean verification: present" row and no footer count stands unqualified beside a non-PASS latest run. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model OR its proof's formal_lean_verification dimension still reads "present"; a FAIL build is only possible once every affected proof has already been flipped to failed AND its dimension flipped to "absent" (Cycle 10 refinement: flipping the status alone is not enough — the dimension is what the page actually displays per proof). Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, never FAIL; a missing `.olean` cache is detected upfront and is ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; a sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, and a missing pinned Lean file is a genuine FAIL, not an infrastructure ERROR. `latest.json` is written atomically. Consecutive ERRORs are counted; >=3 consecutive ERRORs of any kind on the same pinned SHA escalates as a logged BLOCKER, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. The Test.lean and VerifyClassics.lean axiom gates are per-declaration upper bounds: set(got) <= set(MAX_AXIOMS[decl]), never a global subset and never exact equality. The mint decision (whether a run requires an `MN-VRF`) is computed in code from the result and the formal proofs' current `verification_status`; only a genuine FAIL on a currently-verified proof requires a mint — a FAIL on a proof already failed requires no mint. The pipeline itself never mints an `MN-VRF` and never edits the model — the mint remains an operator step for the PASS/ERROR cases, and nothing in code can force the operator to perform it (open control gap, recorded Cycle 6; the FAIL case is now closed by the build refusal).
- **Revision history is part of the record.** `revision_history` lists every version with version number, date, author, reason, and field-change summary. It is visible on the record's page (or one click away) — history is not hidden.
- **IDs are stable across versions.** The public ID never changes; versions are addressed as `MN-THM-000001 v3`.
- **Supersession.** When a record is superseded, its status becomes SUPERSEDED, it keeps its ID, it remains readable, and the superseding record's ID is recorded on it (and vice versa). Nothing is deleted.
- **Withdrawal.** A record found to be wrong is not deleted: status becomes DISPUTED (while investigated) and then SUPERSEDED or withdrawn-with-reason. The reason and evidence are recorded.

### 3.7 Re-verification triggers

A formal proof's `verification_status` is re-computed (and a new verification run is required) whenever any of the following occurs:

| Trigger | What happens |
|---|---|
| The formal proof source (`lean_source`) changes (new version) | Status → `pending`; new run required before any `verified` label returns. |
| The informal proof it formalises changes version | Status → `pending`; the formalisation must be checked against the new proof text; new run required. |
| The theorem statement changes version | Status → `pending`; formalisation and proof re-checked; new run required. |
| A dependency changes status (e.g. a prerequisite becomes DISPUTED or SUPERSEDED) | Status → `pending`; the dependent proof is flagged for review; re-verification required if the dependency's formal content changed. |
| The pinned environment changes (Lean toolchain, Mathlib commit, dependency manifest) | All `verified` formal proofs → `pending`; re-runs required in the new environment before the label returns. |
| A verification run is found to be invalid (bad log, wrong environment, tampered artefact) | That run is marked invalid (never deleted); status → `pending` or `failed`; re-run required. |
| The axioms reported by a run change | Recorded as a new run outcome; the axioms list on the formal proof is updated to the latest successful run's list. |

Rules:
- A re-verification trigger never silently clears a `verified` label: the label changes to `pending` with the reason shown, and the previous successful run remains on record with its environment.
- Visualisations and learning pathways that include a re-triggered record are flagged stale until the re-verification completes (§3.2.10).
- Re-verification is automatic where the pipeline supports it (new environment → queue all affected formal proofs), but the result is only ever recorded from an actual run.

---

## 4. Verification architecture

### 4.1 Principles

1. **The run is the evidence.** "Formally verified" means exactly one thing: the exact stored source compiled successfully in the exact declared environment, and that run is recorded as an `MN-VRF` record. No run, no label.
2. **Isolation.** Each verification runs in its own isolated worker (fresh container / sandbox) with no network access during the build, no shared state with other runs, and no ability to modify the stored source. A worker that fails to start, times out, or errors produces a run record with `build_result = error` / `timeout` — never a pass.
3. **Exactness.** The worker compiles the exact bytes of the stored `lean_source` at the recorded version, against the exact pinned environment. Any deviation (different source, different Mathlib commit) is a different run.
4. **No `sorry`, no placeholders.** A successful run must contain zero errors, zero warnings treated as errors, and zero `sorry` / `sorryAx` / admitted placeholders. The build is checked for these explicitly; their presence is a failure.
5. **Axioms are reported, not hidden.** Every successful run records the axioms the proof depends on (e.g. `propext`, `Classical.choice`, `Quot.sound`). The axioms list is displayed on the proof page next to the verified indicator.
6. **Failures are records, not silence.** Failed attempts are stored as `MN-ATT` / `MN-VRF` records with the log and the reason. They are never labelled verified, and they are never deleted.

### 4.2 Text diagram

```
                          ┌─────────────────────────────┐
                          │   MATHNET record store      │
                          │  MN-FML (lean_source, ver)  │
                          │  + environment manifest     │
                          └──────────────┬──────────────┘
                                         │  (exact source bytes
                                         │   + pinned env ref)
                                         ▼
                          ┌─────────────────────────────┐
                          │   Verification dispatcher   │
                          │  - queues run (MN-VRF)      │
                          │  - assigns isolated worker  │
                          │  - records run metadata     │
                          └──────────────┬──────────────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    ▼                    ▼                    ▼
         ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
         │  Isolated worker │ │  Isolated worker │ │  Isolated worker │
         │  (fresh sandbox) │ │  (fresh sandbox) │ │  (fresh sandbox) │
         │  - pinned Lean   │ │  - pinned Lean   │ │  - pinned Lean   │
         │  - pinned Mathlib│ │  - pinned Mathlib│ │  - pinned Mathlib│
         │  - no network    │ │  - no network    │ │  - no network    │
         │  - one proof/run │ │  - one proof/run │ │  - one proof/run │
         └────────┬─────────┘ └────────┬─────────┘ └────────┬─────────┘
                  │ build +            │                    │
                  │ #print axioms      │                    │
                  ▼                    ▼                    ▼
         ┌────────────────────────────────────────────────────────┐
         │   Run recorder                                          │
         │   - build_result (success / failure / timeout / error)  │
         │   - full log + log hash                                 │
         │   - axioms, assumptions, timestamp, duration, worker ID │
         │   → writes MN-VRF record; updates MN-FML + MN-PRF +     │
         │     MN-THM verification_status (success → verified      │
         │     only per §4.4; anything else → failed / pending)    │
         └────────────────────────────────────────────────────────┘
                                         │
                                         ▼
                          ┌─────────────────────────────┐
                          │   Proof page                │
                          │  green indicator ONLY if    │
                          │  latest run in the current  │
                          │  declared env succeeded     │
                          └─────────────────────────────┘
```

### 4.3 Environment pinning — what is pinned, and how

No version numbers are asserted in this spec. The mechanism is what is specified; the values are set at first build and recorded verbatim in the environment manifest. Inventing a version number here would be inventing a fact.

The environment manifest (stored with every run, and as a standalone record) contains:

| Item | Recorded as |
|---|---|
| Lean toolchain | Exact toolchain version string (from the toolchain file, e.g. the `lean-toolchain` contents), recorded verbatim. |
| Mathlib | Exact Mathlib version/commit SHA (from the Lake manifest), recorded verbatim. |
| Other dependencies | Every dependency name + exact version/commit, copied from the Lake manifest (`lakefile` + `lake-manifest.json`). |
| Manifest hash | Hash of the full manifest file, so the environment can be checked for equality later. |
| Worker image | Worker/container image ID + build hash. |
| Build command | The exact command invoked (e.g. the Lake build invocation), recorded verbatim. |

Rules:
- The manifest is created at first build, stored, and treated as immutable. Changing any pinned value creates a **new environment** (new manifest), which triggers re-verification of all `verified` formal proofs (§3.7).
- A run record references its environment by manifest hash, so anyone can check whether a "verified" label belongs to the current environment or an older one.
- The prototype runs on £0 infrastructure: local/isolated workers on existing machines. No cloud spend is assumed or required by this architecture.

### 4.4 Green indicator rules (the "verified" label)

The green "Formally Verified" indicator on a proof page appears **only** when ALL of the following hold:

1. A linked `MN-FML` record exists for this proof, at a stated version.
2. An `MN-VRF` record exists for that exact formal-proof version, run in the **currently declared** environment (manifest hash matches).
3. That run's `build_result = success`, with zero errors and zero `sorry` / admitted placeholders.
4. The run's log is stored and its hash matches.
5. The axioms reported by the run are listed on the page.

If any condition fails, there is no green indicator. The page instead shows the true state: `not attempted`, `pending` (re-verification required, with reason), or `failed` (with link to the run log and failure reason). A successful run in an **older** environment is shown as "verified in [environment, date] — re-verification pending in the current environment", never as currently verified.

### 4.5 Failure handling

- A failed run creates an `MN-VRF` record (`build_result = failure`) with the full log, and sets the formal proof's `verification_status = failed`. A failure is a material event under §3.6 — it changes the formal proof's `verification_status` — so it always mints an `MN-VRF`; only a routine re-run that passes with no change in file, environment or status is logged as a standalone run record instead (see §3.6). (Amended 5 Dec 2026 — see §0 scope-change log.)
- A transient infrastructure error is not a verification failure: log it as a standalone run record with result `ERROR`, do not change `verification_status`, do not mint an `MN-VRF`. If infrastructure errors persist, the latest-run pointer (`lean-test/runs/latest.json`) shows `ERROR`, and the prototype footer must surface that the last re-run did not complete — a page must never show a green "verified" indicator on the strength of a stale successful run while the latest re-run is `ERROR`. (Added 5 Dec 2026 — see §0.)
- **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** If `lean-test/runs/latest.json` is missing, malformed, or SHA-mismatched against the model pins and the Lean files on disk, the prototype generator fails loudly and ships nothing. If the latest run is `ERROR`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; the per-proof "Formal Lean verification: present" rows record the MN-VRF history and must not stand unqualified beside that banner. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model OR its proof's formal_lean_verification dimension still reads "present" — a refuted proof can never be shipped beside a "verified" label. The flip is one atomic operator step: status to failed AND dimension to "absent", with the MN-VRF mint (Cycle 10 refinement, see §0). A transient ERROR does not refuse the build (the MN-VRF history is still on record); the banner makes the non-PASS state unmissable. `latest.json` is written atomically (tmp + `os.replace`), so a kill mid-write cannot leave a stale PASS or a corrupt file. Consecutive ERRORs are counted in the run record; >=3 consecutive ERRORs of any kind on the same pinned SHA is a logged BLOCKER, not silent ERROR logging, and the timeout count is the trailing run of timeouts only.
- **Axiom gates are per-declaration upper bounds (Cycle 8, supersedes the Cycle 6 subset-only gate).** Each declaration's axioms must satisfy set(got) <= set(MAX_AXIOMS[decl]): two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"]; the same <= rule applies per declaration to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality. The documented expectations (e.g. `[propext]` for `three_dvd_twelve` today) are documentation, not a gate — a future constructive `Nat.instDecidableDvd` that drops `[propext]` must pass — and TEST_AXIOM_REASONS is documentation only, never emitted as a verified fact.
- The failed attempt is also linkable as an `MN-ATT` record where the attempt itself is of interest (e.g. an AI-generated attempt that failed).
- Failed attempts are **never** labelled verified, never shown with a green indicator, and never counted in any "verified" total.
- The failure reason is summarised in plain language on the attempt record (e.g. "type error at line N", "timeout after X seconds", "`sorry` present").
- A later successful run does not erase the failed runs: the history shows the failures and then the success.

---

## 5. Status taxonomy

Exactly eleven statuses. Definitions are one line each. The taxonomy is used for reference across the whole system; the MVP collection admits only the four statuses listed in §5.2.

| Status | One-line definition | When it applies |
|---|---|---|
| **PROVED** | A complete, traceable proof exists in recognised literature or in an admitted record. | The result has an established proof with a cited source; the proof has been checked by an editor/reviewer. This is the baseline admission status. |
| **FORMALLY VERIFIED** | The exact stored formal source compiled successfully in the exact declared environment, with the run recorded. | A successful `MN-VRF` run exists for the current formal-proof version in the current environment (§4.4). |
| **INDEPENDENTLY REPRODUCED** | The result has been reproduced independently of the original author/formaliser (separate proof, formalisation, or verification). | A second, independent party's proof/formalisation/verification is linked by record ref. |
| **PEER REVIEWED** | The result or proof appeared in a peer-reviewed venue. | The cited source has `peer_reviewed = yes` (§3.2.7). |
| **REPORTED** | The result is reported in a source, but its proof has not been traced or checked by MATHNET. | Reference-only state. **Not admitted to the MVP collection** — a REPORTED record is a lead, not content. |
| **CONDITIONAL** | The result holds only under stated assumptions or unproven hypotheses. | The statement depends on an assumption that is itself unproven. **Not admitted to the MVP collection** as a proven result. |
| **CONJECTURED** | The statement is believed but not proven. | An open claim. **Not admitted** — conjectures are not content (§0 scope change). |
| **OPEN** | The question is open with no proof either way. | An open problem. **Not admitted** — open problems are not content. |
| **DISPUTED** | The proof or result is credibly challenged; the challenge is recorded and under investigation. | A named challenge with evidence exists. A DISPUTED admitted record is flagged on its page and excluded from learning pathways until resolved. |
| **SUPERSEDED** | A better proof, correction, or replacement exists; this record is retained for history. | The superseding record is linked. Retained, readable, never deleted. |
| **UNVERIFIED** | No proof, verification, or check has been recorded for this record. | Default state for attempts and unadmitted material. **Never admitted to the collection.** |

### 5.1 Status rules

- A record has exactly one status at a time; status changes are versioned (§3.6).
- Statuses are **not** a ladder: FORMALLY VERIFIED does not outrank PEER REVIEWED, and a result can hold several of the admitted statuses at once in the sense of its evidence dimensions (§3.3). The record's single `status` field holds its **highest-assurance admission state** for display, while the five evidence dimensions carry the full picture.
- A status is only ever set on the basis of a record: a source, a run, a review, or a named challenge. No status is set from memory or assumption.
- DISPUTED suspends the record from pathways and from "verified" display until resolved; the dispute itself is recorded with its source.

### 5.2 MVP admission rule

The MVP collection admits a theorem/proof record **only** when:
1. Its status is one of PROVED, FORMALLY VERIFIED, INDEPENDENTLY REPRODUCED, PEER REVIEWED; **and**
2. It has at least one complete, traceable proof with a cited source; **and**
3. Evidence dimension 1 (established proof in recognised literature) is `present`, or the proof is otherwise traceable to a named source with human review (`human_review_status = reviewed`).

CONJECTURED, OPEN, CONDITIONAL, REPORTED and UNVERIFIED records are not admitted. A record that loses its admission basis (e.g. becomes DISPUTED, or its only proof is withdrawn) is removed from the collection view and from pathways; the record itself is retained with its history.

### 5.3 Proof-classification distinctions (not interchangeable)

| Classification | Meaning |
|---|---|
| **Human-discovered** | A human established the result. |
| **AI-generated attempt** | An AI system produced a proof attempt (accepted or not). An attempt is not a proof until admitted. |
| **AI-assisted** | A human led the work with AI assistance (drafting, checking, suggesting steps). The human remains the author of record. |
| **AI-formalised** | An AI translated an existing result/proof into a formal system. This is formalisation, not discovery (§3.4). |
| **AI-discovered** | An AI genuinely helped establish a previously unknown mathematical result (§3.4). Requires human review before display. |
| **Machine-verified** | A formal proof compiled successfully in a pinned environment (FORMALLY VERIFIED, §4.4). Says nothing about who discovered the result. |
| **Independently reproduced** | A separate party reproduced the result (INDEPENDENTLY REPRODUCED). Says nothing about the method of the original. |
| **Peer-reviewed** | The result appeared in a peer-reviewed venue (PEER REVIEWED). Says nothing about formal verification. |

These labels describe different things and are never used as synonyms: a machine-verified proof is not thereby peer-reviewed; an AI-formalised theorem is not thereby AI-discovered; an independently reproduced result is not thereby formally verified.

---

## 6. Proof page design (prototype)

Every theorem page shows the same structure, so a reader can always find the same evidence in the same place.

### 6.1 Page sections (in order)

1. **Header** — title, discipline, level, status badge (one of the admitted statuses), author(s) or `unknown`, date or `unknown`.
2. **Statement** — informal statement, then formal statement if one exists (clearly marked absent if not — absence of a formalisation is normal and not a defect).
3. **Evidence panel** — the five dimensions (§3.3), each shown separately as present / absent / unknown, with links to the evidence. See §6.2.
4. **Verification classifications** — visible on every proof page: formalisation status, verification status, axioms used, environment (manifest hash + date of latest run), and the green indicator only per §4.4. Failed/pending states are shown, not hidden.
5. **Proof route(s)** — each admitted proof as its own section: proof text, technique, author, source, its own evidence dimensions, its own ancestry timeline. See §3.5.3.
6. **Proof Ancestry Timeline** — §6.3.
7. **AI contribution** — the three-way split (§3.4), each shown separately with agent and record links; `none` shown explicitly where there is no AI contribution.
8. **Dependents** — what this result enabled (results known to depend on it), with links.
9. **Sources** — full literature sources with links.
10. **Revision history** — version list with reasons (or a link to it).

### 6.2 Evidence panel — display rules

- All five dimensions are always shown. None is omitted because it is `absent` or `unknown`.
- Each dimension shows its value, the evidence link (where `present`), and the date the value was last checked.
- The panel never merges dimensions into a single score, badge, or percentage. There is no overall "credibility score".
- Wording on the page is factual: "Formally verified in Lean 4 + Mathlib (run MN-VRF-000123, [date])" — never "proven by AI" unless the AI-discovery evidence supports it, and never "peer-reviewed" unless dimension 2 is `present`.

### 6.3 Proof Ancestry Timeline

For each theorem (and, for multi-proof theorems, for each proof route separately):

- **What it shows:** the definitions, lemmas, earlier theorems and proofs the result depends on, in the order they were established, with dates/authors/sources where traceable, and the dependency links between them — what came first, what it rests on, what it then enabled.
- **Two separate orders (§3.5.2):** the timeline has two labelled views — **logical dependency order** (what the proof rests on) and **historical discovery order** (when things were found). Discovery order is never presented as dependency order. The default view is logical dependency order.
- **Unknowns shown plainly:** an ancestor with an unknown date appears in a marked "date unknown" group; an unknown author is shown as "author unknown". Nothing is guessed to fill a gap.
- **Sourced links only:** every link on the timeline corresponds to an `MN-DEP` record with a source and a confidence value. `confidence = unknown` links are shown as such.
- **What it enabled:** the timeline extends forward to the result's dependents (what it then enabled), where traced.
- **Alternative routes:** where a theorem has multiple proofs, each route gets its own timeline (§3.5.3); the page lets the user switch between them.
- **Visualisation record:** each rendered timeline is an `MN-VIS` record generated from stated record versions, so it can be regenerated exactly (§3.2.10).

### 6.4 Verification display rules

- The green "Formally Verified" indicator follows §4.4 exactly.
- Next to it: Lean toolchain version, Mathlib commit (short hash), manifest hash, run ID, run date, axioms used.
- If re-verification is pending, the page says so with the reason (e.g. "Environment changed — re-verification pending").
- Failed runs are linked from the proof's history, not displayed as a badge.

---

## 7. Learning pathways (Levels 1–6) and visualisations

### 7.1 Levels

| Level | Audience / character | Content rule |
|---|---|---|
| 1 | First encounter; no assumed background beyond school maths | Definitions and elementary results only; every step admitted/proven. |
| 2 | Developing fluency | Basic theorems with full proofs; prerequisites all at Levels 1–2. |
| 3 | Confident undergraduate | Standard results; proofs may cite Level 1–2 results as prerequisites. |
| 4 | Advanced undergraduate | Harder results; longer dependency chains. |
| 5 | Graduate / research-adjacent | Research-level results that are established and traceable. |
| 6 | Research frontier of *established* results | The most advanced established material. Still proven-only: "frontier" here means depth, not open problems. |

Rules:
- A pathway step may only point at an admitted (proven) theorem record. A record that becomes DISPUTED is removed from pathways until resolved.
- A pathway's steps are ordered so that every prerequisite of a step appears earlier in the pathway (or in a prerequisite pathway).
- Each pathway records its author and reviewer (`MN-CON` refs).

### 7.2 Visualisations

- **Dependency graph** — the knowledge graph of `MN-DEP` links, navigable by discipline and level.
- **Ancestry timeline** — per theorem / per proof route (§6.3).
- **Pathway map** — a pathway's steps and their prerequisites.
- Every visualisation is an `MN-VIS` record: generated from stated record versions, regenerable, and flagged stale when a source record changes version (§3.2.10).

---

## 8. MVP initial collection — record schema

The MVP collection is a small set of records in the schemas of §3, stored as one JSON document per record (or equivalent rows). The flat interchange schema below is the canonical import/export form; field names match §3 exactly. No field in this schema is populated with invented content: every value comes from a cited source, a recorded run, or is `unknown`.

```json
{
  "id": "MN-THM-000001",
  "discipline": "number theory",
  "title": "Example title — from source",
  "formal_statement": null,
  "informal_statement": "Statement text, quoted or faithfully paraphrased from the cited source.",
  "definitions": [
    { "term": "…", "definition": "…", "source_id": "MN-SRC-000001" }
  ],
  "assumptions": ["…"],
  "proofs": [
    {
      "id": "MN-PRF-000001",
      "title": "…",
      "proof": "Full proof text, with steps, from the cited source.",
      "technique": "induction",
      "author": ["MN-CON-000001"],
      "publication_reference": ["MN-SRC-000001"],
      "source_url": ["https://example.invalid/…"],
      "date": "YYYY-MM-DD | unknown",
      "formalisation": null,
      "verification_status": "not_attempted",
      "human_review_status": "unreviewed",
      "status": "PROVED",
      "evidence": {
        "established_proof_in_literature": { "value": "present", "evidence_ref": "MN-SRC-000001", "checked_at": "YYYY-MM-DD" },
        "peer_reviewed_publication": { "value": "present | absent | unknown", "evidence_ref": "MN-SRC-000001 | null", "checked_at": "YYYY-MM-DD" },
        "formal_lean_verification": { "value": "present | absent | unknown", "evidence_ref": "MN-VRF-000001 | null", "checked_at": "YYYY-MM-DD" },
        "independent_reproduction": { "value": "present | absent | unknown", "evidence_ref": null, "checked_at": "YYYY-MM-DD" },
        "ai_contribution": { "value": "present | absent | unknown", "evidence_ref": null, "checked_at": "YYYY-MM-DD" }
      },
      "ai_contribution": {
        "ai_discovery": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null },
        "ai_formalisation": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null },
        "ai_verification": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null }
      },
      "ancestry": [
        {
          "link_id": "MN-DEP-000001",
          "ancestor_id": "MN-THM-000002",
          "relationship": "depends_on",
          "date_established": "YYYY-MM-DD | unknown",
          "author": ["MN-CON-000002"],
          "source_id": "MN-SRC-000001",
          "confidence": "traced"
        }
      ],
      "revision_history": [
        { "version": 1, "date": "YYYY-MM-DD", "by": "MN-CON-000001", "reason": "Initial entry.", "changes": "Created." }
      ]
    }
  ],
  "difficulty": "intermediate",
  "level": 2,
  "author": ["MN-CON-000001"],
  "publication_reference": ["MN-SRC-000001"],
  "source_url": ["https://example.invalid/…"],
  "date": "YYYY-MM-DD | unknown",
  "formalisation_status": "none",
  "verification_status": "not_attempted",
  "prerequisites": ["MN-THM-000002"],
  "dependents": [],
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "revision_history": [
    { "version": 1, "date": "YYYY-MM-DD", "by": "MN-CON-000001", "reason": "Initial entry.", "changes": "Created." }
  ]
}
```

MVP admission checklist (applied to every record before it enters the prototype collection):
- [ ] Status is PROVED, FORMALLY VERIFIED, INDEPENDENTLY REPRODUCED, or PEER REVIEWED.
- [ ] At least one complete proof with a cited source.
- [ ] Evidence dimension 1 is `present`, or the proof is traceable to a named source with human review.
- [ ] No field contains invented content; unknowns are marked `unknown`.
- [ ] No conjecture, open problem, or unproven claim included as content.
- [ ] AI contributions recorded under the three-way split, with formalisation never recorded as discovery.

---

## 9. What this spec does not do / open decisions

- **No version numbers are fixed here.** Lean toolchain and Mathlib versions are pinned by mechanism (§4.3); the values are set at first build and recorded verbatim. Nothing in this spec asserts a version number.
- **No storage technology is chosen.** The schemas are technology-neutral (JSON documents or relational rows). The choice is an implementation decision for the prototype build.
- **No hosting, domain, or publishing decision.** Prototype only; no public release under this spec.
- **No spend.** Any future spend needs a separate decision and Jake's approval.
- **No content is included in this spec.** No theorem statements, authors, publications, dates, or verification results appear here. The first real records are created by the prototype build under the admission checklist (§8).
- **Open decisions for the prototype build:** (a) storage backend; (b) the initial pinned Lean/Mathlib values at first build; (c) the controlled vocabularies for `discipline` and `technique` (initial lists to be set at build time); (d) the size of the initial collection (small and fully traceable, per §2).

---

## 10. Spec freeze

**FROZEN — 5 December 2026 (Jake, ~4:42pm).** No more feature expansion until there is a working prototype. This frozen spec includes: proven-only scope; five evidence dimensions; the three-way AI split (verbatim, §3.4); the Proof Ancestry Timeline with its two frozen distinctions — (1) discovery order is not logical dependency order, shown separately (§3.5.2, §6.3); (2) alternative proofs preserved, each with its own ancestry timeline and evidence dimensions, no single definitive ancestry (§3.5.3). Changes after this date require a new dated scope-change entry in §0.

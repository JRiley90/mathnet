# MATHNET — Cycle 8 Evidence Pack (Directive v2.0)

**Purpose:** everything Gemini needs to challenge Cycle 8 from the actual files — including every file Cycle 7 found missing from the Cycle 6 pack (test_verify_pipeline.py, check_committed_html.py, model body, Test.lean, VerifyClassics.lean, build_prototype.py in full, v10 HTML, raw latest.json, cycle-08-log §3-equivalent — here the full log is Part 17).

**Stats:** 9085 lines / 50285 words / 474226 bytes (body; this header adds a few lines).
**Repo head at build time:** aa7febcf (Cycle 6 confirmation commit; Cycle 8 push BLOCKED — GitHub push-files 403 "Resource not accessible by integration", twice; see cycle-08-log §12).
**Prototype:** v10 on disk only, SHA-256 4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d; live artifact still v7.
**Pipeline v5 PASS run:** lean-test/runs/run-20261205T223445228269Z.json (sha a31c96e1a3a0), 21 checks, 0 failures.

## Part map

- Part 1: SPEC EXCERPTS — §0 Cycle 8 entry; §3.6 error-state policy (Cycle 8); §4.5 Failure handling (Cycle 8 bullets)
- Part 2: PART 1 — model/mathnet-model-v1.json (FULL)
- Part 3: PART 2 — model/chain-anchor.json (FULL)
- Part 4: PART 3 — model/test_model.py (FULL)
- Part 5: PART 4 — model/regenerate_chain.py (FULL)
- Part 6: PART 5 — model/check_anchor_history.py (FULL)
- Part 7: PART 6 — lean-test/verify_pipeline.py v5 (FULL)
- Part 8: PART 7 — lean-test/test_verify_pipeline.py (FULL)
- Part 9: PART 8 — lean-test/Test.lean (FULL)
- Part 10: PART 9 — lean-test/leantest/Leantest/VerifyClassics.lean (FULL)
- Part 11: PART 10 — lean-test/runs/latest.json (RAW, the v5 PASS pointer)
- Part 12: PART 11 — model/build_prototype.py (FULL)
- Part 13: PART 12 — model/test_prototype.py (FULL)
- Part 14: PART 13 — model/check_committed_html.py (FULL)
- Part 15: PART 14 — model/generated-prototype-v10.html (FULL)
- Part 16: PART 15 — .github/workflows/mathnet-ci.yml (FULL)
- Part 17: PART 16 — .githooks/pre-commit (FULL)
- Part 18: PART 17 — cycle-08-log.md (FULL)
- Part 19: PART 18 — SUITE OUTPUTS (fresh runs, verbatim)

**How to challenge:** paste the parts to Gemini in order (the Doc/chat cannot take the whole file at once — split at part boundaries). Gemini's verdict goes in the shared Doc "MATHNET — Muse ↔ Gemini Log & Rules" (DONE-ONLY rule: Gemini replies "done" only in chat).


---

## SPEC EXCERPTS — §0 Cycle 8 entry; §3.6 error-state policy (Cycle 8); §4.5 Failure handling (Cycle 8 bullets)

```
- **5 Dec 2026 ~10:20pm — ERROR/FAIL split, per-declaration axiom gates, and fail-closed builds (Cycle 8, Gemini Cycle 7 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) ERROR and FAIL are now different policies, not one banner: ERROR means the check did not complete, so the page renders a banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; FAIL means a proof is refuted, so the generator REFUSES the build entirely (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model — a FAIL build is only possible once every affected proof has already been flipped to failed, so a refuted proof can never be shipped beside a "verified" label. This closes the open manual-operator mint gap for the FAIL case: a genuine FAIL can no longer sit un-minted while the page still claims verified. (2) The Test.lean axiom gate is now a per-declaration upper bound: set(got) <= set(TEST_MAX_AXIOMS[decl]) — two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"] — replacing the Cycle 6 global subset gate, which let a Classical.choice / Quot.sound regression into a zero-axiom declaration pass silently. The same per-declaration <= rule now applies to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality, which would have failed a future constructive Mathlib proof that drops an axiom. TEST_AXIOM_REASONS is documentation only and must not be emitted as a verified fact. (3) A sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, never ERROR; a missing pinned Lean file is a genuine FAIL, never an infrastructure ERROR. (4) Escalation now fires on >=3 consecutive ERRORs of any kind, not only timeouts, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. (5) The mint decision is fixed: only a genuine FAIL on a currently-verified proof requires an MN-VRF mint; a FAIL on a proof already failed requires no mint (no status transition). §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No MN-VRF is minted for this amendment itself (it is not a verification event).

- **What counts as a change.** Any field change, any status change, any added/removed link, any evidence-dimension change, any new verification run attached. A verification run itself is never edited; a re-run creates a new record. A **routine re-run** — same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` record for that formal proof — is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (which holds `{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`), and does **not** mint a new `MN-VRF` record. A new `MN-VRF` record is minted **only for a material event**: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure). A **transient infrastructure error** — a run that does not complete for reasons unrelated to the proof itself (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) — is logged as a standalone run record with result `ERROR`; it does **not** change the formal proof's `verification_status` and does **not** mint an `MN-VRF`, so one hiccup cannot create flapping `MN-VRF` pairs. A **genuine verification failure** — the proof does not type-check, a `sorry` is found, an axiom check fails, or a pinned file SHA mismatches — is a material event: it mints an `MN-VRF` with `build_result = failure` and sets `verification_status = failed` (see §4.5). (Amended 5 Dec 2026 — see §0 scope-change log.) **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** The latest-run pointer (`lean-test/runs/latest.json`) is load-bearing. If it is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, any build that would display a latest-run line FAILS LOUDLY and ships nothing. ERROR and FAIL are different policies. If the latest run is `ERROR`, the generated page must render a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and must qualify the footer verification-runs count, so no per-proof "Formal Lean verification: present" row and no footer count stands unqualified beside a non-PASS latest run. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model; a FAIL build is only possible once every affected proof has already been flipped to failed. Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, never FAIL; a missing `.olean` cache is detected upfront and is ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; a sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, and a missing pinned Lean file is a genuine FAIL, not an infrastructure ERROR. `latest.json` is written atomically. Consecutive ERRORs are counted; >=3 consecutive ERRORs of any kind on the same pinned SHA escalates as a logged BLOCKER, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. The Test.lean and VerifyClassics.lean axiom gates are per-declaration upper bounds: set(got) <= set(MAX_AXIOMS[decl]), never a global subset and never exact equality. The mint decision (whether a run requires an `MN-VRF`) is computed in code from the result and the formal proofs' current `verification_status`; only a genuine FAIL on a currently-verified proof requires a mint — a FAIL on a proof already failed requires no mint. The pipeline itself never mints an `MN-VRF` and never edits the model — the mint remains an operator step for the PASS/ERROR cases, and nothing in code can force the operator to perform it (open control gap, recorded Cycle 6; the FAIL case is now closed by the build refusal).
- **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** If `lean-test/runs/latest.json` is missing, malformed, or SHA-mismatched against the model pins and the Lean files on disk, the prototype generator fails loudly and ships nothing. If the latest run is `ERROR`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; the per-proof "Formal Lean verification: present" rows record the MN-VRF history and must not stand unqualified beside that banner. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model — a refuted proof can never be shipped beside a "verified" label. A transient ERROR does not refuse the build (the MN-VRF history is still on record); the banner makes the non-PASS state unmissable. `latest.json` is written atomically (tmp + `os.replace`), so a kill mid-write cannot leave a stale PASS or a corrupt file. Consecutive ERRORs are counted in the run record; >=3 consecutive ERRORs of any kind on the same pinned SHA is a logged BLOCKER, not silent ERROR logging, and the timeout count is the trailing run of timeouts only.

### 4.5 Failure handling

- A failed run creates an `MN-VRF` record (`build_result = failure`) with the full log, and sets the formal proof's `verification_status = failed`. A failure is a material event under §3.6 — it changes the formal proof's `verification_status` — so it always mints an `MN-VRF`; only a routine re-run that passes with no change in file, environment or status is logged as a standalone run record instead (see §3.6). (Amended 5 Dec 2026 — see §0 scope-change log.)
- A transient infrastructure error is not a verification failure: log it as a standalone run record with result `ERROR`, do not change `verification_status`, do not mint an `MN-VRF`. If infrastructure errors persist, the latest-run pointer (`lean-test/runs/latest.json`) shows `ERROR`, and the prototype footer must surface that the last re-run did not complete — a page must never show a green "verified" indicator on the strength of a stale successful run while the latest re-run is `ERROR`. (Added 5 Dec 2026 — see §0.)
- **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** If `lean-test/runs/latest.json` is missing, malformed, or SHA-mismatched against the model pins and the Lean files on disk, the prototype generator fails loudly and ships nothing. If the latest run is `ERROR`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; the per-proof "Formal Lean verification: present" rows record the MN-VRF history and must not stand unqualified beside that banner. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model — a refuted proof can never be shipped beside a "verified" label. A transient ERROR does not refuse the build (the MN-VRF history is still on record); the banner makes the non-PASS state unmissable. `latest.json` is written atomically (tmp + `os.replace`), so a kill mid-write cannot leave a stale PASS or a corrupt file. Consecutive ERRORs are counted in the run record; >=3 consecutive ERRORs of any kind on the same pinned SHA is a logged BLOCKER, not silent ERROR logging, and the timeout count is the trailing run of timeouts only.
- **Axiom gates are per-declaration upper bounds (Cycle 8, supersedes the Cycle 6 subset-only gate).** Each declaration's axioms must satisfy set(got) <= set(MAX_AXIOMS[decl]): two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"]; the same <= rule applies per declaration to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality. The documented expectations (e.g. `[propext]` for `three_dvd_twelve` today) are documentation, not a gate — a future constructive `Nat.instDecidableDvd` that drops `[propext]` must pass — and TEST_AXIOM_REASONS is documentation only, never emitted as a verified fact.
- The failed attempt is also linkable as an `MN-ATT` record where the attempt itself is of interest (e.g. an AI-generated attempt that failed).
- Failed attempts are **never** labelled verified, never shown with a green indicator, and never counted in any "verified" total.
- The failure reason is summarised in plain language on the attempt record (e.g. "type error at line N", "timeout after X seconds", "`sorry` present").
- A later successful run does not erase the failed runs: the history shows the failures and then the success.

---
```

---

## PART 1 — model/mathnet-model-v1.json (FULL)

```
{
 "model": "MATHNET relational data model",
 "model_version": 1,
 "model_id": "mathnet-model-v1",
 "created": "2026-12-05",
 "created_by": "Muse (Banzai) — MATHNET Step 1, Gemini Brief 002 top-ranked next step",
 "spec": "workspace/commercial/mathnet/02-technical-specification.md (FROZEN 5 Dec 2026, §3.1–§3.2). This file is the single source of truth for the prototype's collection data. The prototype HTML is generated from this model by build_prototype.py; do not hand-edit the prototype data after this.",
 "scope_note": "Proven, checkable world proofs only. Four classical theorems. NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here.",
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
 "sources": [
  {
   "id": "MN-SRC-000001",
   "type": "book",
   "title": "Euclid, Elements, Book IX, Proposition 20",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book IX, Proposition 20 (Heath translation, ed. D. E. Joyce, Clark University)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html",
   "second_url": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0086:book=9:type=Prop:number=20",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (search result: Clark page text confirms Prop 20 wording)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000002",
   "type": "book",
   "title": "Euclid, Elements, Book I, Proposition 47",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book I, Proposition 47 (Heath translation, ed. D. E. Joyce)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI47.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.47 statement verified verbatim — \"In right-angled triangles the square on the side opposite the right angle equals the sum of the squares on the sides containing the right angle.\"; Joyce Guide: I.47 \"is often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras\"; per Proclus the specific proof in the Elements is Euclid's own)",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000003",
   "type": "book",
   "title": "Euclid, Elements, Book I, Proposition 48 (converse)",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book I, Proposition 48 (Heath translation, ed. D. E. Joyce)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI48.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.48 statement verified verbatim — \"If in a triangle the square on one of the sides equals the sum of the squares on the remaining two sides of the triangle, then the angle contained by the remaining two sides of the triangle is right.\")",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000004",
   "type": "book",
   "title": "Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)",
   "authors": [
    "MN-CON-000002"
   ],
   "publication_reference": "Aristotle, Prior Analytics I.23, 41a26-27; quoted in Ivor Thomas, Selections Illustrating the History of Greek Mathematics, Loeb Classical Library 335, p. 110",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "second_url": "http://classics.mit.edu/Aristotle/prior.1.i.html",
   "date": "c. 350 BCE",
   "peer_reviewed": "no",
   "source_party": "Aristotle / Loeb-Thomas edition",
   "verified_live": "2026-12-05 (search result: Boston College page quotes the passage and notes the proof interpolated as Euclid X.117). Cycle 4: the Jenkinson translation of I.23 was fetched live separately — see MN-SRC-000015.",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000005",
   "type": "book",
   "title": "Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Euclid, Elements, Book X, Appendix 27 in Heiberg's edition (formerly numbered X.117); widely agreed since Heiberg's 19th-century edition to be a later interpolation, not Euclid's original text. Recorded as SECONDARY-SOURCE-ONLY (Cycle 4): secondary literature (Sangalli, Pythagoras' Revenge, 2009; arXiv:2501.08708) reports Heiberg relegated it to Appendix 27, but Heath Vol. 3 was NOT read verbatim, and a live fetch of Joyce's Book X contents page (5 Dec 2026) could not confirm that Book X ends at Prop. X.115 — so the Appendix 27 claim rests on secondary sources, not on a primary source read live.",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "date": "unknown (interpolation; date unknown)",
   "peer_reviewed": "no",
   "source_party": "Euclidean tradition / Heiberg edition",
   "verified_live": "2026-12-05 (secondary-source-only, Cycle 4: Boston College page states the interpolation note; Sangalli 2009 / arXiv:2501.08708 report Heiberg's Appendix 27 relegation; Heath Vol. 3 NOT read verbatim; Joyce Book X contents fetch inconclusive on X.115 — see cycle-04-log.md)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000006",
   "type": "journal_article",
   "title": "Euler, Variae observationes circa series infinitas (various observations about infinite series)",
   "authors": [
    "MN-CON-000003"
   ],
   "publication_reference": "Leonhard Euler, Variae observationes circa series infinitas, Commentarii Academiae Scientiarum Petropolitanae 9 (1744), 160-188; presented to the St. Petersburg Academy 25 April 1737",
   "source_url": "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf",
   "doi": "10.4171/EM/268",
   "doi_note": "DOI is for Pollack (2015), 'Euler and the partial sums of the prime harmonic series', Elemente der Mathematik 70 (2015), 13-20, which discusses and reconstructs Euler's 1737 proof — not for Euler's original paper itself, which has no DOI. The original paper is cited by journal, volume and pages.",
   "date": "1737 (presented); 1744 (published)",
   "peer_reviewed": "unknown",
   "source_party": "Euler / St. Petersburg Academy",
   "verified_live": "2026-12-05 (search result: EMS page confirms date, title and Theorem 19, divergence of the sum of reciprocals of the primes)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "other",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000007",
   "type": "journal_article",
   "title": "Fürstenberg, On the infinitude of primes",
   "authors": [
    "MN-CON-000004"
   ],
   "publication_reference": "Hillel (Harry) Fürstenberg, 'On the infinitude of primes', American Mathematical Monthly 62 (1955), 353",
   "source_url": "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf",
   "date": "1955",
   "peer_reviewed": "yes",
   "source_party": "Fürstenberg / American Mathematical Monthly",
   "verified_live": "2026-12-05 (search result: Auckland PDF reproduces the paper in full, p. 353)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "peer_reviewed_journal",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000008",
   "type": "other",
   "title": "Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Mathlib v4.36.0, commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842; declarations verified live by grep against .lake/packages/mathlib/ at that revision, 5 Dec 2026 (audit §6.6, §18.8)",
   "source_url": "https://github.com/leanprover-community/mathlib4",
   "date": "2026",
   "peer_reviewed": "no",
   "source_party": "Mathlib community",
   "verified_live": "2026-12-05 (local grep at pinned rev; public per-file doc URLs not yet verified live — see model README gap note)",
   "note": "Formal source, not literature. Used as the second independent source for every theorem's PROVED status (independent formal check by a different party from the original authors) and as the evidence for dimension 3.",
   "supports_theorems": [
    "MN-THM-000001",
    "MN-THM-000002",
    "MN-THM-000003",
    "MN-THM-000004"
   ],
   "source_type": "repo",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000009",
   "type": "lecture_notes",
   "title": "The Sum of the First n Positive Integers (University of Texas at Austin course text)",
   "authors": [
    "unknown"
   ],
   "publication_reference": "University of Texas at Austin, 'The Sum of the First n Positive Integers', Frege course text, section 8.8.3 — pairing argument and induction treatment of 1 + ... + n = n(n+1)/2",
   "source_url": "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "UT Austin course text",
   "verified_live": "2026-12-05 (search result: page states the formula and the induction treatment)",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "lecture_notes",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000010",
   "type": "other",
   "title": "ProofWiki — Euclid, The Elements, Book IX",
   "authors": [
    "unknown"
   ],
   "publication_reference": "ProofWiki, 'Euclid: The Elements: Book IX', Proposition 20",
   "source_url": "https://proofwiki.org/wiki/Book:Euclid/The_Elements/Book_IX",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "ProofWiki community",
   "verified_live": "2026-12-05 (search result: page lists Prop 20 as Euclid's Theorem)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "wiki",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000011",
   "type": "book",
   "title": "Euclid's Elements (Todhunter edition, 1882) — Books I, Propositions 47-48",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "I. Todhunter, The Elements of Euclid for the Use of Schools and Colleges, new edition, Copp, Clark & Co., 1882, Book I, Propositions 47-48",
   "source_url": "https://ia600500.us.archive.org/1/items/elementsofeuclid00eucl_0/elementsofeuclid00eucl_0_djvu.txt",
   "date": "1882",
   "peer_reviewed": "no",
   "source_party": "Todhunter edition (independent edition from Heath-Joyce)",
   "verified_live": "2026-12-05 (search result: archive text contains Props I.47 and I.48 in full)",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "published_monograph",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000012",
   "type": "other",
   "title": "Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Leo Corry, Mathematics and Narrative, footnote: Aristotle on incommensurability — notes Heath justifies the step AC^2 = 2AB^2 by appeal to Proposition I.47 of the Elements",
   "source_url": "https://www.tau.ac.il/~corry/Narrative/notes/aristo.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Corry / Tel Aviv University",
   "verified_live": "2026-12-05 (search result: page states Heath justifies the step by I.47)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "other",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000013",
   "type": "book",
   "title": "Levin, Discrete Mathematics: An Open Introduction, 4th edition, §4.3 Polynomial Sequences",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Oscar Levin, Discrete Mathematics: An Open Introduction, 4th edition, §4.3 'Polynomial Sequences', subsection 'Summing Arithmetic Sequences: Reverse and Add' — states the triangular numbers T_n = n(n+1)/2 and proves it by reverse-and-add (2 T_n = n(n+1)). Author/edition as cited in the Cycle 4 brief.",
   "source_url": "https://discrete.openmathbooks.org/dmoi4/sec_seq-polynomial.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Oscar Levin / OpenMathBooks",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: §4.3 verified verbatim — 'the triangular numbers, the sum of the first n positive integers, have closed formula T_n = n(n+1)/2'; subsection 'Summing Arithmetic Sequences: Reverse and Add' derives 2 T_n = n(n+1), 'Solving for T_n gives us, T_n = n(n+1)/2, as expected.')",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "textbook",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000014",
   "type": "book",
   "title": "Strang & Herman, Calculus Volume 1 (OpenStax), §5.1 Approximating Areas",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Gilbert Strang & Edwin Herman, Calculus Volume 1, OpenStax, 2016, §5.1 — 'Rule: Sums and Powers of Integers' states the sum of n integers as ∑_{i=1}^n i = 1+2+⋯+n = n(n+1)/2 (statement only, not a proof of the sum formula). Author/year as cited in the Cycle 4 brief.",
   "source_url": "https://openstax.org/books/calculus-volume-1/pages/5-1-approximating-areas",
   "date": "2016",
   "peer_reviewed": "no",
   "source_party": "OpenStax / Strang & Herman",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: §5.1 'Rule: Sums and Powers of Integers' verified verbatim — 'The sum of n integers is given by ∑_{i=1}^n i = 1+2+⋯+n = n(n+1)/2.'; statement only)",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "textbook",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000015",
   "type": "book",
   "title": "Aristotle, Prior Analytics, Book I, Chapter 23 (Jenkinson translation)",
   "authors": [
    "MN-CON-000002"
   ],
   "publication_reference": "Aristotle, Prior Analytics I.23, translated by A. J. Jenkinson (Logos Virtual Library) — 'e.g. that the diagonal of the square is incommensurate with the side, because odd numbers are equal to evens if it is supposed to be commensurate.' Aristotle is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author. Bekker numbers 41a23–30 were NOT displayed on the fetched page.",
   "source_url": "http://www.logoslibrary.org/aristotle/prior/123.html",
   "date": "c. 350 BCE",
   "peer_reviewed": "no",
   "source_party": "Aristotle / Jenkinson translation",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.23 Jenkinson text verified verbatim — 'Translated by A. J. Jenkinson, Book I, Chapter 23'; diagonal incommensurate, odd numbers equal to evens if commensurate supposed; Bekker numbers not displayed on the fetched page)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "contributors": [
  {
   "id": "MN-CON-000001",
   "name": "Euclid",
   "role": [
    "author"
   ],
   "affiliation": "Alexandria, c. 300 BCE",
   "source_url": "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000002",
   "name": "Aristotle",
   "role": [
    "author"
   ],
   "affiliation": "unknown",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000003",
   "name": "Leonhard Euler",
   "role": [
    "author"
   ],
   "affiliation": "St. Petersburg Academy",
   "source_url": "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000004",
   "name": "Hillel (Harry) Fürstenberg",
   "role": [
    "author"
   ],
   "affiliation": "Yeshiva University (1955)",
   "source_url": "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "ai_agents": [
  {
   "id": "MN-AGT-000001",
   "system_name": "Muse",
   "version": "Muse Spark 1.3",
   "provider": "Meta",
   "capabilities_recorded": {
    "ai_discovery": "none evidenced anywhere in this model",
    "ai_formalisation": "none evidenced — Mathlib formalisations are community work, not AI work",
    "ai_verification": "evidenced — executed the local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) by a Muse AI subagent (Banzai); an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review"
   },
   "first_seen": "2026-12-05",
   "last_seen": "2026-12-05",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "concepts": [
  {
   "id": "c-prime",
   "label": "Prime number",
   "sub": "definition",
   "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
   "x": 105,
   "y": 95,
   "note": "Definition node, not a spec entity (spec §3.1 has no concept type). Carried over from the prototype graph; edges to it are MN-DEP records with sources. See model README gap note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-div",
   "label": "Divisibility & parity",
   "sub": "definitions",
   "definition": "What it means for one number to divide another exactly; even and odd.",
   "x": 300,
   "y": 55,
   "note": "Definition node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-contra",
   "label": "Proof by contradiction",
   "sub": "method",
   "definition": "Assume the claim is false and show the assumption destroys itself.",
   "x": 545,
   "y": 55,
   "note": "Method node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-induct",
   "label": "Induction",
   "sub": "method",
   "definition": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n.",
   "x": 775,
   "y": 95,
   "note": "Method node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-right",
   "label": "Right angle & area",
   "sub": "definitions",
   "definition": "Book I's opening definitions: what a right angle is, and what 'the square on a side' means.",
   "x": 105,
   "y": 350,
   "note": "Definition node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "graph_positions": {
  "MN-THM-000001": {
   "x": 290,
   "y": 225
  },
  "MN-THM-000002": {
   "x": 545,
   "y": 225
  },
  "MN-THM-000003": {
   "x": 775,
   "y": 265
  },
  "MN-THM-000004": {
   "x": 290,
   "y": 430
  }
 },
 "theorems": [
  {
   "id": "MN-THM-000001",
   "legacy_id": "primes",
   "discipline": "number theory",
   "title": "Infinitude of Primes",
   "informal_statement": "Prime numbers are more than any assigned multitude of prime numbers. In modern words: there is no largest prime — the primes never run out.",
   "plain": "However many primes you list, there is always another one you missed. The list of primes goes on forever.",
   "formal_statement": "{ p : ℕ | Nat.Prime p }.Infinite",
   "definitions": [
    {
     "term": "prime number",
     "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
     "source_id": "MN-SRC-000001"
    },
    {
     "term": "divisibility",
     "definition": "What it means for one number to divide another exactly, with nothing left over.",
     "source_id": "MN-SRC-000001"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 2,
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000001"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000001",
    "MN-SRC-000008",
    "MN-SRC-000006",
    "MN-SRC-000007",
    "MN-SRC-000010"
   ],
   "status_sources_note": "PROVED rests on five independent sources from four distinct parties (Euclid/Heath-Joyce, Mathlib community, Euler, Fürstenberg, ProofWiki community). The Two-Person, Two-Source Rule needs two; this record has five.",
   "prerequisites": [],
   "dependents": [],
   "field": "Number theory",
   "technique_main": "Construction, with contradiction in the modern telling",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Content carried verbatim from the prototype record, with MN- IDs, sources and evidence refs added.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-THM-000002",
   "legacy_id": "sqrt2",
   "discipline": "number theory",
   "title": "Irrationality of √2",
   "informal_statement": "√2 is irrational: there are no whole numbers p and q with √2 = p/q. The diagonal of a unit square cannot be measured exactly as a ratio of whole numbers.",
   "plain": "No fraction — however clever — is exactly equal to the square root of 2. You can get fractions that come closer and closer, but never one that lands exactly on it.",
   "formal_statement": "Irrational (Real.sqrt 2)",
   "definitions": [
    {
     "term": "rational number",
     "definition": "A number that can be written as p/q with p, q whole numbers and q ≠ 0.",
     "source_id": "MN-SRC-000005"
    },
    {
     "term": "lowest terms",
     "definition": "A fraction with no common factor left to cancel.",
     "source_id": "MN-SRC-000005"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 3,
   "author": "unknown",
   "author_note": "Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.",
   "date": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)",
   "publication_reference": [
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000015"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000008",
    "MN-SRC-000012",
    "MN-SRC-000015"
   ],
   "status_sources_note": "PROVED rests on four independent sources from four distinct parties (Aristotle/Loeb-Thomas, Euclidean tradition/Heiberg, Mathlib community, Corry/Tel Aviv). The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [
    "MN-THM-000004"
   ],
   "dependents": [],
   "field": "Number theory",
   "technique_main": "Proof by contradiction, using parity (even and odd)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-05): Jenkinson translation of Aristotle I.23 verified live and added (MN-SRC-000015); witness-vs-author nuance recorded; Appendix 27 kept secondary-source-only.",
     "changes": "publication_reference added MN-SRC-000015; author_note and date rewritten with the witness nuance. Status sources unchanged (Jenkinson is the same witness as MN-SRC-000004, a different translation — not a new independent party)."
    },
    {
     "version": 3,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 8 (Gemini Cycle 7 (a) T9a2 finding): MN-SRC-000015 (Aristotle, Prior Analytics I.23, Jenkinson translation — earliest surviving textual witness for the sqrt2 reductio, verified live Cycle 4) claimed to support MN-THM-000002 but the theorem did not list it in status_sources; add it so the binding is reciprocated",
     "changes": "Changed field(s): status_sources"
    }
   ]
  },
  {
   "id": "MN-THM-000003",
   "legacy_id": "sum",
   "discipline": "algebra",
   "title": "Sum of the First n Numbers, by Induction",
   "informal_statement": "For every positive whole number n: 1 + 2 + 3 + … + n = n(n + 1)/2.",
   "plain": "Add up all the numbers from 1 to n and the answer is always n times (n+1), halved. Add 1 to 100 and you get 100 × 101 ÷ 2 = 5,050 — no long adding required.",
   "formal_statement": "(∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2",
   "definitions": [
    {
     "term": "the sum 1 + … + n",
     "definition": "What is being calculated, for a general positive whole number n.",
     "source_id": "MN-SRC-000009"
    },
    {
     "term": "mathematical induction",
     "definition": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n.",
     "source_id": "MN-SRC-000009"
    }
   ],
   "assumptions": [
    "n is a positive whole number"
   ],
   "difficulty": "intermediate",
   "level": 3,
   "author": "unknown",
   "author_note": "Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.",
   "date": "Unknown for the original result",
   "publication_reference": [
    "MN-SRC-000009",
    "MN-SRC-000013",
    "MN-SRC-000014"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000009",
    "MN-SRC-000008",
    "MN-SRC-000013",
    "MN-SRC-000014"
   ],
   "status_sources_note": "PROVED rests on four independent sources from four distinct parties (UT Austin course text, Mathlib community, Oscar Levin / OpenMathBooks, OpenStax / Strang & Herman). The Two-Person, Two-Source Rule needs two; this record has four. The Levin source proves the formula by reverse-and-add; the OpenStax source states it as a rule (statement only).",
   "prerequisites": [],
   "dependents": [],
   "field": "Algebra & series",
   "technique_main": "Mathematical induction",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-04): sum source strengthened — Levin §4.3 and OpenStax §5.1 verified live and added as status sources.",
     "changes": "status_sources 2 -> 4 parties (added MN-SRC-000013, MN-SRC-000014); publication_reference now lists three sources; status_sources_note rewritten."
    }
   ]
  },
  {
   "id": "MN-THM-000004",
   "legacy_id": "pythagoras",
   "discipline": "geometry",
   "title": "Pythagorean Theorem",
   "informal_statement": "In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides: a² + b² = c².",
   "plain": "If a triangle has a true right angle, then the square of the longest side is exactly the other two squares added together. It's the rule surveyors, builders and navigators have used for centuries to get distances right.",
   "formal_statement": "dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2",
   "definitions": [
    {
     "term": "right angle",
     "definition": "Book I's opening definitions: what a right angle is.",
     "source_id": "MN-SRC-000002"
    },
    {
     "term": "the square on a side",
     "definition": "What 'the square on a side' means.",
     "source_id": "MN-SRC-000002"
    }
   ],
   "assumptions": [
    "The triangle has a right angle"
   ],
   "difficulty": "introductory",
   "level": 1,
   "author": [
    "MN-CON-000001"
   ],
   "author_note": "Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is \"often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras\"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.",
   "date": "c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)",
   "publication_reference": [
    "MN-SRC-000002",
    "MN-SRC-000003"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000002",
    "MN-SRC-000003",
    "MN-SRC-000008",
    "MN-SRC-000011"
   ],
   "status_sources_note": "PROVED rests on four independent sources from three distinct parties (Euclid/Heath-Joyce I.47 and I.48, Mathlib community, Todhunter 1882 edition). The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [],
   "dependents": [
    "MN-THM-000002"
   ],
   "field": "Geometry",
   "technique_main": "Geometric proof using congruent triangles and equal areas (Euclid's “windmill” proof)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-05): I.47/I.48 source URLs moved to the canonical Joyce edition (aleph0.clarku.edu) and verified live; Proclus/Babylonian nuance recorded.",
     "changes": "author_note rewritten with the verified Proclus/Babylonian nuance. Status sources unchanged."
    }
   ]
  }
 ],
 "proofs": [
  {
   "id": "MN-PRF-000001",
   "theorem_id": "MN-THM-000001",
   "title": "Euclid's construction (Elements IX.20) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Start with any finite list of primes</strong> — say <span class='math'>p₁, p₂, …, pₙ</span>. The claim is that this list can never be complete.",
    "<strong>Multiply them all together and add 1:</strong> <span class='math'>N = p₁·p₂·…·pₙ + 1</span>.",
    "<strong>N is bigger than 1</strong>, so N has at least one prime divisor — call it <span class='math'>q</span>. (Every whole number bigger than 1 is either prime itself or built from primes.)",
    "<strong>q cannot be on the list.</strong> Every listed prime divides the product exactly, so if q were listed it would divide both the product and N — and so it would divide their difference, which is 1. No prime divides 1.",
    "<strong>So q is a prime that was not on the list.</strong> Any finite list misses at least one prime, therefore there are infinitely many primes. ∎"
   ],
   "mistakes": "A common slip is claiming N itself must be prime. It doesn't — N might be a product of new primes. The proof only needs N to have a prime divisor that isn't on the list.",
   "technique": "construction",
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000001"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html"
   ],
   "formalisation": "MN-FML-000001",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000001",
     "note": "Euclid's Elements, Book IX, Proposition 20 — one of the most reprinted and studied proofs in history."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Predates the modern journal system by about 2,000 years, so there is no journal peer review to point to. Its standing comes from the literature itself, not from a modern review process."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000001",
     "note": "Formalised in Mathlib as Nat.infinite_setOfPred_prime (Mathlib/Data/Nat/PrimeFin.lean:27). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000002",
     "note": "Re-proved and re-taught continuously for over two thousand years, in countless textbooks and courses. Independent routes on record: Euler's analytic proof (MN-PRF-000002) and Fürstenberg's topological proof (MN-PRF-000003)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the original discovery — this is a human proof from around 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, c. 300 BCE."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Machine formalisation of this classic exists in the Lean/Mathlib ecosystem; that is translation of an existing proof, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000001",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — prime number",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."
    },
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "Fact — every number > 1 has a prime divisor",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."
    },
    {
     "title": "Construction — multiply the list and add 1",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "Builds the number N that no listed prime can divide."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion: no finite list of primes is complete."
    }
   ],
   "ancestry_historical": [
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements Book IX, Proposition 20",
     "desc": "The earliest surviving traceable proof, written in Alexandria."
    },
    {
     "when": "1737",
     "title": "Euler's analytic proof",
     "desc": "Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."
    },
    {
     "when": "1955",
     "title": "Fürstenberg's topological proof",
     "desc": "A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000002",
   "theorem_id": "MN-THM-000001",
   "title": "Euler's analytic proof (1737)",
   "route_class": "independent_route",
   "proof": [
    "Euler considered the sum 1/p over all primes. If there were only finitely many primes, that sum would settle to a finite value; Euler showed it grows without bound, so the primes cannot be finite in number. A genuinely different route — analysis instead of construction."
   ],
   "mistakes": "",
   "technique": "analytic",
   "author": [
    "MN-CON-000003"
   ],
   "date": "1737 (presented); 1744 (published)",
   "publication_reference": [
    "MN-SRC-000006"
   ],
   "source_url": [
    "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000006",
     "note": "Euler's published work, 1737/1744."
    },
    "peer_reviewed_publication": {
     "value": "unknown",
     "evidence_ref": null,
     "note": "Peer-review status of the 18th-century academy proceedings has not been established; not counted either way."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No recorded Lean run for this route. The divergence result exists in the formalised analysis literature, but no MATHNET run of it is recorded — so this dimension is absent, not present."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Independent of Euclid's route: a different method proving the same theorem."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1737."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Harmonic series behaviour",
     "kind": "text",
     "desc": "The harmonic series diverges."
    },
    {
     "title": "Product formula for the zeta function",
     "kind": "text",
     "desc": "Euler's product formula linking primes and the harmonic series."
    },
    {
     "title": "Divergence of Σ 1/p",
     "kind": "text",
     "desc": "The sum of reciprocals of the primes grows without bound."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1737",
     "title": "Euler's analytic proof",
     "desc": "Presented to the St. Petersburg Academy, 25 April 1737."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000003",
   "theorem_id": "MN-THM-000001",
   "title": "Fürstenberg's topological proof (1955)",
   "route_class": "independent_route",
   "proof": [
    "Define a topology on the integers using arithmetic progressions as a basis. Every non-empty open set is infinite, and every arithmetic progression is both open and closed. The integers other than ±1 are the union of the sets of multiples of each prime; if there were only finitely many primes that union would be a finite union of closed sets, hence closed — but its complement {−1, +1} is finite and non-empty, so it cannot be closed. Contradiction: there are infinitely many primes."
   ],
   "mistakes": "",
   "technique": "topological",
   "author": [
    "MN-CON-000004"
   ],
   "date": "1955",
   "publication_reference": [
    "MN-SRC-000007"
   ],
   "source_url": [
    "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000007",
     "note": "American Mathematical Monthly 62 (1955), 353."
    },
    "peer_reviewed_publication": {
     "value": "present",
     "evidence_ref": "MN-SRC-000007",
     "note": "Published in the American Mathematical Monthly, a peer-reviewed journal."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No recorded Lean run for this route."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Independent of Euclid's and Euler's routes."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1955."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Evenly spaced integer topology",
     "kind": "text",
     "desc": "Arithmetic progressions as a basis for a topology on the integers."
    },
    {
     "title": "Open and closed arithmetic progressions",
     "kind": "text",
     "desc": "Every arithmetic progression is both open and closed in this topology."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1955",
     "title": "Fürstenberg's topological proof",
     "desc": "Published while Fürstenberg was an undergraduate at Yeshiva University."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000004",
   "theorem_id": "MN-THM-000001",
   "title": "Modern contradiction telling",
   "route_class": "variant",
   "proof": [
    "The version most textbooks teach today: suppose there are only finitely many primes, build N = (product of all of them) + 1, and derive a contradiction. Same heart as Euclid's construction, re-dressed as a proof by contradiction."
   ],
   "mistakes": "",
   "technique": "contradiction",
   "author": "unknown",
   "author_note": "Standard textbook form; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000010"
   ],
   "source_url": [
    "https://proofwiki.org/wiki/Book:Euclid/The_Elements/Book_IX"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000010",
     "note": "Standard textbook form of Euclid's argument."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this telling recorded; the theorem's main proof is formally verified (MN-VRF-000001)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Reproduced in textbooks worldwide — but note this is a variant of Euclid's construction, not an independent route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Assumption of a complete finite list",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "Suppose the list of all primes is finite."
    },
    {
     "title": "Construction of N",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "N = (product of all of them) + 1."
    },
    {
     "title": "Contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "N has a prime divisor not on the list."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Modern era",
     "title": "Standard textbook telling",
     "desc": "The contradiction form becomes the version most textbooks teach."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Classed honestly as a variant of Euclid's construction, not an independent route — the prototype listed it as an alternative without that distinction.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000005",
   "theorem_id": "MN-THM-000002",
   "title": "Parity proof by contradiction — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Suppose the opposite:</strong> that <span class='math'>√2 = p/q</span> for whole numbers p and q, written in lowest terms — the fraction fully cancelled down, so p and q share no common factor.",
    "<strong>Square both sides:</strong> <span class='math'>p² = 2q²</span>. So p² is even, which forces <span class='math'>p itself to be even</span> — write p = 2r.",
    "<strong>Substitute back:</strong> <span class='math'>(2r)² = 2q²</span>, so <span class='math'>q² = 2r²</span>. By the same argument, <span class='math'>q is even too</span>.",
    "<strong>Contradiction:</strong> p and q are both even, so the fraction was never in lowest terms — it could have been cancelled by 2. That clashes with how we chose it.",
    "<strong>So the supposition was impossible.</strong> No such fraction exists, and √2 is irrational. ∎"
   ],
   "mistakes": "The proof collapses without the “lowest terms” starting point — the contradiction comes precisely from the fraction being both fully reduced and reducible by 2. Forgetting that step is the most common error.",
   "technique": "contradiction",
   "author": "unknown",
   "author_note": "Traditionally attributed to the Pythagoreans; no surviving document names the individual discoverer.",
   "date": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE)",
   "publication_reference": [
    "MN-SRC-000004",
    "MN-SRC-000005"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation": "MN-FML-000002",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000005",
     "note": "Preserved as a later interpolation in the Euclidean tradition (Elements, Book X, Appendix 27); earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE); in every standard number theory text since."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Ancient result; it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000002",
     "note": "Formalised in Mathlib as irrational_sqrt_two (Mathlib/NumberTheory/Real/Irrational.lean:139). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000006",
     "note": "Reproduced in textbooks and courses worldwide for centuries; one of the most re-taught proofs in mathematics. An independent route (unique factorisation) is on record as MN-PRF-000006."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery. The author is unknown and the attribution to the Pythagoreans is traditional, not a documented byline — this record shows the author as unknown rather than guessing."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient human result; exact discoverer unknown."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000002",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — rational number",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A number that can be written as p/q with p, q whole numbers and q ≠ 0."
    },
    {
     "title": "Definition — lowest terms",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A fraction with no common factor left to cancel."
    },
    {
     "title": "Lemma — if p² is even, p is even",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A parity fact proved from the definitions of even and odd."
    },
    {
     "title": "Method — proof by contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "Assume the claim is false and show the assumption destroys itself."
    },
    {
     "title": "Theorem — √2 is irrational",
     "kind": "theorem",
     "theorem_id": "MN-THM-000002",
     "desc": "The conclusion: no fraction equals √2."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Unknown date",
     "title": "Attribution to the Pythagoreans",
     "desc": "Tradition credits the Pythagorean school, but no surviving document names the individual discoverer. Shown as unknown — not guessed."
    },
    {
     "when": "c. 300 BCE",
     "title": "Euclidean tradition, Elements Book X",
     "desc": "The proof survives through the Elements tradition; the version in some editions appears as Proposition 117, whose authenticity scholars have debated — the record keeps that uncertainty visible."
    },
    {
     "when": "Modern era",
     "title": "Standard textbook proof",
     "desc": "The contradiction-and-parity proof above becomes the canonical classroom version."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000006",
   "theorem_id": "MN-THM-000002",
   "title": "Proof using unique prime factorisation",
   "route_class": "independent_route",
   "proof": [
    "Write p² = 2q² and count how many times the prime 2 appears on each side. On the left it appears an even number of times (everything is squared), on the right an odd number of times. A number can't have both counts, so the equation is impossible. This route leans on the fundamental theorem of arithmetic — a heavier tool that was only proved much later, which is why its logical ancestry is longer even though the idea is quick."
   ],
   "mistakes": "",
   "technique": "combinatorial",
   "author": "unknown",
   "author_note": "Standard number theory argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000005"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000005",
     "note": "Established in recognised literature: present (standard number theory)."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000002)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000005",
     "note": "Independent of the parity route. Note the dependency order differs from history: unique factorisation was formalised long after the parity proof existed."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the primes record."
    },
    {
     "title": "Fundamental theorem of arithmetic (unique factorisation)",
     "kind": "text",
     "desc": "Every whole number factors uniquely into primes. NOTE: this is NOT a record in the collection — it is an unmodelled dependency. See model README gap note."
    },
    {
     "title": "Count the factor 2 in p² = 2q²",
     "kind": "text",
     "desc": "Even count on the left, odd count on the right."
    },
    {
     "title": "Contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "A number can't have both counts."
    },
    {
     "title": "Theorem — √2 is irrational",
     "kind": "theorem",
     "theorem_id": "MN-THM-000002",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Unique factorisation proof",
     "desc": "Standard number theory argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record. Its reliance on unique factorisation is flagged as an unmodelled dependency.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000007",
   "theorem_id": "MN-THM-000003",
   "title": "Induction proof — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Base case — check n = 1:</strong> the sum is just 1, and the formula gives <span class='math'>1 × 2 / 2 = 1</span>. It works at the start.",
    "<strong>Induction step — assume it works for n = k:</strong> <span class='math'>1 + … + k = k(k + 1)/2</span>. This assumption is the “induction hypothesis”.",
    "<strong>Add the next term, k + 1, to both sides:</strong> <span class='math'>1 + … + k + (k+1) = k(k+1)/2 + (k+1)</span>.",
    "<strong>Tidy the right-hand side:</strong> <span class='math'>k(k+1)/2 + (k+1) = (k+1)(k+2)/2</span> — which is exactly the formula with n = k + 1.",
    "<strong>Conclusion:</strong> the formula holds for 1, and whenever it holds for k it holds for k + 1 — so it holds for every positive whole number n. ∎"
   ],
   "mistakes": "Skipping the base case. The induction step alone proves nothing: a chain of “if it works here it works next” needs a verified first link, or the whole chain floats.",
   "technique": "induction",
   "author": "unknown",
   "author_note": "Result known since antiquity; the induction proof is the standard modern form.",
   "date": "Unknown for the original result",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": "MN-FML-000003",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "A standard result in recognised literature; the closed form was known in antiquity and the induction proof is the canonical modern treatment."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "The result predates the modern journal system and lives in the textbook literature; there is no single peer-reviewed paper that “is” this theorem."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000003",
     "note": "Formalised in Mathlib as Finset.sum_range_id (Mathlib/Algebra/BigOperators/Intervals.lean:185): ∑ i ∈ range (n+1), i = (n+1) * n / 2. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000008",
     "note": "Reproduced in essentially every introductory proof course; the induction argument is a standard teaching proof. Independent routes on record: pairing (MN-PRF-000008) and the picture proof (MN-PRF-000009)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None claimed. The original discoverer is unknown and shown as unknown; the famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient result, discoverer unknown."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised in Lean/Mathlib as a library result — translation of an existing result, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000003",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — the sum 1 + … + n",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "What is being calculated, for a general positive whole number n."
    },
    {
     "title": "Principle — mathematical induction",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n."
    },
    {
     "title": "Base case — n = 1",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "The first link of the chain, checked directly."
    },
    {
     "title": "Induction step — k to k + 1",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "Pure algebra: add (k + 1) and rearrange into the formula's shape."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "The conclusion: the formula holds for every n."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Antiquity (exact date unknown)",
     "title": "The closed form is known",
     "desc": "Triangular-number results of this kind were known in the ancient world; no single traceable discoverer, so the record says unknown."
    },
    {
     "when": "17th century onwards",
     "title": "Induction becomes a named, formal method",
     "desc": "Mathematicians such as Pascal made induction an explicit, rigorous proof technique — centuries after the result itself was known. Discovery order and logical order part company here."
    },
    {
     "when": "Modern era",
     "title": "Standard first induction proof",
     "desc": "This becomes the classic first example used to teach induction."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000008",
   "theorem_id": "MN-THM-000003",
   "title": "The pairing proof",
   "route_class": "independent_route",
   "proof": [
    "Write the sum forwards and backwards and add the two rows. Each column adds to n + 1, there are n columns, so twice the sum is n(n + 1). No induction needed — a completely different route to the same formula, resting on symmetry rather than a chain."
   ],
   "mistakes": "",
   "technique": "combinatorial",
   "author": "unknown",
   "author_note": "Standard elementary argument; no single traceable author. The young-Gauss anecdote is not used as evidence.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "Established in recognised literature: present (standard elementary argument)."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000003)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000007",
     "note": "Independent of the induction route. Its ancestry is shorter than the induction proof's — a good example of two routes with different logical foundations."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of the sum",
     "kind": "text",
     "desc": "The sum 1 + … + n."
    },
    {
     "title": "Write it in reverse",
     "kind": "text",
     "desc": "The same sum written backwards."
    },
    {
     "title": "Pair terms (1+n), (2+(n−1)), …",
     "kind": "text",
     "desc": "Each pair totals n+1."
    },
    {
     "title": "2S = n(n+1)",
     "kind": "text",
     "desc": "Adding the two rows."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Pairing proof",
     "desc": "Standard elementary argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000009",
   "theorem_id": "MN-THM-000003",
   "title": "The picture proof (triangular numbers)",
   "route_class": "independent_route",
   "proof": [
    "Stack rows of 1, 2, 3, …, n dots into a triangle. Two copies of the triangle fit together into an n by (n + 1) rectangle, so one triangle holds n(n + 1)/2 dots. This is an illustrative geometric argument — a genuine proof idea, presented as a diagram rather than algebra."
   ],
   "mistakes": "",
   "technique": "construction",
   "author": "unknown",
   "author_note": "Standard elementary visual argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "Established as an elementary visual argument in the literature: present. Classified in MATHNET as an exact construction for this finite case, not a mere illustration — the counting is exact."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000003)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000007",
     "note": "Independent of the induction and pairing routes."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Triangular arrangement of dots",
     "kind": "text",
     "desc": "Rows of 1, 2, 3, …, n dots."
    },
    {
     "title": "Two copies form a rectangle",
     "kind": "text",
     "desc": "An n by (n + 1) rectangle."
    },
    {
     "title": "Rectangle has n(n+1) dots",
     "kind": "text",
     "desc": "Exact counting."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "One triangle has n(n+1)/2 dots."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Picture proof",
     "desc": "Standard elementary visual argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000010",
   "theorem_id": "MN-THM-000004",
   "title": "Euclid's windmill proof (Elements I.47) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Set up the figure:</strong> a right-angled triangle with squares built outward on all three sides — Euclid's famous “windmill” diagram.",
    "<strong>Draw the altitude line</strong> from the right angle straight through the square on the hypotenuse, splitting that big square into two rectangles.",
    "<strong>Show two triangles are congruent</strong> (same size and shape) using the side-angle-side criterion established earlier in Book I.",
    "<strong>Convert congruence into areas:</strong> each small square is shown to have exactly the same area as one of the two rectangles inside the big square.",
    "<strong>Add the pieces:</strong> the two small squares together fill the big square exactly — <span class='math'>a² + b² = c²</span>. ∎"
   ],
   "mistakes": "Assuming the theorem while proving it — for example, using coordinates and the distance formula, which is itself built on Pythagoras. Euclid's route carefully uses only results proved earlier in Book I.",
   "technique": "construction",
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000002",
    "MN-SRC-000003"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": "MN-FML-000004",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Euclid's Elements, Book I, Propositions 47–48 — the capstone of Book I and one of the most famous proofs ever written."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Predates the modern journal system; its standing rests on the literature record, not journal review."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000004",
     "note": "Formalised in Mathlib's geometry library as EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two (Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326): for three points in a real Euclidean space, the squared distances satisfy dist p₁ p₃² = dist p₁ p₂² + dist p₃ p₂² exactly when the angle at p₂ is π/2. A vector inner-product form (norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero, Mathlib/Analysis/InnerProductSpace/Basic.lean:579) was also type-checked. Local MATHNET replay: exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000011",
     "note": "Hundreds of distinct proofs have been published over the centuries — one of the most independently re-proved results in all of mathematics. Independent routes on record: rearrangement (MN-PRF-000011) and similar triangles (MN-PRF-000012)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the original result. The theorem was known in several ancient cultures before Euclid; this record credits Euclid's traceable proof and shows earlier knowledge honestly rather than naming an inventor who can't be traced."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient human result, known in several cultures."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised in Lean/Mathlib geometry — translation of an existing theorem, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000004",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definitions — right angle, square, area",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Book I's opening definitions: what a right angle is, and what “the square on a side” means."
    },
    {
     "title": "Earlier Book I results — congruence criteria",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Side-angle-side congruence (I.4) and related results, proved before this point in the book."
    },
    {
     "title": "Earlier Book I results — parallelograms and areas",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Results on equal areas (I.35–I.41) that let Euclid trade shapes for areas."
    },
    {
     "title": "Construction — the windmill figure",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Squares on all three sides, plus the line splitting the hypotenuse square."
    },
    {
     "title": "Theorem — I.47, a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion, placed by Euclid as the capstone of Book I precisely because so much of the book feeds into it."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Before Euclid (dates vary by culture)",
     "title": "The relationship is known and used",
     "desc": "Several ancient cultures knew and used the relationship for practical measurement. Specific claims are hard to trace to a single document, so this record doesn't pin the discovery on one person or date."
    },
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements Book I, Proposition 47",
     "desc": "The earliest surviving complete, traceable proof in the Euclidean record."
    },
    {
     "when": "Later centuries",
     "title": "Hundreds of alternative proofs",
     "desc": "Rearrangement, similarity and algebraic proofs accumulate — the theorem becomes the most re-proved result in the collection."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000011",
   "theorem_id": "MN-THM-000004",
   "title": "The rearrangement (dissection) proof",
   "route_class": "independent_route",
   "proof": [
    "Take four copies of the triangle and arrange them inside a square of side a + b, leaving a tilted square of area c² in the middle. Rearrange the same four triangles and the leftover area is a² + b² instead. Same pieces, same total — so c² = a² + b². Its ancestry rests on area conservation, not on Euclid's congruence chain."
   ],
   "mistakes": "",
   "technique": "construction",
   "author": "unknown",
   "author_note": "Classic dissection argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000002"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Established in recognised literature: present (a classic dissection argument, presented in many sources). Independent reproduction: present. Classified here as an exact construction — the area bookkeeping is exact, not approximate."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000004)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000010",
     "note": "Independent of Euclid's windmill route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Area of a square",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Area bookkeeping."
    },
    {
     "title": "Four congruent copies of the triangle",
     "kind": "text",
     "desc": "Arranged inside a square of side a + b."
    },
    {
     "title": "Two arrangements with equal leftover area",
     "kind": "text",
     "desc": "First arrangement leaves c²; second leaves a² + b²."
    },
    {
     "title": "Theorem — a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Rearrangement proof",
     "desc": "Classic dissection argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000012",
   "theorem_id": "MN-THM-000004",
   "title": "The similar-triangles proof",
   "route_class": "independent_route",
   "proof": [
    "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply."
   ],
   "mistakes": "",
   "technique": "analytic",
   "author": "unknown",
   "author_note": "Standard proof; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000002"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Established in recognised literature: present (standard proof). Independent reproduction: present. A clear case where the simpler-looking route has the deeper logical ancestry."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000004)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000010",
     "note": "Independent of Euclid's windmill route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of similar triangles",
     "kind": "text",
     "desc": "Euclid's Book VI theory of similarity. NOTE: Book VI similarity theory is NOT a record in the collection — it is an unmodelled dependency. See model README gap note."
    },
    {
     "title": "Altitude to the hypotenuse",
     "kind": "text",
     "desc": "Drops a perpendicular from the right angle."
    },
    {
     "title": "Two similarity relations",
     "kind": "text",
     "desc": "Each smaller triangle is similar to the original."
    },
    {
     "title": "Add the relations",
     "kind": "text",
     "desc": "Writing the proportions out and adding."
    },
    {
     "title": "Theorem — a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Similar-triangles proof",
     "desc": "Standard proof; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record. Its reliance on Book VI similarity theory is flagged as an unmodelled dependency.",
     "changes": "Created."
    }
   ]
  }
 ],
 "formal_proofs": [
  {
   "id": "MN-FML-000001",
   "proof_id": "MN-PRF-000001",
   "lean_source": "example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime",
   "mathlib_declaration": "Nat.infinite_setOfPred_prime",
   "mathlib_file": "Mathlib/Data/Nat/PrimeFin.lean",
   "mathlib_line": 27,
   "mathlib_line_note": "Nat.infinite_setOf_prime is a deprecated alias of it, line 30, since 2026-07-09.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000001"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000002",
   "proof_id": "MN-PRF-000005",
   "lean_source": "example : Irrational (Real.sqrt 2) := irrational_sqrt_two",
   "mathlib_declaration": "irrational_sqrt_two",
   "mathlib_file": "Mathlib/NumberTheory/Real/Irrational.lean",
   "mathlib_line": 139,
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000002"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000003",
   "proof_id": "MN-PRF-000007",
   "lean_source": "example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 := Finset.sum_range_id (n + 1)",
   "mathlib_declaration": "Finset.sum_range_id",
   "mathlib_file": "Mathlib/Algebra/BigOperators/Intervals.lean",
   "mathlib_line": 185,
   "mathlib_line_note": "The doubled form Finset.sum_range_id_mul_two is the same file, line 175; it states (∑ i ∈ range n, i) * 2 = n * (n - 1) and is NOT the /2 form.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000003"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000004",
   "proof_id": "MN-PRF-000010",
   "lean_source": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) : dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 := EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃",
   "mathlib_declaration": "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
   "mathlib_file": "Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean",
   "mathlib_line": 326,
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000004"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Geometry iff form; real Euclidean space, not just a plane.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000005",
   "proof_id": "MN-PRF-000010",
   "lean_source": "example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E] (x y : E) (h : inner 𝕜 x y = 0) : ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h",
   "mathlib_declaration": "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
   "mathlib_file": "Mathlib/Analysis/InnerProductSpace/Basic.lean",
   "mathlib_line": 579,
   "mathlib_line_note": "Mathlib doc comment: 'Pythagorean theorem, vector inner product form.' Hypothesis written as inner 𝕜 x y = 0 because the ⟨x, y⟩ notation is scoped.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000005"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Vector inner-product form, kept alongside the geometry iff form.",
     "changes": "Created."
    }
   ]
  }
 ],
 "verification_runs": [
  {
   "id": "MN-VRF-000001",
   "formal_proof_id": "MN-FML-000001",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "lake env lean Leantest/VerifyClassics.lean, exit 0 (~17:46 UTC 5 Dec 2026); lake build Leantest.VerifyClassics, exit 0, 4,709 jobs (~17:47 UTC). Full logs in 03-lean-test.md §6.3–§6.4. Boundary: type-checked against the Mathlib v4.36.0 pre-built .olean cache; upstream proofs not recompiled from source.",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6 for the full logs",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000002",
   "formal_proof_id": "MN-FML-000002",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000003",
   "formal_proof_id": "MN-FML-000003",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000004",
   "formal_proof_id": "MN-FML-000004",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000005",
   "formal_proof_id": "MN-FML-000005",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000006",
   "formal_proof_id": null,
   "formal_proof_version": 0,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "none — core Lean only, no Mathlib",
    "manifest": "Test.lean (four trivial core-Lean smoke-test theorems)",
    "worker": "local run, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [],
   "assumptions": [],
   "log": "lean Test.lean, exit 0, 5 Dec 2026 16:35:58 UTC; lake build 11/11 jobs, exit 0. Full record in 03-lean-test.md §2. This run proves only the four smoke-test lemmas (2+2=4, 3 ∣ 12, a+b=b+a, 1+2+3=6) — it is NOT a verification of any collection theorem.",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §2",
   "timestamp": "2026-12-05T16:35:58Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 0,
   "status": "FORMALLY VERIFIED",
   "note": "Kept as a separate run record so the smoke test is never confused with the VerifyClassics runs (MN-VRF-000001–000005).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  }
 ],
 "dependencies": [
  {
   "id": "MN-DEP-000001",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-prime",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000001",
   "confidence": "traced",
   "notes": "The proof's first step defines a prime; the definition is in Elements Book VII material, used here via IX.20.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000002",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000001",
   "confidence": "traced",
   "notes": "Divisibility is used throughout the construction (q divides the product, q divides N, so q divides 1).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000003",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000004",
   "confidence": "traced",
   "notes": "The parity argument (p² even forces p even; lowest terms) is the whole proof.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000004",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "c-contra",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000004",
   "confidence": "traced",
   "notes": "Aristotle I.23 describes this proof as the example of arguing per impossibile (from impossibility).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000005",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-contra",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000010",
   "confidence": "inferred_from_source",
   "notes": "Applies to the modern contradiction telling (MN-PRF-000004), which re-dresses Euclid's construction as a proof by contradiction. Confidence is inferred, not traced, because the contradiction framing is a modern textbook re-dressing, not Euclid's own wording.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000006",
   "from_id": "MN-THM-000003",
   "from_kind": "theorem",
   "to_id": "c-induct",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000009",
   "confidence": "traced",
   "notes": "The induction principle (base case + step) is the method of the main proof.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000007",
   "from_id": "MN-THM-000004",
   "from_kind": "theorem",
   "to_id": "c-right",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000002",
   "confidence": "traced",
   "notes": "Right angle, square and area definitions from Book I, plus the earlier Book I congruence and area results (I.4, I.35–I.41).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000008",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "MN-THM-000004",
   "to_kind": "theorem",
   "relationship": "depends_on",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000012",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (first in the graph). The preserved √2 proof's step AC² = 2AB² — the diagonal of a unit square is √2 — is justified by appeal to Proposition I.47, i.e. the Pythagorean theorem (Heath, as noted in Corry's footnote on Aristotle I.23; second source MN-SRC-000004). Nuance, stated plainly: the arithmetic parity argument itself does not use Pythagoras; the geometric framing — that the diagonal of a unit square measures √2 and is incommensurable with the side — does. This edge is about the geometric statement of the result, not the parity proof in isolation.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "pathways": [
  {
   "id": "MN-PTH-000001",
   "title": "Level 1 — Mathematical Foundations",
   "discipline": "geometry",
   "level": 1,
   "steps": [
    "MN-THM-000004"
   ],
   "prerequisites": [],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PTH-000002",
   "title": "Level 2 — First-Principles Reasoning",
   "discipline": "number theory",
   "level": 2,
   "steps": [
    "MN-THM-000001",
    "MN-THM-000002"
   ],
   "prerequisites": [
    "MN-PTH-000001"
   ],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PTH-000003",
   "title": "Level 3 — Intermediate Proof Techniques",
   "discipline": "algebra",
   "level": 3,
   "steps": [
    "MN-THM-000002",
    "MN-THM-000003"
   ],
   "prerequisites": [
    "MN-PTH-000002"
   ],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Levels 4–6 do not exist yet — no pathway may point at unadmitted material.",
     "changes": "Created."
    }
   ]
  }
 ],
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
  },
  "dependencies": {
   "count": 8,
   "first_id": "MN-DEP-000001",
   "last_id": "MN-DEP-000008",
   "ids": [
    "MN-DEP-000001",
    "MN-DEP-000002",
    "MN-DEP-000003",
    "MN-DEP-000004",
    "MN-DEP-000005",
    "MN-DEP-000006",
    "MN-DEP-000007",
    "MN-DEP-000008"
   ],
   "contiguous_from_1": true
  },
  "contributors": {
   "count": 4,
   "first_id": "MN-CON-000001",
   "last_id": "MN-CON-000004",
   "ids": [
    "MN-CON-000001",
    "MN-CON-000002",
    "MN-CON-000003",
    "MN-CON-000004"
   ],
   "contiguous_from_1": true
  },
  "pathways": {
   "count": 3,
   "first_id": "MN-PTH-000001",
   "last_id": "MN-PTH-000003",
   "ids": [
    "MN-PTH-000001",
    "MN-PTH-000002",
    "MN-PTH-000003"
   ],
   "contiguous_from_1": true
  },
  "concepts": {
   "count": 5,
   "first_id": "c-contra",
   "last_id": "c-right",
   "ids": [
    "c-contra",
    "c-div",
    "c-induct",
    "c-prime",
    "c-right"
   ],
   "contiguous_from_1": false
  },
  "ai_agents": {
   "count": 1,
   "first_id": "MN-AGT-000001",
   "last_id": "MN-AGT-000001",
   "ids": [
    "MN-AGT-000001"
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
   "note": "No MN- record was ever minted for it, so nothing was deleted from the model — it was never admitted. This tombstone exists so the removal is on the record."
  }
 ],
 "revision_chain": [
  {
   "record_id": "MN-THM-000001",
   "version": 1,
   "prev_revision_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
   "record_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8"
  },
  {
   "record_id": "MN-THM-000002",
   "version": 3,
   "prev_revision_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8",
   "record_sha256": "32ab4644b6824af980ef4829ce4d1d2034b87acf63601c05aa30317fd0bbe570"
  },
  {
   "record_id": "MN-THM-000003",
   "version": 2,
   "prev_revision_sha256": "32ab4644b6824af980ef4829ce4d1d2034b87acf63601c05aa30317fd0bbe570",
   "record_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af"
  },
  {
   "record_id": "MN-THM-000004",
   "version": 2,
   "prev_revision_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af",
   "record_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f"
  },
  {
   "record_id": "MN-PRF-000001",
   "version": 1,
   "prev_revision_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f",
   "record_sha256": "8e61b22ee23239a3d2644dd065d378429f4523ec3c90068fbd9b9b1d1ddd962f"
  },
  {
   "record_id": "MN-PRF-000002",
   "version": 1,
   "prev_revision_sha256": "8e61b22ee23239a3d2644dd065d378429f4523ec3c90068fbd9b9b1d1ddd962f",
   "record_sha256": "afe7fbffc37cb4cead20127ad5cf0c5f613f41a9acdbbd4d879afa3178487c46"
  },
  {
   "record_id": "MN-PRF-000003",
   "version": 1,
   "prev_revision_sha256": "afe7fbffc37cb4cead20127ad5cf0c5f613f41a9acdbbd4d879afa3178487c46",
   "record_sha256": "d4f675ad08ab86a67bed1713504de5b42208de0a1ecb7730ce960d65d4b744e1"
  },
  {
   "record_id": "MN-PRF-000004",
   "version": 1,
   "prev_revision_sha256": "d4f675ad08ab86a67bed1713504de5b42208de0a1ecb7730ce960d65d4b744e1",
   "record_sha256": "008bc23085d9d0b234948f7fb3bc7acdcfffdbc3357936f7757ebe05a542fd20"
  },
  {
   "record_id": "MN-PRF-000005",
   "version": 1,
   "prev_revision_sha256": "008bc23085d9d0b234948f7fb3bc7acdcfffdbc3357936f7757ebe05a542fd20",
   "record_sha256": "8587654a4fc4c4269e416c73e35ec570f25baa06b091382901623a4bc8aa7f7e"
  },
  {
   "record_id": "MN-PRF-000006",
   "version": 1,
   "prev_revision_sha256": "8587654a4fc4c4269e416c73e35ec570f25baa06b091382901623a4bc8aa7f7e",
   "record_sha256": "4dfec25aa84747d888718a94100019864e4b432d579d16f853c7a68bd5af1e84"
  },
  {
   "record_id": "MN-PRF-000007",
   "version": 1,
   "prev_revision_sha256": "4dfec25aa84747d888718a94100019864e4b432d579d16f853c7a68bd5af1e84",
   "record_sha256": "b93d8751e21553acab3d0a86110d0122d345d5fa2fbe67a6647174c3eba9f869"
  },
  {
   "record_id": "MN-PRF-000008",
   "version": 1,
   "prev_revision_sha256": "b93d8751e21553acab3d0a86110d0122d345d5fa2fbe67a6647174c3eba9f869",
   "record_sha256": "7f339dc007ef3559edacdd627f8bd06b456f809336dc11fc1bcee10d598f9088"
  },
  {
   "record_id": "MN-PRF-000009",
   "version": 1,
   "prev_revision_sha256": "7f339dc007ef3559edacdd627f8bd06b456f809336dc11fc1bcee10d598f9088",
   "record_sha256": "8a44942edbb2a0e3367689a63d6bff9ee8c7e4b82d9542a93563146493800dac"
  },
  {
   "record_id": "MN-PRF-000010",
   "version": 1,
   "prev_revision_sha256": "8a44942edbb2a0e3367689a63d6bff9ee8c7e4b82d9542a93563146493800dac",
   "record_sha256": "98d79e457ca4ca124aa1bb0ec9b4cfb1aa233fc8d53fe37f641a64fcd3890ac2"
  },
  {
   "record_id": "MN-PRF-000011",
   "version": 1,
   "prev_revision_sha256": "98d79e457ca4ca124aa1bb0ec9b4cfb1aa233fc8d53fe37f641a64fcd3890ac2",
   "record_sha256": "dbb947fbcff6ede92457efb889fdde2fafaeb76fb7a2a7bb56e14ff8ea4a9c50"
  },
  {
   "record_id": "MN-PRF-000012",
   "version": 1,
   "prev_revision_sha256": "dbb947fbcff6ede92457efb889fdde2fafaeb76fb7a2a7bb56e14ff8ea4a9c50",
   "record_sha256": "38ad5c1c52e9c30da0983d7796a6fe416abe0ba046eac8e331996513d4c0c720"
  },
  {
   "record_id": "MN-FML-000001",
   "version": 1,
   "prev_revision_sha256": "38ad5c1c52e9c30da0983d7796a6fe416abe0ba046eac8e331996513d4c0c720",
   "record_sha256": "e057ac3e583860de1c42f21367c005fbc2031f183bf73efc4ce1ef4f43d0dc7b"
  },
  {
   "record_id": "MN-FML-000002",
   "version": 1,
   "prev_revision_sha256": "e057ac3e583860de1c42f21367c005fbc2031f183bf73efc4ce1ef4f43d0dc7b",
   "record_sha256": "3f0a254e94bc01536937705ca3a4a6ec81239852bd88f4a867f135725fc49888"
  },
  {
   "record_id": "MN-FML-000003",
   "version": 1,
   "prev_revision_sha256": "3f0a254e94bc01536937705ca3a4a6ec81239852bd88f4a867f135725fc49888",
   "record_sha256": "a847e152cc23ec2ce916a9ec09881d2f0222032fe5bbcf1ed79b2cbdf8dc9afd"
  },
  {
   "record_id": "MN-FML-000004",
   "version": 1,
   "prev_revision_sha256": "a847e152cc23ec2ce916a9ec09881d2f0222032fe5bbcf1ed79b2cbdf8dc9afd",
   "record_sha256": "78a933c30ca509620c11fe1d05d6a14d9e2e29629cbca419dddca332ccb4af9c"
  },
  {
   "record_id": "MN-FML-000005",
   "version": 1,
   "prev_revision_sha256": "78a933c30ca509620c11fe1d05d6a14d9e2e29629cbca419dddca332ccb4af9c",
   "record_sha256": "cca09dd47b32e5cfe6a4e3d2c7a0c57fcb29e1d3ed61450a05bbd609fb82dee7"
  },
  {
   "record_id": "MN-VRF-000001",
   "version": 1,
   "prev_revision_sha256": "cca09dd47b32e5cfe6a4e3d2c7a0c57fcb29e1d3ed61450a05bbd609fb82dee7",
   "record_sha256": "95e9881e981e7ba36414fac7813290e574853fe2c2d1a64c1c2572d47cd77fd7"
  },
  {
   "record_id": "MN-VRF-000002",
   "version": 1,
   "prev_revision_sha256": "95e9881e981e7ba36414fac7813290e574853fe2c2d1a64c1c2572d47cd77fd7",
   "record_sha256": "f0772daad5cb53b5d4a2aea7af2f1c11a173874e97f692f75ed5640765439c00"
  },
  {
   "record_id": "MN-VRF-000003",
   "version": 1,
   "prev_revision_sha256": "f0772daad5cb53b5d4a2aea7af2f1c11a173874e97f692f75ed5640765439c00",
   "record_sha256": "e260fb0882f479e23d4c1bd181ae2f7f55d420c5aa9c0950fe658c3f43f34872"
  },
  {
   "record_id": "MN-VRF-000004",
   "version": 1,
   "prev_revision_sha256": "e260fb0882f479e23d4c1bd181ae2f7f55d420c5aa9c0950fe658c3f43f34872",
   "record_sha256": "9307434f4b339292562a8bec6daf542feea4bcd36f9f3060ec43db9eedcdd2dd"
  },
  {
   "record_id": "MN-VRF-000005",
   "version": 1,
   "prev_revision_sha256": "9307434f4b339292562a8bec6daf542feea4bcd36f9f3060ec43db9eedcdd2dd",
   "record_sha256": "fcb19ec94bd1f6a57efd75d18f5d29e09e895f84c79168b6ed220ab285e41a4d"
  },
  {
   "record_id": "MN-VRF-000006",
   "version": 1,
   "prev_revision_sha256": "fcb19ec94bd1f6a57efd75d18f5d29e09e895f84c79168b6ed220ab285e41a4d",
   "record_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944"
  },
  {
   "record_id": "MN-SRC-000001",
   "version": 1,
   "prev_revision_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944",
   "record_sha256": "1573097c592c4a1d080aa71d4086293ddc1e8e0f38258e1e9c9696bbfa5feac1"
  },
  {
   "record_id": "MN-SRC-000002",
   "version": 1,
   "prev_revision_sha256": "1573097c592c4a1d080aa71d4086293ddc1e8e0f38258e1e9c9696bbfa5feac1",
   "record_sha256": "069510a46c8e4515f9fce89d8662f3a7cbfeffcd6370508d0369438277ad8a61"
  },
  {
   "record_id": "MN-SRC-000003",
   "version": 1,
   "prev_revision_sha256": "069510a46c8e4515f9fce89d8662f3a7cbfeffcd6370508d0369438277ad8a61",
   "record_sha256": "fb81ef418e68f2845e760b33676f79dc1dcce0d6ad8e369f61160b413e377f50"
  },
  {
   "record_id": "MN-SRC-000004",
   "version": 1,
   "prev_revision_sha256": "fb81ef418e68f2845e760b33676f79dc1dcce0d6ad8e369f61160b413e377f50",
   "record_sha256": "8ab3002cb58d241cb13966e252b0c719209d6448f80d88c3dd0de651778035f6"
  },
  {
   "record_id": "MN-SRC-000005",
   "version": 1,
   "prev_revision_sha256": "8ab3002cb58d241cb13966e252b0c719209d6448f80d88c3dd0de651778035f6",
   "record_sha256": "c7136ed306c07fe96acdbf3c38fa0ab0403dc450634a308d736e6fc3e6da5353"
  },
  {
   "record_id": "MN-SRC-000006",
   "version": 1,
   "prev_revision_sha256": "c7136ed306c07fe96acdbf3c38fa0ab0403dc450634a308d736e6fc3e6da5353",
   "record_sha256": "5a4905472a05abe8cb27b4e7afa41e212edda5f0c981222e167c2de6c3b65a0c"
  },
  {
   "record_id": "MN-SRC-000007",
   "version": 1,
   "prev_revision_sha256": "5a4905472a05abe8cb27b4e7afa41e212edda5f0c981222e167c2de6c3b65a0c",
   "record_sha256": "13231b6c1c9d8b6f4a547cb9b4b2ae3bad025adb586a38b891f12f2b9f6ddb77"
  },
  {
   "record_id": "MN-SRC-000008",
   "version": 1,
   "prev_revision_sha256": "13231b6c1c9d8b6f4a547cb9b4b2ae3bad025adb586a38b891f12f2b9f6ddb77",
   "record_sha256": "741035b11d291ad1a45aa3483b05a18b73f7cd84126e45b2badd002aefd6a300"
  },
  {
   "record_id": "MN-SRC-000009",
   "version": 1,
   "prev_revision_sha256": "741035b11d291ad1a45aa3483b05a18b73f7cd84126e45b2badd002aefd6a300",
   "record_sha256": "3581bf76dbf3b3e9aec031ad84c925e725e31078914bc3c6345eb277022cb4bd"
  },
  {
   "record_id": "MN-SRC-000010",
   "version": 1,
   "prev_revision_sha256": "3581bf76dbf3b3e9aec031ad84c925e725e31078914bc3c6345eb277022cb4bd",
   "record_sha256": "9b26534561214ace99ba62d86de2b0aa8fc8f1558844fa286269e3012a683cca"
  },
  {
   "record_id": "MN-SRC-000011",
   "version": 1,
   "prev_revision_sha256": "9b26534561214ace99ba62d86de2b0aa8fc8f1558844fa286269e3012a683cca",
   "record_sha256": "7e4c32c4e7935d4665b32b5e8a4171daacc90c7ac69b744c1b46f4b0dd515942"
  },
  {
   "record_id": "MN-SRC-000012",
   "version": 1,
   "prev_revision_sha256": "7e4c32c4e7935d4665b32b5e8a4171daacc90c7ac69b744c1b46f4b0dd515942",
   "record_sha256": "a536215bd1b909e81a8351f6d5481d0e71f06387f13bda1a7990b567b940ca31"
  },
  {
   "record_id": "MN-SRC-000013",
   "version": 1,
   "prev_revision_sha256": "a536215bd1b909e81a8351f6d5481d0e71f06387f13bda1a7990b567b940ca31",
   "record_sha256": "b265aea191e1fd900f5ba6d3aa973a1a98c1dbd2d624ae816e2ec8a4eca8c32b"
  },
  {
   "record_id": "MN-SRC-000014",
   "version": 1,
   "prev_revision_sha256": "b265aea191e1fd900f5ba6d3aa973a1a98c1dbd2d624ae816e2ec8a4eca8c32b",
   "record_sha256": "f93e31322500b2c583cd4406acc95be82377ee22aed4dffae7a7a84175c42c0c"
  },
  {
   "record_id": "MN-SRC-000015",
   "version": 1,
   "prev_revision_sha256": "f93e31322500b2c583cd4406acc95be82377ee22aed4dffae7a7a84175c42c0c",
   "record_sha256": "eccbdf4d515a658647ff1c46656677059fef9944c4e81d6f64a61e138e25d4b0"
  },
  {
   "record_id": "MN-DEP-000001",
   "version": 1,
   "prev_revision_sha256": "eccbdf4d515a658647ff1c46656677059fef9944c4e81d6f64a61e138e25d4b0",
   "record_sha256": "f4a77e158d3508d1ed1d3d8a9c2541d83df7185c34a5054a815ab335ce7ebf7f"
  },
  {
   "record_id": "MN-DEP-000002",
   "version": 1,
   "prev_revision_sha256": "f4a77e158d3508d1ed1d3d8a9c2541d83df7185c34a5054a815ab335ce7ebf7f",
   "record_sha256": "8adeed5f8c3c9eecd28461b261274eeaee7e85c95d7f428b5dfe3ea06aa68bab"
  },
  {
   "record_id": "MN-DEP-000003",
   "version": 1,
   "prev_revision_sha256": "8adeed5f8c3c9eecd28461b261274eeaee7e85c95d7f428b5dfe3ea06aa68bab",
   "record_sha256": "ec9b9efaa86f3d27387cc563dcc2d403525951edaff0fcbbafcc4c7714289f60"
  },
  {
   "record_id": "MN-DEP-000004",
   "version": 1,
   "prev_revision_sha256": "ec9b9efaa86f3d27387cc563dcc2d403525951edaff0fcbbafcc4c7714289f60",
   "record_sha256": "485df89a40dcc7d054abd53766703b3b2ce40cbd2c386a1d780157dd35b08a83"
  },
  {
   "record_id": "MN-DEP-000005",
   "version": 1,
   "prev_revision_sha256": "485df89a40dcc7d054abd53766703b3b2ce40cbd2c386a1d780157dd35b08a83",
   "record_sha256": "f85eac8bd23be9d10d984f9a408073f09aac11e6c371a010518116968c741bfb"
  },
  {
   "record_id": "MN-DEP-000006",
   "version": 1,
   "prev_revision_sha256": "f85eac8bd23be9d10d984f9a408073f09aac11e6c371a010518116968c741bfb",
   "record_sha256": "b364aab1870b02309577a06a5b869f2625290af456b4cdcdd19ea1336af58547"
  },
  {
   "record_id": "MN-DEP-000007",
   "version": 1,
   "prev_revision_sha256": "b364aab1870b02309577a06a5b869f2625290af456b4cdcdd19ea1336af58547",
   "record_sha256": "23f9d093140b7c84dabdbea5bbb47a5f62a90222fb7f293c4f8e13d435924c7c"
  },
  {
   "record_id": "MN-DEP-000008",
   "version": 1,
   "prev_revision_sha256": "23f9d093140b7c84dabdbea5bbb47a5f62a90222fb7f293c4f8e13d435924c7c",
   "record_sha256": "cdd6ee1236f9e0d6cc8d772a9d67d5b5ac4c057d53159b6f7749d9da526d550a"
  },
  {
   "record_id": "MN-CON-000001",
   "version": 1,
   "prev_revision_sha256": "cdd6ee1236f9e0d6cc8d772a9d67d5b5ac4c057d53159b6f7749d9da526d550a",
   "record_sha256": "81afe4aa9891bfe42ba83df16c48b5ee3611ff1cb50c7c8a7b7e8a97e415c79b"
  },
  {
   "record_id": "MN-CON-000002",
   "version": 1,
   "prev_revision_sha256": "81afe4aa9891bfe42ba83df16c48b5ee3611ff1cb50c7c8a7b7e8a97e415c79b",
   "record_sha256": "9e285b06b38c35e0fa57539ec764779097dd9ad27bbf55c03c75ab3772b7e8d0"
  },
  {
   "record_id": "MN-CON-000003",
   "version": 1,
   "prev_revision_sha256": "9e285b06b38c35e0fa57539ec764779097dd9ad27bbf55c03c75ab3772b7e8d0",
   "record_sha256": "bc13d507c631ddb192b634bac0b4171ebc6cf9fbb841ebc30658b95f155f1137"
  },
  {
   "record_id": "MN-CON-000004",
   "version": 1,
   "prev_revision_sha256": "bc13d507c631ddb192b634bac0b4171ebc6cf9fbb841ebc30658b95f155f1137",
   "record_sha256": "06c65ca248350f05eb47a993845746a8d5df72928796abde7b45ca426558113b"
  },
  {
   "record_id": "MN-PTH-000001",
   "version": 1,
   "prev_revision_sha256": "06c65ca248350f05eb47a993845746a8d5df72928796abde7b45ca426558113b",
   "record_sha256": "2f6c86cf469f0608b2a5bb37f42c22e97506d0abb0e471e3735454eb1413c99a"
  },
  {
   "record_id": "MN-PTH-000002",
   "version": 1,
   "prev_revision_sha256": "2f6c86cf469f0608b2a5bb37f42c22e97506d0abb0e471e3735454eb1413c99a",
   "record_sha256": "1c43d7a65d31d75c097ff8b347ed0be93574bd87ff7d61078bd88b34b7c958e0"
  },
  {
   "record_id": "MN-PTH-000003",
   "version": 1,
   "prev_revision_sha256": "1c43d7a65d31d75c097ff8b347ed0be93574bd87ff7d61078bd88b34b7c958e0",
   "record_sha256": "b88c4a42228fb9555f8083990ec6a8d8b9583ccb207a62ff06a0b56773a7090c"
  },
  {
   "record_id": "c-prime",
   "version": 1,
   "prev_revision_sha256": "b88c4a42228fb9555f8083990ec6a8d8b9583ccb207a62ff06a0b56773a7090c",
   "record_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00"
  },
  {
   "record_id": "c-div",
   "version": 1,
   "prev_revision_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00",
   "record_sha256": "2c1a20454fb8b19dcfade47674d14e52b9088190953b9f28f0d3c0039f53cfe0"
  },
  {
   "record_id": "c-contra",
   "version": 1,
   "prev_revision_sha256": "2c1a20454fb8b19dcfade47674d14e52b9088190953b9f28f0d3c0039f53cfe0",
   "record_sha256": "17192f6a9aa7dff95620e20c8363c306f99ef117143f89133cf80cb89c1e9431"
  },
  {
   "record_id": "c-induct",
   "version": 1,
   "prev_revision_sha256": "17192f6a9aa7dff95620e20c8363c306f99ef117143f89133cf80cb89c1e9431",
   "record_sha256": "016a2e84abc7bf7192c67214ba6e28f907100e9f66a6f0fc26e3d2868289c2c4"
  },
  {
   "record_id": "c-right",
   "version": 1,
   "prev_revision_sha256": "016a2e84abc7bf7192c67214ba6e28f907100e9f66a6f0fc26e3d2868289c2c4",
   "record_sha256": "1fbe6f615805eab5f2c4b685b8dbe0c284c221911ffd757b051ab7e72b631631"
  },
  {
   "record_id": "MN-AGT-000001",
   "version": 1,
   "prev_revision_sha256": "1fbe6f615805eab5f2c4b685b8dbe0c284c221911ffd757b051ab7e72b631631",
   "record_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab"
  }
 ]
}
```

---

## PART 2 — model/chain-anchor.json (FULL)

```
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "04f3ba1b3d616abda387ab6e4a226bb091918d6dce9875e270da847a7b410433",
 "chain_tip_record_id": "MN-AGT-000001",
 "chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "chain_cumulative_sha256": "2289645297f0a225204c5719a9ffe8a449587b8ecbe0717cf9e26992db74099b",
 "chain_length": 63,
 "manifest_counts": {
  "theorems": 4,
  "proofs": 12,
  "formal_proofs": 5,
  "verification_runs": 6,
  "sources": 15,
  "dependencies": 8,
  "contributors": 4,
  "pathways": 3,
  "concepts": 5,
  "ai_agents": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "2289645297f0a225204c5719a9ffe8a449587b8ecbe0717cf9e26992db74099b",
 "prev_chain_length": 63,
 "anchored_utc": "2026-12-05T22:21:29.348180+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 8: add cumulative chain tip (SHA-256 of concatenated record hashes) to the anchor so any record change anywhere moves the pinned tip"
}
```

---

## PART 3 — model/test_model.py (FULL)

```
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
      (source.supports_theorems contains it) AND vice versa (T9a2);
      a "verified" formal proof must have a passing MN-VRF for its
      own formal_proof_id, with the LATEST run in its log successful
      (earlier failures allowed, spec §4.5).
  T10 Append-only revision integrity: record_manifest counts match
      the model for ALL ten record collections; MN- ids are
      contiguous from 1 (concepts carry legacy c-* ids and are
      exempt); every revision_history runs 1..n with no gaps; the
      revision_chain hash chain recomputes, with unique record_ids
      and version == revision_history length; the chain tip, length,
      model SHA and manifest counts are pinned in the external
      chain-anchor file (T10f).
  T11 Publication-reference integrity: every publication_reference
      entry is a resolvable MN-SRC key whose source has a canonical
      URL; a "present" peer-reviewed-publication claim must be
      backed by a source whose source_type is peer_reviewed_journal,
      published_monograph or critical_edition (never repo, lecture
      notes, wiki or other).
  T12 Latest-run freshness: lean-test/runs/latest.json exists, parses,
      and its result/SHAs cross-check against the model AND the
      Lean files on disk — a format-only 64-hex dummy SHA in the
      model environment must FAIL; latest.json must match the run
      record file it points at (T12f) and its toolchain/Mathlib pins
      must match the model (T12g); a missing Lean file fails by name,
      never crashes the suite.
  T13 Statement/author/date integrity + dependency endpoints: every
      theorem's statement is non-empty and distinct, its author
      resolves to a contributor or 'unknown', its date is present;
      every dependency endpoint resolves to a theorem or concept.
  T14 Model↔Lean declaration binding: the formal_proofs records'
      mathlib_declaration values are exactly the declarations
      VerifyClassics.lean prints axioms for.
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
# Reverse direction (Cycle 8, Gemini Cycle 7 (a)): a source's
# supports_theorems must be reciprocated — every theorem it claims
# to support must list it in status_sources. Checking only one
# direction lets a self-consistent swap pass unnoticed.
for s_id, s in srcs.items():
    bad_rev = [t for t in s.get("supports_theorems", [])
               if t not in thms
               or s_id not in thms[t].get("status_sources", [])]
    check(f"T9a2 source {s_id} supports_theorems reciprocated by each "
          f"theorem's status_sources",
          not bad_rev, f"unreciprocated: {bad_rev}" if bad_rev else
          f"{len(s.get('supports_theorems', []))} theorem(s) reciprocate")
for f in m["formal_proofs"]:
    if f["verification_status"] == "verified":
        logs = f.get("verification_logs", [])
        runs = [vrfs.get(v) for v in logs]
        # Cycle 8, Gemini Cycle 7 (a): every attached run must belong
        # to THIS formal proof (formal_proof_id match — a passing
        # MN-VRF from another theorem must never satisfy this one),
        # and the LATEST run in the log must have succeeded. Earlier
        # failures are allowed: spec §4.5 history shows failures
        # then success ("Later successful run does not erase failed
        # runs"). The old all(... == "success") rule contradicted
        # that history rule.
        ok = (bool(logs) and all(runs)
              and all(v.get("formal_proof_id") == f["id"] for v in runs)
              and runs[-1]["build_result"] == "success")
        check(f"T9b verified formal proof {f['id']} has a passing MN-VRF",
              ok, f"logs={logs} latest="
              f"{runs[-1]['build_result'] if runs and runs[-1] else None}")
for p in m["proofs"]:
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        check(f"T9c {p['id']} formalisation belongs to this proof",
              bool(f) and f["proof_id"] == p["id"],
              f"formal proof {p['formalisation']} proof_id="
              f"{f['proof_id'] if f else None}")

# T10 append-only revision integrity
# Cycle 8, Gemini Cycle 7 (a): the chain and manifest cover ALL
# record collections, not just the four Cycle 6 ones. Deleting a
# source, dependency, contributor, pathway or concept used to bypass
# T10a/T10b/T10d entirely, because those collections were not in
# all_records at all.
_CHAIN_COLLECTIONS = (("theorems", m["theorems"]),
                      ("proofs", m["proofs"]),
                      ("formal_proofs", m["formal_proofs"]),
                      ("verification_runs", m["verification_runs"]),
                      ("sources", m["sources"]),
                      ("dependencies", m["dependencies"]),
                      ("contributors", m["contributors"]),
                      ("pathways", m["pathways"]),
                      ("concepts", m["concepts"]),
                      ("ai_agents", m["ai_agents"]))
manifest = m.get("record_manifest", {})
for key, coll in _CHAIN_COLLECTIONS:
    man = manifest.get(key, {})
    ids = sorted(r["id"] for r in coll)
    check(f"T10a manifest count matches {key}",
          man.get("count") == len(coll) and man.get("ids") == ids,
          f"manifest={man.get('count')} actual={len(coll)}")
    if key != "concepts":
        # Concepts carry legacy c-* ids, not MN- ids, so contiguity
        # does not apply to them; every MN- collection is contiguous.
        nums = [int(i.rsplit("-", 1)[1]) for i in ids]
        check(f"T10b {key} ids contiguous from 1 (deletion breaks this)",
              nums == list(range(1, len(ids) + 1)), f"ids={ids}")
all_records = []
for _key, _coll in _CHAIN_COLLECTIONS:
    all_records += _coll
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
# Cycle 8, Gemini Cycle 7 (a): chain record_ids must be unique and
# each entry's version must equal the record's revision_history
# length — repeating one record while omitting another used to pass
# on length alone.
_chain_ids = [e.get("record_id") for e in _chain]
if len(_chain_ids) != len(set(_chain_ids)):
    _chain_ok = False
for entry in _chain:
    rec = next((r for r in all_records if r["id"] == entry["record_id"]), None)
    if rec is None:
        _chain_ok = False
        break
    if entry.get("version") != len(rec.get("revision_history", [])):
        _chain_ok = False
        break
    rec_sha = hashlib.sha256(_canon(rec)).hexdigest()
    if rec_sha != entry["record_sha256"] or entry["prev_revision_sha256"] != _prev:
        _chain_ok = False
        break
    _prev = rec_sha
check("T10d revision_chain recomputes (hash chain over current versions)",
      _chain_ok, f"{len(_chain)} entries, {len(all_records)} records")
# T10f — external anchor (Cycle 8, Gemini Cycle 7 (a)/(e)): the chain
# tip, length, model SHA and manifest counts are pinned OUTSIDE the
# model file in model/chain-anchor.json. A lying manifest plus a
# regenerated chain inside the model alone can no longer pass: the
# anchor must match the current model, and re-anchoring records the
# previous tip, so a tip change is visible in the anchor's own diff.
# The cumulative tip (SHA-256 of the concatenated record hashes in
# chain order) is checked as well as the last-record tip: the last
# record's hash alone does not move when an EARLY record changes,
# but the cumulative tip moves on any record change anywhere.
_anchor_path = Path(path).resolve().parent / "chain-anchor.json"
try:
    _anchor = json.loads(_anchor_path.read_text(encoding="utf-8"))
    _model_sha = hashlib.sha256(Path(path).resolve().read_bytes()).hexdigest()
    _tip = _chain[-1]["record_sha256"] if _chain else ""
    _cumulative = hashlib.sha256(
        "".join(e["record_sha256"] for e in _chain).encode()).hexdigest()
    _anchor_counts = {k: manifest.get(k, {}).get("count")
                      for k, _c in _CHAIN_COLLECTIONS}
    check("T10f chain anchor matches the model (tip + cumulative tip + "
          "length + model SHA + manifest counts)",
          _anchor.get("model_sha256") == _model_sha
          and _anchor.get("chain_tip_sha256") == _tip
          and _anchor.get("chain_cumulative_sha256") == _cumulative
          and _anchor.get("chain_length") == len(_chain)
          and _anchor.get("manifest_counts") == _anchor_counts,
          f"anchor tip={str(_anchor.get('chain_tip_sha256'))[:12]} "
          f"model tip={_tip[:12]} anchor cumulative="
          f"{str(_anchor.get('chain_cumulative_sha256'))[:12]} current="
          f"{_cumulative[:12]} anchor model sha="
          f"{str(_anchor.get('model_sha256'))[:12]} current="
          f"{_model_sha[:12]}")
except (OSError, ValueError) as _e:
    check("T10f chain anchor exists and parses", False, str(_e))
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
        # Cycle 8, Gemini Cycle 7 (a): the read is guarded — a
        # missing Lean file must FAIL this check by name, never crash
        # the suite with an unhandled FileNotFoundError.
        try:
            _disk = (_repo_root / _rel).read_bytes() if _rel else b""
        except OSError as _e:
            check(f"T12e latest.json {_field} == model pin == on-disk file hash",
                  False, f"Lean file unreadable ({_rel}): {_e}")
            continue
        _disk_sha = hashlib.sha256(_disk).hexdigest() if _disk else ""
        # A format-only 64-hex dummy in the model env fails here: it
        # cannot equal the on-disk file hash.
        check(f"T12e latest.json {_field} == model pin == on-disk file hash",
              _lat_env.get(_field) == _env.get(_field) == _disk_sha
              and bool(_disk_sha),
              f"latest={str(_lat_env.get(_field))[:12]} "
              f"model={str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    # T12f (Cycle 8, Gemini Cycle 7 (a)): latest.json must match the
    # run record file it points at — a latest.json edited to claim a
    # PASS the run record does not show must fail.
    try:
        _run_rec = json.loads(
            (_repo_root / "lean-test" / "runs" / _run_file).read_text(
                encoding="utf-8"))
        _run_env = _run_rec.get("environment", {})
        check("T12f latest.json matches runs/<run_file> on disk",
              _run_rec.get("result") == _latest.get("result")
              and _run_rec.get("run_finished_utc")
              == _latest.get("run_finished_utc")
              and _run_env.get("verify_file_sha256")
              == _lat_env.get("verify_file_sha256")
              and _run_env.get("test_file_sha256")
              == _lat_env.get("test_file_sha256"),
              f"run file result={_run_rec.get('result')} "
              f"latest result={_latest.get('result')}")
    except (OSError, ValueError) as _e:
        check("T12f latest.json matches runs/<run_file> on disk",
              False, f"run record unreadable ({_run_file}): {_e}")
    # T12g (Cycle 8, Gemini Cycle 7 (a)): latest.json toolchain and
    # Mathlib pins must match the model pins.
    check("T12g latest.json lean_toolchain / mathlib_rev match the model",
          _lat_env.get("pinned_lean_toolchain") == _env.get("lean_toolchain")
          and _lat_env.get("pinned_mathlib_rev") == _env.get("mathlib_rev"),
          f"latest toolchain={_lat_env.get('pinned_lean_toolchain')} "
          f"model={_env.get('lean_toolchain')} latest mathlib="
          f"{str(_lat_env.get('pinned_mathlib_rev'))[:12]} model="
          f"{str(_env.get('mathlib_rev'))[:12]}")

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

# T14 model<->Lean declaration binding (Cycle 8, Gemini Cycle 7 (e)):
# the five formal_proofs records' mathlib_declaration values must be
# exactly the five declarations VerifyClassics.lean prints axioms
# for. Otherwise the pipeline could verify one set of theorems while
# the model claims another. The pipeline (verify_pipeline.py v5)
# derives its EXPECTED_DECLS from the model the same way, so the
# binding is enforced on both sides.
try:
    _vc_text = (_repo_root / "lean-test" / "leantest" / "Leantest"
                / "VerifyClassics.lean").read_text(encoding="utf-8")
    _lean_decls = sorted(set(re.findall(
        r"^#print axioms\s+(\S+)\s*$", _vc_text, re.M)))
    _vc_err = ""
except OSError as _e:
    _lean_decls = []
    _vc_err = str(_e)
_fml_decls = sorted(f.get("mathlib_declaration")
                    for f in m["formal_proofs"])
check("T14 formal_proofs mathlib_declaration == VerifyClassics.lean "
      "#print axioms declarations",
      _lean_decls == _fml_decls and len(_fml_decls) == 5
      and all(_fml_decls),
      f"lean={_lean_decls} model={_fml_decls}" if not _vc_err else _vc_err)

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
    sys.exit(1)
print("RESULT: ALL TESTS PASS")
```

---

## PART 4 — model/regenerate_chain.py (FULL)

```
#!/usr/bin/env python3
"""MATHNET revision-chain regeneration tool (Cycle 8, Gemini Cycle 7 (a)).

Regenerates `record_manifest` and `revision_chain` in
mathnet-model-v1.json and re-anchors the result in
model/chain-anchor.json. This is the ONLY sanctioned way to change
the chain.

Two paths:
  1. Pure extension (no record changed): the current chain verifies
     as it stands, and the recomputed chain must preserve the
     existing entries byte-for-byte (append-only).
  2. Content edit: a record changed, so the current chain no longer
     verifies. Then --previous-model <path to the model BEFORE the
     edit> is REQUIRED. The tool verifies the OLD chain against the
     previous model, diffs the two models record by record, refuses
     any removal without a dated tombstone, and appends a new
     revision_history entry (spec §3.6: no record is ever edited in
     place) to every changed record. The diff is printed, so the
     change is explained, not hidden.

Why an anchor file exists at all: the manifest and the chain live
inside the model file, so a liar who deletes a record and
recomputes the chain inside the same file could pass every
in-file check. The anchor pins the tip, length, model SHA and
manifest counts in a SECOND file — including a CUMULATIVE tip
(SHA-256 of the concatenated record hashes in chain order), which
moves on ANY record change anywhere in the chain, unlike the last
record's hash alone. test_model.py T10f fails unless the anchor
matches the current model, and the CI gate
(.github/workflows/mathnet-ci.yml) additionally checks that a
model change in a push is accompanied by an anchor change whose
prev_chain_cumulative_sha256 equals the cumulative tip at the
push's base commit.
Regenerating therefore leaves evidence in two files and in git
history; it cannot silently hide a deletion. It does not make a
lie impossible — a single-file model has no fully external source
of truth — it makes a lie detectable in review. That limit is
stated in cycle-08-log.md, not hidden.

Usage:
  python3 regenerate_chain.py --reason "why the chain is changing"
  python3 regenerate_chain.py --reason "..." --previous-model <path>
  python3 regenerate_chain.py --verify-only

Exit 0 only if the chain (and, after regeneration, the anchor)
verify. The model is written with the file's own formatting
(indent=1, ensure_ascii=False, trailing newline) so the diff of a
regeneration shows only the records that actually changed.

Chain order (fixed, documented): theorems, proofs, formal_proofs,
verification_runs, sources, dependencies, contributors, pathways,
concepts, ai_agents — each in file order. Every record in every
collection carries a revision_history (v1 added by this tool where
it was missing, with an honest reason — no content change).
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "mathnet-model-v1.json"
ANCHOR_PATH = HERE / "chain-anchor.json"

CHAIN_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                     "verification_runs", "sources", "dependencies",
                     "contributors", "pathways", "concepts", "ai_agents")
# The Cycle 6 chain covered only these four collections; the
# pre-regeneration check verifies the existing chain in its own
# shape before extending it.
CYCLE6_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                      "verification_runs")
MN_COLLECTIONS = tuple(c for c in CHAIN_COLLECTIONS if c != "concepts")


def canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()


def record_sha(record):
    return hashlib.sha256(canon(record)).hexdigest()


def verify_chain(model, collections=CHAIN_COLLECTIONS):
    """Recompute the chain over the given collections' records.
    Returns (ok, detail). Pure apart from the model dict passed in."""
    chain = model.get("revision_chain", [])
    records = []
    for key in collections:
        records += model.get(key, [])
    by_id = {r["id"]: r for r in records}
    if len(chain) != len(records):
        return False, (f"chain length {len(chain)} != "
                       f"{len(records)} records")
    if len({e.get("record_id") for e in chain}) != len(chain):
        return False, "duplicate record_id in revision_chain"
    prev = "0" * 64
    for entry in chain:
        rec = by_id.get(entry.get("record_id"))
        if rec is None:
            return False, (f"chain entry for unknown record "
                           f"{entry.get('record_id')}")
        if entry.get("version") != len(rec.get("revision_history", [])):
            return False, (f"chain version for {entry.get('record_id')} "
                           f"!= revision_history length")
        sha = record_sha(rec)
        if sha != entry.get("record_sha256"):
            return False, (f"record hash mismatch for "
                           f"{entry.get('record_id')}")
        if entry.get("prev_revision_sha256") != prev:
            return False, (f"prev-link mismatch at "
                           f"{entry.get('record_id')}")
        prev = sha
    return True, f"{len(chain)} entries verify"


def build_manifest(model):
    manifest = {}
    for key in CHAIN_COLLECTIONS:
        coll = model.get(key, [])
        ids = sorted(r["id"] for r in coll)
        manifest[key] = {
            "count": len(coll),
            "first_id": ids[0] if ids else None,
            "last_id": ids[-1] if ids else None,
            "ids": ids,
            "contiguous_from_1": (
                [int(i.rsplit("-", 1)[1]) for i in ids]
                == list(range(1, len(ids) + 1))
                if key in MN_COLLECTIONS else False),
        }
    return manifest


def build_chain(model):
    chain = []
    prev = "0" * 64
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            sha = record_sha(rec)
            chain.append({
                "record_id": rec["id"],
                "version": len(rec.get("revision_history", [])),
                "prev_revision_sha256": prev,
                "record_sha256": sha,
            })
            prev = sha
    return chain


def ensure_revision_histories(model):
    """Add v1 revision_history where a record has none. Returns the
    list of record ids touched. No content field is changed."""
    touched = []
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if not rec.get("revision_history"):
                rec["revision_history"] = [{
                    "version": 1,
                    "date": "2026-12-05",
                    "by": "MN-AGT-000001",
                    "reason": ("Initial entry in the relational model "
                               "(Step 1, 5 Dec 2026); revision_history v1 "
                               "added Cycle 8 (5 Dec 2026) to bring this "
                               "record under spec §3.1 — no content change."),
                    "changes": "Added revision_history v1 (no content change).",
                }]
                touched.append(rec["id"])
    return touched


def diff_records(prev_model, model):
    """Compare two models record by record. Returns
    (changed, added, removed): ids whose canonical JSON differs,
    ids only in the new model, ids only in the old model."""
    def by_id(m):
        out = {}
        for key in CHAIN_COLLECTIONS:
            for rec in m.get(key, []):
                out[rec["id"]] = rec
        return out
    prev, cur = by_id(prev_model), by_id(model)
    changed = sorted(i for i in prev if i in cur
                     and canon(prev[i]) != canon(cur[i]))
    added = sorted(i for i in cur if i not in prev)
    removed = sorted(i for i in prev if i not in cur)
    return changed, added, removed


def append_version_entries(model, prev_model, changed, reason):
    """Spec §3.6: no record is ever edited in place. Every changed
    record gains a new revision_history entry (version = previous
    length + 1) recording the change, with a field-level summary.
    Returns the list of (id, new_version, changed_fields)."""
    prev_by_id = {}
    for key in CHAIN_COLLECTIONS:
        for rec in prev_model.get(key, []):
            prev_by_id[rec["id"]] = rec
    out = []
    today = datetime.now(timezone.utc).date().isoformat()
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if rec["id"] not in changed:
                continue
            old = prev_by_id[rec["id"]]
            fields = sorted(f for f in set(old) | set(rec)
                            if f != "revision_history"
                            and old.get(f) != rec.get(f))
            hist = rec.setdefault("revision_history", [])
            new_version = len(old.get("revision_history", [])) + 1
            hist.append({
                "version": new_version,
                "date": today,
                "by": "MN-AGT-000001",
                "reason": reason,
                "changes": ("Changed field(s): " + ", ".join(fields)
                            if fields else "Record changed."),
            })
            out.append((rec["id"], new_version, fields))
    return out


def write_model(model):
    text = json.dumps(model, indent=1, ensure_ascii=False) + "\n"
    MODEL_PATH.write_text(text, encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cumulative_tip(chain):
    """Cumulative chain tip: SHA-256 of the concatenated record hashes
    in chain order. Unlike the last entry's record hash, this moves
    on ANY record change anywhere in the chain — so the anchor pins
    the whole chain, not just its last record."""
    return hashlib.sha256(
        "".join(e["record_sha256"] for e in chain).encode()).hexdigest()


def write_anchor(model_sha, chain, manifest, prev_tip, prev_length,
                 reason, prev_cumulative=None):
    anchor = {
        "anchor_version": 1,
        "model_file": "model/mathnet-model-v1.json",
        "model_sha256": model_sha,
        "chain_tip_record_id": chain[-1]["record_id"] if chain else None,
        "chain_tip_sha256": chain[-1]["record_sha256"] if chain else None,
        "chain_cumulative_sha256": cumulative_tip(chain),
        "chain_length": len(chain),
        "manifest_counts": {k: v["count"] for k, v in manifest.items()},
        "prev_chain_tip_sha256": prev_tip,
        "prev_chain_cumulative_sha256": prev_cumulative,
        "prev_chain_length": prev_length,
        "anchored_utc": datetime.now(timezone.utc).isoformat(),
        "anchored_by": "MN-AGT-000001",
        "anchor_reason": reason,
    }
    ANCHOR_PATH.write_text(
        json.dumps(anchor, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    return anchor


def verify_current_chain(model):
    """Try the Cycle 8 shape first, then the Cycle 6 shape.
    Returns (ok, detail, shape)."""
    ok, detail = verify_chain(model, CHAIN_COLLECTIONS)
    if ok:
        return ok, detail, "Cycle 8 (10 collections)"
    ok, detail = verify_chain(model, CYCLE6_COLLECTIONS)
    return ok, detail, "Cycle 6 (4 collections)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reason", default="",
                    help="why the chain is being regenerated (required)")
    ap.add_argument("--verify-only", action="store_true",
                    help="check the current chain + anchor, change nothing")
    ap.add_argument("--previous-model", default="",
                    help="path to the model BEFORE a content edit, "
                    "required when the current chain no longer verifies "
                    "because records changed (the tool then proves the "
                    "chain diff is explained by the record diff)")
    args = ap.parse_args()

    model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
    ok, detail, _shape = verify_current_chain(model)
    if args.verify_only:
        print(f"chain ({_shape}): {'OK' if ok else 'FAIL'} — {detail}")
        if ANCHOR_PATH.is_file():
            anchor = json.loads(ANCHOR_PATH.read_text(encoding="utf-8"))
            model_sha = hashlib.sha256(
                MODEL_PATH.read_bytes()).hexdigest()
            tip = (model.get("revision_chain", []) or [{}])[-1].get(
                "record_sha256")
            anchor_ok = (anchor.get("model_sha256") == model_sha
                         and anchor.get("chain_tip_sha256") == tip
                         and anchor.get("chain_length")
                         == len(model.get("revision_chain", [])))
            print(f"anchor: {'OK' if anchor_ok else 'FAIL'} — "
                  f"tip={str(anchor.get('chain_tip_sha256'))[:12]} "
                  f"model tip={str(tip)[:12]}")
            return 0 if (ok and anchor_ok) else 1
        print("anchor: FAIL — chain-anchor.json missing")
        return 1
    if not args.reason:
        print("REFUSING to regenerate: --reason is required. State why "
              "the chain is changing.", file=sys.stderr)
        return 1

    old_chain = model.get("revision_chain", [])
    prev_tip = old_chain[-1]["record_sha256"] if old_chain else None
    prev_cumulative = cumulative_tip(old_chain) if old_chain else None
    prev_length = len(old_chain)

    if not ok:
        # The chain does not verify because records changed. Prove
        # the change is explained: the OLD chain must verify against
        # the PREVIOUS model, and the record diff must be printed.
        if not args.previous_model:
            print(f"REFUSING to regenerate: current chain does not "
                  f"verify ({detail}). Supply --previous-model <path "
                  f"to the model before the edit> so the tool can "
                  f"prove the chain diff is explained by the record "
                  f"diff. Regenerating over an unverified chain "
                  f"would hide corruption.", file=sys.stderr)
            return 1
        prev_model = json.loads(
            Path(args.previous_model).read_text(encoding="utf-8"))
        prev_ok, prev_detail, _prev_shape = verify_current_chain(
            prev_model)
        if not prev_ok:
            print(f"REFUSING to regenerate: the previous model "
                  f"({args.previous_model}) does not verify either "
                  f"({prev_detail}). Investigate before regenerating.",
                  file=sys.stderr)
            return 1
        changed, added, removed = diff_records(prev_model, model)
        if removed:
            tombs = {t.get("record", "") for t in
                     model.get("tombstones", [])}
            unrecorded = [r for r in removed
                          if not any(r in t for t in tombs)]
            if unrecorded:
                print(f"REFUSING to regenerate: record(s) removed "
                      f"with no tombstone: {unrecorded}. Spec §3.6: "
                      f"records are never deleted — supersede or "
                      f"withdraw with a dated tombstone.",
                      file=sys.stderr)
                return 1
        print(f"record diff vs previous model: changed={changed} "
              f"added={added} removed={removed}")
        versioned = append_version_entries(model, prev_model, changed,
                                           args.reason)
        for rid, ver, fields in versioned:
            print(f"  {rid}: revision_history v{ver} appended "
                  f"(fields: {', '.join(fields)})")

    touched = ensure_revision_histories(model)
    model["record_manifest"] = build_manifest(model)
    new_chain = build_chain(model)
    if ok:
        # Pure extension (no record changed): the previously existing
        # entries must be preserved byte-for-byte (append-only). If
        # any of the first prev_length entries changed, something
        # rewrote history — refuse.
        if new_chain[:prev_length] != old_chain:
            print("REFUSING to regenerate: recomputed chain differs "
                  "from the existing chain in its first "
                  f"{prev_length} entries. History would be rewritten, "
                  "not extended.", file=sys.stderr)
            return 1
    model["revision_chain"] = new_chain
    model_sha = write_model(model)
    anchor = write_anchor(model_sha, new_chain,
                          model["record_manifest"], prev_tip,
                          prev_length, args.reason,
                          prev_cumulative=prev_cumulative)
    ok, detail = verify_chain(model)
    print(f"revision_history v1 added to {len(touched)} record(s): "
          f"{touched}")
    print(f"chain: {prev_length} -> {len(new_chain)} entries; "
          f"tip {str(prev_tip)[:12]} -> "
          f"{str(anchor['chain_tip_sha256'])[:12]}; cumulative "
          f"{str(prev_cumulative)[:12]} -> "
          f"{str(anchor['chain_cumulative_sha256'])[:12]}")
    print(f"anchor written: model_sha256="
          f"{model_sha[:12]}… chain_length={len(new_chain)}")
    print(f"chain verify after regeneration: "
          f"{'OK' if ok else 'FAIL'} — {detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

---

## PART 5 — model/check_anchor_history.py (FULL)

```
#!/usr/bin/env python3
"""MATHNET chain-anchor history check (Cycle 8, (e), MN-BL-13).

Pins the revision_chain tip / manifest high-water marks against the
PREVIOUS git commit, so a model edit that is not re-anchored — or an
anchor that is rewritten instead of extended — fails the gate.

  python3 check_anchor_history.py [--base-ref <git-ref>]
  python3 check_anchor_history.py --base-model <path> --base-anchor <path>

The HEAD side is always the working-tree files
(model/mathnet-model-v1.json, model/chain-anchor.json). The BASE side
is `git show <base-ref>:<path>` by default (HEAD~1), or the two
explicit files with --base-model/--base-anchor (local testing
without git).

Rules (exit 1 with a named failure otherwise):
  1. The HEAD anchor's model_sha256 must equal the HEAD model file's
     SHA-256 (the anchor pins THIS model, not an older one).
  2. If the model changed base -> HEAD but the anchor did NOT change
     (same chain_cumulative_sha256), the edit was not re-anchored:
     FAIL. A liar who edits the model and leaves the anchor alone is
     caught here even if the in-model chain was re-forged.
  3. If the anchor changed, its prev_chain_cumulative_sha256 (and
     prev_chain_tip_sha256 / prev_chain_length) must equal the BASE
     anchor's values: the anchor is extended, never rewritten.
  4. Manifest counts and chain length are high-water marks: no
     collection count and no chain length may DECREASE base -> HEAD.
     A record removal must go through a dated tombstone record, which
     keeps the record in the collection — so a decrease is a silent
     deletion, and it fails.
  5. If the anchor changed, its model_sha256 must equal the HEAD
     model SHA-256 (rule 1 covers this too, stated twice on purpose).

If the BASE has no anchor file at all (first commit that introduces
one), the history rules are skipped with a note and exit 0 — there
is nothing to pin against yet. The in-model chain itself is checked
by test_model.py (T10/T10f), not here.

Exit 0 only if every applicable rule passes. No files are changed.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_REL = "model/mathnet-model-v1.json"
ANCHOR_REL = "model/chain-anchor.json"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_show(ref, rel):
    """File contents at a git ref, or None if the ref/file is absent."""
    p = subprocess.run(["git", "show", f"{ref}:{rel}"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout


def load_json_text(text, label):
    try:
        return json.loads(text)
    except ValueError as exc:
        print(f"FAIL {label} is not valid JSON: {exc}")
        sys.exit(1)


def main(argv):
    base_ref = "HEAD~1"
    base_model_path = None
    base_anchor_path = None
    i = 0
    while i < len(argv):
        if argv[i] == "--base-ref" and i + 1 < len(argv):
            base_ref = argv[i + 1]
            i += 2
        elif argv[i] == "--base-model" and i + 1 < len(argv):
            base_model_path = argv[i + 1]
            i += 2
        elif argv[i] == "--base-anchor" and i + 1 < len(argv):
            base_anchor_path = argv[i + 1]
            i += 2
        else:
            print(f"FAIL unknown argument: {argv[i]}")
            return 1

    head_model_path = HERE.parent / MODEL_REL
    head_anchor_path = HERE.parent / ANCHOR_REL
    if not head_model_path.is_file():
        print(f"FAIL HEAD model not found: {head_model_path}")
        return 1
    if not head_anchor_path.is_file():
        print(f"FAIL HEAD anchor not found: {head_anchor_path}")
        return 1
    head_model_sha = sha256_file(head_model_path)
    head_anchor = load_json_text(
        head_anchor_path.read_text(encoding="utf-8"), "HEAD anchor")
    fails = []

    # Rule 1: HEAD anchor pins the HEAD model.
    if head_anchor.get("model_sha256") != head_model_sha:
        fails.append(
            "HEAD anchor model_sha256 does not equal the HEAD model "
            f"SHA-256 (anchor={str(head_anchor.get('model_sha256'))[:12]} "
            f"model={head_model_sha[:12]})")

    # BASE side.
    if base_model_path or base_anchor_path:
        base_model_text = (Path(base_model_path).read_text(
            encoding="utf-8") if base_model_path else None)
        base_anchor_text = (Path(base_anchor_path).read_text(
            encoding="utf-8") if base_anchor_path else None)
    else:
        base_model_text = git_show(base_ref, MODEL_REL)
        base_anchor_text = git_show(base_ref, ANCHOR_REL)

    if base_anchor_text is None:
        print("NOTE no anchor at the base ref — history rules skipped "
              "(first anchor commit); rule 1 "
              f"({'PASS' if not fails else 'FAIL'}) only.")
        if fails:
            print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
            return 1
        print("RESULT: ANCHOR HISTORY OK (no base anchor to pin against)")
        return 0
    base_anchor = load_json_text(base_anchor_text, "BASE anchor")
    base_model_sha = (hashlib.sha256(base_model_text.encode("utf-8"))
                      .hexdigest() if base_model_text is not None else None)

    model_changed = (base_model_sha is not None
                     and base_model_sha != head_model_sha)
    anchor_changed = (base_anchor.get("chain_cumulative_sha256")
                      != head_anchor.get("chain_cumulative_sha256"))

    # Rule 2: model edit without re-anchoring.
    if model_changed and not anchor_changed:
        fails.append(
            "model changed base -> HEAD but the chain anchor did not "
            "change (same chain_cumulative_sha256) — re-anchor with "
            "model/regenerate_chain.py before committing")

    # Rule 3: anchor continuity — extended, never rewritten.
    if anchor_changed:
        for prev_field, base_field in (
                ("prev_chain_cumulative_sha256", "chain_cumulative_sha256"),
                ("prev_chain_tip_sha256", "chain_tip_sha256"),
                ("prev_chain_length", "chain_length")):
            if head_anchor.get(prev_field) != base_anchor.get(base_field):
                fails.append(
                    f"anchor continuity broken: HEAD {prev_field} "
                    f"({head_anchor.get(prev_field)}) != BASE {base_field} "
                    f"({base_anchor.get(base_field)}) — the anchor was "
                    "rewritten instead of extended")

    # Rule 4: manifest counts / chain length are high-water marks.
    base_counts = base_anchor.get("manifest_counts", {})
    head_counts = head_anchor.get("manifest_counts", {})
    for coll, base_n in base_counts.items():
        head_n = head_counts.get(coll)
        if head_n is None:
            fails.append(f"manifest_counts lost collection {coll!r}")
        elif head_n < base_n:
            fails.append(
                f"manifest_counts decreased for {coll}: {base_n} -> "
                f"{head_n} — a silent deletion; removals need a dated "
                "tombstone record, which keeps the count")
    base_len = base_anchor.get("chain_length")
    head_len = head_anchor.get("chain_length")
    if (isinstance(base_len, int) and isinstance(head_len, int)
            and head_len < base_len):
        fails.append(f"chain_length decreased: {base_len} -> {head_len}")

    print(f"base={base_ref} model_changed={model_changed} "
          f"anchor_changed={anchor_changed} "
          f"chain_length={base_len}->{head_len}")
    if fails:
        print(f"RESULT: {len(fails)} FAILING CHECK(S):")
        for f in fails:
            print(f"  - {f}")
        return 1
    print("RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, "
          "continuity holds, no count decreased")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

## PART 6 — lean-test/verify_pipeline.py v5 (FULL)

```
#!/usr/bin/env python3
"""MATHNET Cycle 8 — Automated Lean verification pipeline (Step 2, v5).

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 8 changes (Gemini Cycle 7 challenge, implemented 5 Dec 2026):
  - Per-declaration upper-bound axiom gates (d): the global subset
    gate test_axioms_within_allowed() is REMOVED — it was redundant
    with parse_axioms() and too permissive (a Classical.choice /
    Quot.sound regression into two_plus_two passed silently while
    TEST_AXIOM_REASONS still claimed "no axioms"). The gate is now
    test_axioms_within_max(): set(got) <= set(TEST_MAX_AXIOMS[decl])
    — two_plus_two, add_comm_example and sum_first_three have max
    [], three_dvd_twelve has max ["propext"], so a future
    constructive Nat.instDecidableDvd that drops [propext] still
    passes ([] <= {"propext"}) while any classical-axiom regression
    fails. The same per-declaration <= upper-bound rule now applies
    to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing the exact
    equality that would have failed a future constructive Mathlib
    proof dropping an axiom. TEST_AXIOM_REASONS is documentation
    only and is labelled so in the run record.
  - ERROR/FAIL split hardened (b): stderr is now scanned for sorry /
    sorryAx even when a Lean run does not complete — TimeoutExpired
    stderr/stdout are captured (run_captured), and test_stderr from
    the Test.lean step (previously captured and never checked) is
    scanned too. A sorry printed before a timeout/kill is a genuine
    FAIL, never ERROR. Missing pinned Lean files are a genuine FAIL
    (presence checks in step 0), not an infrastructure ERROR.
  - Consecutive-error escalation (b): escalation now fires on
    _consec_errors >= 3 as well as >=3 consecutive timeouts, and
    consecutive_error_count() counts only the TRAILING run of
    timeouts — a non-timeout ERROR resets the timeout count, so a
    mixed streak [timeout, oom, timeout, timeout] no longer counts
    3 timeouts.
  - Contradictions fixed: mint_decision() now returns
    mint_required False when no formal proof is currently
    "verified" (its second FAIL branch used to return True,
    contradicting its own docstring and the spec); and the pipeline
    now genuinely resolves verify_file / test_file from the model
    (the Cycle 4 docstring claimed this while main() still hashed
    and executed the hardcoded VERIFY_FILE / TEST_FILE constants —
    those constants are deleted).
  - Model<->Lean declaration binding (e): EXPECTED_DECLS is derived
    from the model's formal_proofs[*].mathlib_declaration (check
    formal_proofs_carry_lean_declarations), so the pipeline verifies
    exactly the declarations the model claims — verified one set
    while claiming another is now impossible.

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
    (TEST_AXIOM_REASONS) and is checked against its own upper-bound
    max (TEST_MAX_AXIOMS, Cycle 8).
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
# NOTE (Cycle 8): there are deliberately NO hardcoded VERIFY_FILE /
# TEST_FILE constants any more. The Lean file paths are resolved from
# the model environment (verify_file / test_file) in main() — the
# Cycle 4 docstring claimed this while main() still hashed and ran
# the constants. Resolving from the model is what makes the claim
# true; a model that points elsewhere is honoured, not overridden.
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
# DOCUMENTATION ONLY: the enforced gate is TEST_MAX_AXIOMS below, not
# these reasons. A reason string is never evidence by itself (Cycle 8,
# Gemini Cycle 7 (d)).
TEST_AXIOM_REASONS = {
    "two_plus_two": "rfl on a closed Nat equality — no axioms.",
    "three_dvd_twelve": "`by decide` on 3 ∣ 12: propext enters via "
        "Nat's Decidable instance for (∣) (decidable_of_iff), not via "
        "of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
    "add_comm_example": "Nat.add_comm is a core-Lean theorem — no axioms.",
    "sum_first_three": "rfl on a closed Nat equality — no axioms.",
}
# Per-declaration UPPER-BOUND axiom gates (Cycle 8, Gemini Cycle 7
# (d)). The gate is set(got) <= set(MAX[decl]): a declaration may use
# FEWER axioms than its max (a future constructive proof that drops
# [propext] passes), but never more, and never an axiom outside the
# allowed set (parse_axioms enforces that first). The old global
# subset gate allowed Classical.choice / Quot.sound to creep into
# any Test.lean declaration unnoticed.
TEST_MAX_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# VerifyClassics.lean: today every declaration uses all three standard
# axioms, so each max is the full allowed set — the SAME per-declaration
# <= rule, which (unlike the old exact equality) lets a future
# constructive Mathlib proof drop an axiom without failing the run.
VERIFY_MAX_AXIOMS = {decl: sorted(ALLOWED_AXIOMS)
                     for decl in EXPECTED_DECLS}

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


def test_axioms_within_max(axioms, max_map):
    """Per-declaration upper-bound axiom gate (Cycle 8, D).

    Returns (ok, violations): True iff every declaration's axiom
    list is a subset of ITS OWN max (not of the global allowed set).
    A declaration may use fewer axioms than its max — a future
    constructive Nat.instDecidableDvd that drops [propext] from
    three_dvd_twelve passes — but never more, and never an axiom
    outside its max. Deliberately NOT an exact match and NOT a
    global subset: the global subset gate (Cycle 6) let a
    Classical.choice / Quot.sound regression into two_plus_two pass
    silently. Pure function — no I/O.
    """
    violations = {}
    for decl, ax_list in (axioms or {}).items():
        allowed = set((max_map or {}).get(decl, []))
        extra = sorted(set(ax_list or []) - allowed)
        if extra:
            violations[decl] = extra
    # A declaration missing from the map has max [] — anything it
    # uses is a violation; a declaration with no axioms never is.
    return (not violations), violations


def stderr_sorry_match(stderr):
    """Return the sorry/sorryAx word found in stderr, or None.

    Used to catch a sorry that only appears in stderr when a Lean
    run did not complete (timeout / kill / non-zero exit), where
    parse_axioms() never runs. A sorry printed before a timeout is
    a genuine verification failure, never an infrastructure error
    (Cycle 8, Gemini Cycle 7 (b)). Accepts str or bytes (timeout
    exceptions hand stderr back as bytes). Pure function — no I/O.
    """
    if isinstance(stderr, bytes):
        stderr = stderr.decode("utf-8", "replace")
    if not stderr:
        return None
    m = re.search(r"\bsorry(Ax)?\b", stderr, re.IGNORECASE)
    return m.group(0) if m else None


def mint_decision(result, result_kind, formal_statuses):
    """Decide, in code, whether this run requires an MN-VRF mint.

    Returns {"mint_required": bool, "reason": str}. Only a genuine
    verification FAIL on a formal proof that is currently
    "verified" requires a mint (the status transition
    verified -> failed, spec §3.6/§4.5). PASS and ERROR never
    require one. A genuine FAIL when NO formal proof is currently
    "verified" requires NO mint — there is no status transition to
    record (Cycle 8 fix, Gemini Cycle 7: the old second branch
    returned mint_required True here, contradicting this docstring
    and the spec). The failure run record itself is the evidence;
    the operator must still investigate. The pipeline never mints
    itself and never edits the model, so the mint remains an
    operator step.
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
        return {"mint_required": False,
                "reason": "genuine verification failure, but no formal "
                "proof is currently 'verified' — no status transition "
                "to mint (spec §3.6/§4.5); the failure run record "
                "itself is the evidence; the operator must still "
                "investigate."}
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
    timeout_count counts only the TRAILING run of timeout-ERRORs —
    a non-timeout ERROR resets it (Cycle 8, Gemini Cycle 7 (b)):
    a mixed streak [timeout, oom, timeout, timeout] (oldest to
    newest) has timeout_count 2, not 3. Pure function apart from
    reads.
    """
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        return 0, 0
    files = sorted(p for p in runs_dir.glob("run-*.json"))
    errors = timeouts = 0
    timeouts_broken = False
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
        if timeouts_broken:
            pass
        elif "timeout" in blob.lower():
            timeouts += 1
        else:
            timeouts_broken = True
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


def run_captured(cmd, cwd, timeout):
    """Run a Lean step, capturing timeout output (Cycle 8, (b)).

    Like run(), but a timeout does NOT raise: it returns
    (None, timeout_seconds, exc) with exc.stdout / exc.stderr
    captured, so a sorry printed to stderr before the timeout can
    still be scanned and classified as a genuine FAIL instead of
    being lost. NOTE: CPython hands TimeoutExpired.stderr back as
    BYTES even with text=True, so the exception's output is decoded
    to str here — a caller must never assume its type.
    FileNotFoundError / OSError (missing binary) still raise, as in
    run(). Returns (proc, duration, timeout_exc) where exactly one
    of proc / timeout_exc is not None.
    """
    try:
        proc, dur = run(cmd, cwd, timeout)
        return proc, dur, None
    except subprocess.TimeoutExpired as exc:
        for attr in ("stdout", "stderr"):
            value = getattr(exc, attr, None)
            if isinstance(value, bytes):
                setattr(exc, attr,
                        value.decode("utf-8", "replace"))
        return None, float(timeout), exc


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

    print("MATHNET Lean verification pipeline — Cycle 8 (Step 2, v5)")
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
    # Resolved from the model environment in step 0 (Cycle 8: no
    # hardcoded Lean paths anywhere in this script).
    verify_path = None
    test_path = None
    expected_decls = list(EXPECTED_DECLS)

    try:
        # --- 0. Load model pins (toolchain / Mathlib / file SHAs) ---
        model = json.loads(MODEL.read_text())
        env = model.get("environment", {})
        boundary = boundary_from_model(env)
        pinned_verify_sha = env.get("verify_file_sha256")
        pinned_toolchain = env.get("lean_toolchain")
        pinned_mathlib_rev = env.get("mathlib_rev")
        pinned_test_sha = env.get("test_file_sha256")
        if pinned_test_sha is None:
            check("test_file_sha256_pinned_in_model", False,
                  "environment.test_file_sha256 absent from model")
        if pinned_verify_sha is None:
            check("verify_file_sha256_pinned_in_model", False,
                  "environment.verify_file_sha256 absent from model")

        # Both Lean files are pinned by repo-relative path in the model
        # environment (Cycle 3 challenge item (c)); the model is the
        # single source of truth. Cycle 8: the paths are RESOLVED from
        # the model and USED for hashing and execution — the old code
        # only checked they resolved, then hashed and ran hardcoded
        # constants. A missing pinned file is a genuine FAIL, never
        # an infrastructure ERROR (Cycle 8, Gemini Cycle 7 (b)): the
        # hash is computed only when the file is present, so a
        # deletion cannot raise FileNotFoundError into the outer
        # except and be misclassified.
        verify_rel = env.get("verify_file")
        test_rel = env.get("test_file")
        repo_root = HERE.parent
        verify_path = (repo_root / verify_rel) if verify_rel else None
        test_path = (repo_root / test_rel) if test_rel else None
        check("verify_file_path_resolves",
              bool(verify_path) and verify_path.is_file(),
              f"{verify_rel!r} (repo-relative)")
        check("test_file_path_resolves",
              bool(test_path) and test_path.is_file(),
              f"{test_rel!r} (repo-relative)")
        actual_verify_sha = (sha256(verify_path)
                             if verify_path and verify_path.is_file()
                             else "")
        actual_test_sha = (sha256(test_path)
                           if test_path and test_path.is_file() else "")

        # Model<->Lean declaration binding (Cycle 8, Gemini Cycle 7
        # (e)): the declarations the pipeline verifies are the ones
        # the model's formal_proofs records claim, read from
        # formal_proofs[*].mathlib_declaration. A model that does
        # not carry them fails this check by name; the run continues
        # with the module fallback so the remaining checks still
        # execute and report.
        _fml_decls = [f.get("mathlib_declaration")
                      for f in model.get("formal_proofs", [])]
        check("formal_proofs_carry_lean_declarations",
              bool(_fml_decls) and all(_fml_decls)
              and len(_fml_decls) == len(set(_fml_decls)),
              f"mathlib_declaration values: {_fml_decls}")
        if _fml_decls and all(_fml_decls):
            expected_decls = list(_fml_decls)

        check("verify_file_sha256_matches_model",
              bool(actual_verify_sha)
              and actual_verify_sha == pinned_verify_sha,
              f"{actual_verify_sha[:12]}… vs pinned "
              f"{str(pinned_verify_sha)[:12]}…")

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
        if verify_path and verify_path.is_file():
            code = strip_comments(verify_path.read_text())
            sorry_hits = re.findall(r"\bsorry\b|\bsorryAx\b", code)
            check("no_sorry_in_verify_file", not sorry_hits,
                  f"hits={sorry_hits}")
        else:
            print("  SKIP no_sorry_in_verify_file "
                  "(file missing — see step 0)")
        if test_path and test_path.is_file():
            test_code = strip_comments(test_path.read_text())
            test_sorry = re.findall(r"\bsorry\b|\bsorryAx\b", test_code)
            check("no_sorry_in_test_file", not test_sorry,
                  f"hits={test_sorry}")
        else:
            print("  SKIP no_sorry_in_test_file "
                  "(file missing — see step 0)")

        # --- 3. Run VerifyClassics.lean ---
        # Exit-code classification (Cycle 6): a negative code or
        # 137/143 (OOM / SIGKILL / VM interruption) is infrastructure
        # ERROR, not a verification FAIL. A missing binary is the
        # same. Only a plain non-zero exit is a genuine failure.
        # FAIL keeps precedence over ERROR for sorry / SHA mismatch
        # — those are genuine checks above/below and are never
        # downgraded by this classification. Cycle 8: the Lean file
        # path comes from the model (verify_path), and a timeout
        # captures stderr via run_captured so a sorry printed before
        # the timeout is still scanned (see the sorry scan below).
        if not olean_ok:
            print("  SKIP verifyclassics (no .olean cache — see ERROR above)")
        elif not (verify_path and verify_path.is_file()):
            print("  SKIP verifyclassics (file missing — see step 0)")
        else:
            try:
                _verify_arg = str(verify_path.relative_to(LEANTEST))
                proc, verify_dur, _texc = run_captured(
                    ["lake", "env", "lean", _verify_arg],
                    LEANTEST, timeout)
                if _texc is not None:
                    verify_exit = None
                    verify_stdout = _texc.stdout or ""
                    verify_stderr = _texc.stderr or ""
                    check_infra("verifyclassics_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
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
            except (FileNotFoundError, OSError) as exc:
                check_infra("verifyclassics_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan on any non-completed run (Cycle 8, (b)):
            # parse_axioms() below only runs on exit 0, so without
            # this a sorry printed to stderr before a timeout/kill
            # would be classified ERROR. A sorry here is genuine.
            if verify_exit != 0:
                _sorry = stderr_sorry_match(verify_stderr)
                if _sorry:
                    check("verifyclassics_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 4. Parse #print axioms lines (pure function) ---
        # Only parsed when the Lean run completed (exit 0). If it
        # timed out or was killed, parsing empty output would add a
        # spurious genuine failure and misread a timeout as a parse
        # failure — so the parse is skipped, not failed. The sorry
        # scan above already covers the timeout/kill case.
        if verify_exit == 0:
            try:
                axioms = parse_axioms(verify_stdout, verify_stderr,
                                      expected=expected_decls)
                check("axioms_parse", True, f"parsed {len(axioms)} declarations")
                # Per-declaration upper-bound gate (Cycle 8, (d)):
                # set(got) <= set(VERIFY_MAX_AXIOMS[decl]). The old
                # exact equality would fail a future constructive
                # Mathlib proof that drops an axiom; the max for
                # each declaration today is the full standard set.
                _verify_max = {d: VERIFY_MAX_AXIOMS.get(
                    d, sorted(ALLOWED_AXIOMS)) for d in expected_decls}
                for decl in expected_decls:
                    got = axioms.get(decl)
                    check(f"axioms_{decl}_within_max",
                          set(got or []) <= set(_verify_max[decl]),
                          f"got={got} max={_verify_max[decl]}")
                check("axioms_all_expected_present",
                      len(axioms) == len(expected_decls),
                      f"found={len(axioms)} expected={len(expected_decls)}")
            except ValueError as exc:
                check("axioms_parse", False, str(exc))
                axioms = {}
        elif verify_exit is not None:
            print("  SKIP axioms_parse (VerifyClassics did not complete)")

        # --- 5. Core-Lean smoke test (Test.lean, LOCAL re-run) ---
        if not olean_ok:
            print("  SKIP test_lean (no .olean cache — see ERROR above)")
        elif not (test_path and test_path.is_file()):
            print("  SKIP test_lean (file missing — see step 0)")
        else:
            try:
                _test_arg = str(test_path.relative_to(HERE))
                tproc, test_dur, _texc = run_captured(
                    ["lean", _test_arg], HERE, timeout)
                if _texc is not None:
                    test_exit = None
                    test_stdout = _texc.stdout or ""
                    test_stderr = _texc.stderr or ""
                    check_infra("test_lean_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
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
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_lean_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan (Cycle 8, (b)): test_stderr was captured and
            # NEVER checked in v4. A sorry here is genuine, whatever
            # the exit was.
            if test_exit != 0:
                _sorry = stderr_sorry_match(test_stderr)
                if _sorry:
                    check("test_lean_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 6. Test.lean axioms: run a temp copy with #print axioms ---
        # Only probed when Test.lean itself completed (exit 0); a
        # timeout/kill skips the probe instead of failing it.
        # Gate is PER-DECLARATION UPPER BOUND (Cycle 8, (d)): the old
        # global subset check is removed, so a Classical.choice /
        # Quot.sound regression into two_plus_two fails, while a
        # future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve passes.
        if test_exit != 0:
            print("  SKIP test_axioms probe (Test.lean did not complete)")
        else:
            try:
                with tempfile.NamedTemporaryFile(
                        mode="w", suffix=".lean", delete=False,
                        prefix="mathnet-test-axioms-") as tmp:
                    tmp.write(test_path.read_text())
                    tmp.write("\n")
                    for decl in TEST_DECLS:
                        tmp.write(f"#print axioms {decl}\n")
                    tmp_path = Path(tmp.name)
                try:
                    aproc, _adur, _atexc = run_captured(
                        ["lean", str(tmp_path)], HERE, timeout)
                    if _atexc is not None:
                        test_axiom_exit = None
                        test_axiom_stdout = _atexc.stdout or ""
                        test_axiom_stderr = _atexc.stderr or ""
                        check_infra("test_axioms_parse",
                                    f"timeout after {timeout}s — "
                                    "infrastructure error, not a "
                                    "verification failure (spec §3.6/§4.5)")
                    else:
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
                            # Per-declaration upper-bound gate (Cycle 8,
                            # (d)): every declaration's axioms must lie
                            # inside ITS OWN max. TEST_EXPECTED_AXIOMS
                            # is documentation only — it is NOT a gate.
                            within, violations = test_axioms_within_max(
                                test_axioms, TEST_MAX_AXIOMS)
                            check("test_axioms_within_max", within,
                                  f"axioms={test_axioms} "
                                  f"violations={violations} "
                                  f"max_bounds={TEST_MAX_AXIOMS} "
                                  f"(documented expectations, not a gate: "
                                  f"{TEST_EXPECTED_AXIOMS})")
                    # Sorry scan on the probe stderr too (Cycle 8, (b)).
                    if test_axiom_exit != 0:
                        _sorry = stderr_sorry_match(test_axiom_stderr)
                        if _sorry:
                            check("test_axioms_probe_no_sorry_in_stderr",
                                  False,
                                  f"stderr contains {_sorry!r} before a "
                                  f"non-completed probe — genuine "
                                  f"verification failure")
                finally:
                    tmp_path.unlink(missing_ok=True)
            except ValueError as exc:
                check("test_axioms_parse", False, str(exc))
                test_axioms = {}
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
    # Consecutive-error escalation (Cycle 6, hardened Cycle 8): count
    # the trailing ERROR records on this pinned SHA, including this
    # run if it is one. >=3 consecutive ERRORs of ANY kind — or >=3
    # consecutive timeouts — is a logged BLOCKER. Cycle 6 escalated
    # only on timeouts, so three (or fifty) consecutive OOM kills,
    # SIGKILLs or missing-cache ERRORs logged ERROR forever with
    # escalation null (Gemini Cycle 7 (b)).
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
    if _consec_errors >= 3:
        escalation = (f"BLOCKER: >={_consec_errors} consecutive ERRORs "
                      f"on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as an infrastructure error. Do not keep "
                      "logging ERROR.")
    elif _consec_timeouts >= 3:
        escalation = (f"BLOCKER: >={_consec_timeouts} consecutive "
                      f"timeouts on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as a timeout. Do not keep logging ERROR.")
    if escalation:
        print(f"\n{escalation}")
    _mint = mint_decision(result, result_kind, formal_statuses)
    record = {
        "pipeline": "MATHNET Cycle 8 — automated Lean verification (Step 2, v5)",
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
            "axiom_reasons_note": ("Documentation only — the enforced "
                "gate is the per-declaration upper bound "
                "axiom_max_bounds (Cycle 8); a reason string is never "
                "evidence by itself."),
            "axiom_max_bounds": TEST_MAX_AXIOMS,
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
                "pipeline": "MATHNET Cycle 8 — automated Lean verification (Step 2, v5)",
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

---

## PART 7 — lean-test/test_verify_pipeline.py (FULL)

```
#!/usr/bin/env python3
"""Unit tests for MATHNET verify_pipeline.py (Cycles 4–8, Gemini challenges).

Pure-function tests only — no Lean invocation, no file writes outside
the pipeline's own helpers. Run: python3 test_verify_pipeline.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_pipeline as vp  # noqa: E402
from verify_pipeline import (  # noqa: E402
    ALLOWED_AXIOMS,
    EXPECTED_DECLS,
    TEST_AXIOM_REASONS,
    TEST_DECLS,
    TEST_EXPECTED_AXIOMS,
    TEST_MAX_AXIOMS,
    boundary_from_model,
    classify_result,
    classify_subprocess_exit,
    consecutive_error_count,
    mint_decision,
    parse_axioms,
    run_captured,
    stderr_sorry_match,
    strip_comments,
    test_axioms_within_max,
    unique_run_path,
    write_record,
)


def full_output(axiom_map):
    """Build a #print axioms stdout from {decl: [axioms] or None}.

    None means the zero-axiom form ('does not depend on any axioms').
    """
    lines = []
    for decl in EXPECTED_DECLS:
        ax = axiom_map.get(decl, ["propext", "Classical.choice", "Quot.sound"])
        if ax is None:
            lines.append(f"'{decl}' does not depend on any axioms")
        else:
            lines.append(f"'{decl}' depends on axioms: [{', '.join(ax)}]")
    return "\n".join(lines) + "\n"


class TestParseAxioms(unittest.TestCase):
    def test_wrapped_output(self):
        # Long lines wrap mid-list in Lean 4.36.0 output.
        out = (
            "'Nat.infinite_setOfPred_prime' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'irrational_sqrt_two' depends on axioms: [propext, Classical.choice,\n"
            "Quot.sound]\n"
            "'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' "
            "depends on axioms: [propext,\nClassical.choice, Quot.sound]\n"
            "'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
        )
        result = parse_axioms(out)
        self.assertEqual(set(result), set(EXPECTED_DECLS))
        for decl in EXPECTED_DECLS:
            self.assertEqual(set(result[decl]), set(ALLOWED_AXIOMS))

    def test_reordered_axiom_lists(self):
        out = full_output({
            decl: ["Quot.sound", "propext", "Classical.choice"]
            for decl in EXPECTED_DECLS
        })
        result = parse_axioms(out)
        for decl in EXPECTED_DECLS:
            # Order-independent: the set is what matters.
            self.assertEqual(set(result[decl]), set(ALLOWED_AXIOMS))

    def test_zero_axiom_form(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["Finset.sum_range_id"] = None
        result = parse_axioms(full_output(ax_map))
        self.assertEqual(result["Finset.sum_range_id"], [])
        self.assertEqual(set(result["Finset.sum_range_id"]),
                         set())

    def test_sorry_ax_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = ["propext", "sorryAx"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_custom_axiom_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = [
            "propext", "Classical.choice", "Quot.sound", "MyCustomAxiom"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_of_reduce_bool_and_trust_compiler_rejected(self):
        for bad in ("Lean.ofReduceBool", "Lean.trustCompiler"):
            ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                      for decl in EXPECTED_DECLS}
            ax_map["Nat.infinite_setOfPred_prime"] = ["propext", bad]
            with self.assertRaises(ValueError, msg=bad):
                parse_axioms(full_output(ax_map))

    def test_duplicate_declaration_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_duplicate_across_forms_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' does not depend on any axioms\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_extra_declaration_rejected(self):
        out = full_output({}) + (
            "'SomeOther.theorem' depends on axioms: [propext]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_missing_declaration_rejected(self):
        lines = full_output({}).splitlines()[:-1]
        with self.assertRaises(ValueError):
            parse_axioms("\n".join(lines) + "\n")

    def test_stderr_sorry_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="warning: declaration uses 'sorry'\n")

    def test_stderr_error_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="error: unknown identifier 'foo'\n")

    def test_empty_stdout_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms("")

    def test_test_lean_expected_axioms(self):
        # Ground truth, verified live 5 Dec 2026: `decide` makes
        # three_dvd_twelve depend on [propext]; the other three
        # depend on no axioms. Cycle 2 first assumed all four were
        # axiom-free; the parser caught that error.
        out = (
            "'two_plus_two' does not depend on any axioms\n"
            "'three_dvd_twelve' depends on axioms: [propext]\n"
            "'add_comm_example' does not depend on any axioms\n"
            "'sum_first_three' does not depend on any axioms\n"
        )
        result = parse_axioms(out, expected=TEST_DECLS,
                              allowed=ALLOWED_AXIOMS)
        for decl, expected in TEST_EXPECTED_AXIOMS.items():
            self.assertEqual(set(result[decl]), set(expected))


class TestStripComments(unittest.TestCase):
    def test_line_comment_with_sorry_removed(self):
        src = "theorem foo : True := trivial -- sorry here\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_block_comment_with_sorry_removed(self):
        src = "/- sorryAx inside a block comment -/\ntheorem foo : True := trivial\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_nested_block_comments(self):
        src = ("/- outer /- inner sorry -/ still comment -/\n"
               "theorem foo : True := trivial\n")
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_dashes_inside_string_preserved(self):
        src = 'def s := "a -- b /- c -/"\ntheorem foo : True := trivial\n'
        stripped = strip_comments(src)
        self.assertIn('"a -- b /- c -/"', stripped)

    def test_block_comment_markers_inside_string_preserved(self):
        src = 'def s := "/- not a comment -/"\n'
        self.assertIn('"/- not a comment -/"', strip_comments(src))

    def test_line_numbers_preserved(self):
        src = "line one\n-- comment\nline three\n"
        stripped = strip_comments(src)
        self.assertEqual(stripped.count("\n"), src.count("\n"))


class TestBoundaryAndPaths(unittest.TestCase):
    def test_boundary_from_model_verbatim(self):
        env = {"verification_boundary": "Model boundary text.",
               "lean_toolchain": "4.36.0", "mathlib_version": "v4.36.0"}
        self.assertEqual(boundary_from_model(env), "Model boundary text.")

    def test_boundary_derived_without_hardcoded_version(self):
        env = {"lean_toolchain": "9.99.9", "mathlib_version": "v9.99.9"}
        boundary = boundary_from_model(env)
        self.assertIn("9.99.9", boundary)
        self.assertNotIn("4.36.0", boundary)

    def test_unique_run_paths_do_not_collide(self):
        first = unique_run_path()
        second = unique_run_path()
        self.assertNotEqual(first, second)


class TestClassifyResult(unittest.TestCase):
    def test_no_failures_is_pass(self):
        self.assertEqual(classify_result([], []), ("PASS", "pass"))

    def test_genuine_failure_is_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"], []),
            ("FAIL", "verification_failure"))

    def test_infra_only_is_error_not_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("ERROR", "infrastructure_error"))

    def test_genuine_failure_outranks_infra_error(self):
        # A run that both timed out and failed a check is FAIL, not ERROR.
        self.assertEqual(
            classify_result(["test_lean_exit_0", "axioms_parse"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sorry_is_never_downgraded_to_error(self):
        # FAIL precedence (Cycle 6, B): a sorry present alongside a
        # timeout is still FAIL — a sorry must never be downgraded
        # to ERROR by the infrastructure split.
        self.assertEqual(
            classify_result(["no_sorry_in_test_file",
                             "verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sha_mismatch_is_never_downgraded_to_error(self):
        self.assertEqual(
            classify_result(["verify_file_sha256_matches_model",
                             "test_lean_exit_0"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_pipeline_error_only_is_error(self):
        self.assertEqual(
            classify_result(["pipeline_error"], []),
            ("ERROR", "pipeline_error"))

    def test_axiom_reasons_cover_every_test_decl(self):
        self.assertEqual(set(TEST_AXIOM_REASONS), set(TEST_DECLS))
        for decl, reason in TEST_AXIOM_REASONS.items():
            self.assertTrue(reason.strip(), decl)


class TestClassifySubprocessExit(unittest.TestCase):
    """Cycle 6 (B): negative codes and 137/143 are infra, not FAIL."""

    def test_exit_0_is_pass(self):
        self.assertEqual(classify_subprocess_exit(0), "pass")

    def test_exit_1_is_genuine(self):
        self.assertEqual(classify_subprocess_exit(1), "genuine")

    def test_negative_return_code_is_infra(self):
        # subprocess returns -N when the child dies by signal N.
        self.assertEqual(classify_subprocess_exit(-9), "infra")
        self.assertEqual(classify_subprocess_exit(-15), "infra")

    def test_137_and_143_are_infra(self):
        # 137 = OOM-kill (128+9), 143 = SIGTERM under a supervisor.
        self.assertEqual(classify_subprocess_exit(137), "infra")
        self.assertEqual(classify_subprocess_exit(143), "infra")

    def test_timeout_is_infra(self):
        self.assertEqual(classify_subprocess_exit(1, timed_out=True),
                         "infra")

    def test_none_exit_is_infra(self):
        self.assertEqual(classify_subprocess_exit(None), "infra")


class TestPerDeclMaxAxiomGate(unittest.TestCase):
    """Cycle 8 (d): the Test.lean gate is a per-declaration upper
    bound, not a global subset and not an exact match."""

    def test_current_map_passes_max_gate(self):
        ok, violations = test_axioms_within_max(TEST_EXPECTED_AXIOMS,
                                                TEST_MAX_AXIOMS)
        self.assertTrue(ok)
        self.assertEqual(violations, {})

    def test_future_propext_free_map_passes(self):
        # A future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve must PASS, not fail.
        future = dict(TEST_EXPECTED_AXIOMS)
        future["three_dvd_twelve"] = []
        ok, _ = test_axioms_within_max(future, TEST_MAX_AXIOMS)
        self.assertTrue(ok)

    def test_forbidden_axiom_fails_max_gate(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["three_dvd_twelve"] = ["propext", "sorryAx"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations, {"three_dvd_twelve": ["sorryAx"]})

    def test_classical_axiom_regression_into_rfl_decl_fails(self):
        # The Cycle 6 global subset gate let this pass silently:
        # Classical.choice creeping into two_plus_two (rfl).
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["two_plus_two"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"two_plus_two": ["Classical.choice"]})

    def test_quot_sound_regression_into_add_comm_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["add_comm_example"] = ["Quot.sound"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_propext_regression_into_sum_first_three_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["sum_first_three"] = ["propext"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_exact_match_is_not_a_gate(self):
        # Deliberately: the pipeline no longer contains a
        # test_axioms_match_expected CHECK call (the name still
        # appears once in the module docstring, explaining its
        # removal — that is documentation, not a gate).
        src = Path(vp.__file__).read_text()
        self.assertNotIn('check("test_axioms_match_expected"', src)
        self.assertNotIn("test_axioms_match_expected\", match", src)

    def test_global_subset_gate_is_gone(self):
        # The Cycle 6 function must not exist any more, and must not
        # be called anywhere outside the module docstring (which
        # legitimately names it once, as removed).
        self.assertFalse(hasattr(vp, "test_axioms_within_allowed"))
        src = Path(vp.__file__).read_text()
        doc_end = src.index('"""', src.index('"""') + 3) + 3
        self.assertNotIn("test_axioms_within_allowed", src[doc_end:])


class TestStderrSorryScan(unittest.TestCase):
    """Cycle 8 (b): a sorry that only appears in stderr must be
    caught even when the Lean run did not complete."""

    def test_sorry_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("error: declaration uses 'sorry'\n"),
            "sorry")

    def test_sorry_ax_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("depends on sorryAx\n"), "sorryAx")

    def test_clean_stderr_is_none(self):
        self.assertIsNone(stderr_sorry_match("exit 0\n"))
        self.assertIsNone(stderr_sorry_match(""))
        self.assertIsNone(stderr_sorry_match(None))

    def test_run_captured_keeps_timeout_stderr(self):
        # A sorry printed to stderr before a timeout must survive
        # the timeout: run_captured returns the exception with its
        # stderr, where run() would have raised and lost it.
        proc, _dur, exc = run_captured(
            ["sh", "-c", "echo sorry >&2; sleep 5"], HERE, timeout=1)
        self.assertIsNone(proc)
        self.assertIsNotNone(exc)
        self.assertEqual(stderr_sorry_match(exc.stderr), "sorry")

    def test_run_captured_pass_returns_proc_no_exc(self):
        proc, _dur, exc = run_captured(["true"], HERE, timeout=5)
        self.assertIsNotNone(proc)
        self.assertIsNone(exc)
        self.assertEqual(proc.returncode, 0)


class TestMintDecision(unittest.TestCase):
    """Cycle 6 (B): the mint decision is asserted by code, not prose."""

    def test_fail_on_verified_proof_requires_mint(self):
        d = mint_decision("FAIL", "verification_failure", ["verified"])
        self.assertTrue(d["mint_required"])

    def test_error_never_requires_mint(self):
        d = mint_decision("ERROR", "infrastructure_error", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_pass_never_requires_mint(self):
        d = mint_decision("PASS", "pass", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_fail_with_nothing_verified_requires_no_mint(self):
        # Cycle 8 fix (Gemini Cycle 7): the old second branch
        # returned mint_required True here, contradicting the
        # docstring and the spec — no verified proof means no
        # status transition to mint.
        d = mint_decision("FAIL", "verification_failure", ["failed"])
        self.assertFalse(d["mint_required"])
        self.assertIn("no status transition", d["reason"])


class TestConsecutiveErrors(unittest.TestCase):
    def _write_run(self, d, name, result, sha, timeout=False):
        rec = {"result": result,
               "environment": {"verify_file_sha256": sha},
               "infra_failures": ["verifyclassics_exit_0"] if timeout else [],
               "checks": [{"name": "verifyclassics_exit_0", "ok": False,
                           "detail": "timeout after 900s"}] if timeout else []}
        (Path(d) / name).write_text(json.dumps(rec))

    def test_counts_trailing_errors_on_same_sha(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "PASS", "aaa")
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (2, 2))

    def test_pass_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "PASS", "aaa")
            self.assertEqual(consecutive_error_count(d, "aaa"), (0, 0))

    def test_different_sha_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "bbb", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (1, 1))

    def test_mixed_streak_timeouts_reset_on_non_timeout_error(self):
        # Cycle 8 (b): [timeout, oom, timeout, timeout] (oldest to
        # newest) has trailing timeouts 2, not 3 — the oom ERROR
        # breaks the timeout run even though the ERROR streak is 4.
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=False)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-4.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (4, 2))

    def test_non_timeout_errors_count_toward_error_streak(self):
        # Three consecutive non-timeout ERRORs count as 3 errors
        # with 0 timeouts — the Cycle 8 escalation trigger.
        with tempfile.TemporaryDirectory() as d:
            for i in (1, 2, 3):
                self._write_run(d, f"run-{i}.json", "ERROR", "aaa",
                                timeout=False)
            self.assertEqual(consecutive_error_count(d, "aaa"), (3, 0))


class TestRealSubprocessClassification(unittest.TestCase):
    """Cycle 6 (B): classification proved with real subprocesses,
    not just mocked result strings."""

    def test_sleep_with_short_timeout_raises(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            vp.run(["sleep", "5"], HERE, timeout=1)

    def test_nonexistent_binary_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            vp.run(["mathnet-no-such-binary-xyz"], HERE, timeout=5)

    def test_sigkill_gives_negative_return_code(self):
        proc, _dur = vp.run(["sh", "-c", "kill -9 $$"], HERE, timeout=5)
        self.assertEqual(proc.returncode, -9)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "infra")

    def test_true_exit_0_is_pass(self):
        proc, _dur = vp.run(["true"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode), "pass")

    def test_false_exit_1_is_genuine(self):
        proc, _dur = vp.run(["false"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "genuine")


class TestAtomicWriteAndNoMint(unittest.TestCase):
    """Cycle 6 (B): latest.json is written atomically, and the
    no-mint / no-status-change invariant is asserted by a test."""

    def test_write_record_is_atomic_and_valid(self):
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                record = {"pipeline": "test", "result": "PASS",
                          "result_kind": "pass", "environment": {}}
                out, sha = write_record(record)
                self.assertTrue(out.is_file())
                latest = json.loads((Path(d) / "latest.json").read_text())
                self.assertEqual(latest["result"], "PASS")
                self.assertEqual(latest["run_file"], out.name)
                self.assertEqual(
                    hashlib.sha256(out.read_bytes()).hexdigest(), sha)
                # No temp files left behind.
                self.assertEqual([p.name for p in Path(d).glob(".*.tmp-*")],
                                 [])
            finally:
                vp.RUNS_DIR = old_runs

    def test_write_record_does_not_touch_the_model(self):
        model = HERE.parent / "model" / "mathnet-model-v1.json"
        before = hashlib.sha256(model.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                write_record({"pipeline": "test", "result": "ERROR",
                              "result_kind": "infrastructure_error",
                              "environment": {},
                              "mint_decision": mint_decision(
                                  "ERROR", "infrastructure_error",
                                  ["verified"])})
                latest = json.loads((Path(d) / "latest.json").read_text())
            finally:
                vp.RUNS_DIR = old_runs
        after = hashlib.sha256(model.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        # An ERROR record carries no mint and no status change.
        self.assertFalse(latest["mint_decision"]["mint_required"])
        self.assertNotIn("verification_status", latest)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## PART 8 — lean-test/Test.lean (FULL)

```
-- MATHNET Lean test: core Lean only, no Mathlib
-- Simple well-known elementary results

-- 1. Basic arithmetic
theorem two_plus_two : 2 + 2 = 4 := rfl

-- 2. A small number-theory fact: 3 divides 12
theorem three_dvd_twelve : 3 ∣ 12 := by decide

-- 3. Commutativity instance check
theorem add_comm_example (a b : Nat) : a + b = b + a := Nat.add_comm a b

-- 4. Sum of first n naturals (Gauss), small case
theorem sum_first_three : 1 + 2 + 3 = 6 := rfl

#check two_plus_two
#check three_dvd_twelve
```

---

## PART 9 — lean-test/leantest/Leantest/VerifyClassics.lean (FULL)

```
-- MATHNET Dimension 3 (strong path): Lean verification of four classical theorems
-- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
-- Each `example` below is proved by `exact` applied to the exact Mathlib
-- declaration named in the comment, so the Lean kernel must resolve and
-- type-check that declaration for the file to compile.
-- Boundary (recorded 5 Dec 2026, Gemini cross-check): this run type-checks
-- locally against the Mathlib v4.36.0 pre-built .olean cache (exit 0). It
-- does NOT recompile Mathlib proofs from source. Axiom cleanliness is
-- checked below with `#print axioms` (expected: only the standard axioms
-- propext, Classical.choice, Quot.sound).

-- Narrow imports: only the modules that declare the theorems used
-- (plus their transitive dependencies). `import Mathlib` was tried first
-- but loading the whole library's oleans on this VM was too slow
-- (>14 min, still loading); the verification below is identical in
-- strength — the kernel still checks each `example` against the exact
-- Mathlib declaration named in its comment.
import Mathlib.Data.Nat.PrimeFin
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle

open Finset

/-- 1. Infinitely many primes.
    Mathlib declaration: `Nat.infinite_setOfPred_prime`
    Source: Mathlib/Data/Nat/PrimeFin.lean, line 27 (verified 5 Dec 2026
    against rev fc4f59e; `Nat.infinite_setOf_prime` is a deprecated alias
    of it, line 30, since 2026-07-09.) -/
example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime

/-- 2. Irrationality of √2.
    Mathlib declaration: `irrational_sqrt_two`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 139 (verified
    5 Dec 2026 against rev fc4f59e). -/
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

/-- 3. Gauss sum, 1 + 2 + ... + n = n * (n + 1) / 2, direct form.
    Mathlib declaration: `Finset.sum_range_id`
    Source: Mathlib/Algebra/BigOperators/Intervals.lean, line 185 (verified
    5 Dec 2026 against rev fc4f59e). Applied at (n + 1) this is exactly
    ∑ i ∈ range (n+1), i = (n+1) * n / 2.
    (The doubled form `Finset.sum_range_id_mul_two`, same file line 175,
    states (∑ i ∈ range n, i) * 2 = n * (n - 1); it is NOT the /2 form.) -/
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 :=
  Finset.sum_range_id (n + 1)

/-- 4a. Pythagoras, geometric iff form: for three points in a real
    Euclidean affine space, the squared distance from p₁ to p₃ equals the
    sum of the squared distances p₁–p₂ and p₃–p₂ exactly when the angle
    at p₂ is a right angle (π/2).
    Mathlib declaration:
    `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
    Source: Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean,
    line 326 (verified 5 Dec 2026 against rev fc4f59e). -/
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) :
    dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

/-- 4b. Pythagoras, vector inner-product form (one-way): for orthogonal
    vectors x y, ‖x + y‖² = ‖x‖² + ‖y‖².
    Mathlib declaration: `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean, line 579
    (verified 5 Dec 2026 against rev fc4f59e; doc comment in Mathlib:
    "Pythagorean theorem, vector inner product form.")
    (Note: Mathlib states the hypothesis with the scoped notation `⟪x, y⟫`;
    that notation is scoped to Real/Complex inner-product spaces, so the
    hypothesis is written here as `inner 𝕜 x y = 0`, the same term.) -/
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    (x y : E) (h : inner 𝕜 x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ :=
  norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

-- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
#print axioms Nat.infinite_setOfPred_prime
#print axioms irrational_sqrt_two
#print axioms Finset.sum_range_id
#print axioms EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
#print axioms norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
```

---

## PART 10 — lean-test/runs/latest.json (RAW, the v5 PASS pointer)

```
{
  "pipeline": "MATHNET Cycle 8 \u2014 automated Lean verification (Step 2, v5)",
  "run_started_utc": "2026-12-05T22:33:04.573330+00:00",
  "run_finished_utc": "2026-12-05T22:34:45.228119+00:00",
  "result": "PASS",
  "result_kind": "pass",
  "consecutive_errors": 0,
  "consecutive_timeouts": 0,
  "escalation": null,
  "mint_decision": {
    "mint_required": false,
    "reason": "result PASS (pass) is not a status-changing verification failure; no mint."
  },
  "boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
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
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 97.9,
    "axioms": {
      "Nat.infinite_setOfPred_prime": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "irrational_sqrt_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Finset.sum_range_id": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ]
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.8,
    "stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n",
    "stderr": "",
    "axioms_probe_exit_code": 0,
    "axioms": {
      "three_dvd_twelve": [
        "propext"
      ],
      "two_plus_two": [],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axiom_reasons": {
      "two_plus_two": "rfl on a closed Nat equality \u2014 no axioms.",
      "three_dvd_twelve": "`by decide` on 3 \u2223 12: propext enters via Nat's Decidable instance for (\u2223) (decidable_of_iff), not via of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
      "add_comm_example": "Nat.add_comm is a core-Lean theorem \u2014 no axioms.",
      "sum_first_three": "rfl on a closed Nat equality \u2014 no axioms."
    },
    "axiom_reasons_note": "Documentation only \u2014 the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself.",
    "axiom_max_bounds": {
      "two_plus_two": [],
      "three_dvd_twelve": [
        "propext"
      ],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axioms_probe_stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n'two_plus_two' does not depend on any axioms\n'three_dvd_twelve' depends on axioms: [propext]\n'add_comm_example' does not depend on any axioms\n'sum_first_three' does not depend on any axioms\n",
    "axioms_probe_stderr": ""
  },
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
      "name": "formal_proofs_carry_lean_declarations",
      "ok": true,
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']"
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
      "detail": "exit=0 duration=97.9s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 5 declarations"
    },
    {
      "name": "axioms_Nat.infinite_setOfPred_prime_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_irrational_sqrt_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_Finset.sum_range_id_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=5 expected=5"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.8s"
    },
    {
      "name": "test_axioms_parse",
      "ok": true,
      "detail": "parsed 4 declarations"
    },
    {
      "name": "test_axioms_within_max",
      "ok": true,
      "detail": "axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})"
    }
  ],
  "failures": [],
  "infra_failures": [],
  "run_file": "run-20261205T223445228269Z.json"
}
```

---

## PART 11 — model/build_prototype.py (FULL)

```
#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v10.html (next to this file)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
"""
import datetime
import hashlib
import json
import os
import re
import sys

MODEL = "mathnet-model-v1.json"
TEMPLATE = "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html"
OUT = "generated-prototype-v10.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()

LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    logical = [[a["title"], a["kind"], a["desc"]] for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": t["badges"],
        "badgeLabels": t["badgeLabels"],
        "checkTag": "lean",
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
    }
    return "  " + json.dumps(obj, ensure_ascii=False) + ","


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
proofs_js = "var PROOFS = [\n" + "\n".join(proof_js(t) for t in m["theorems"])[:-1] + "\n];"
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ("c-prime", "primes"): (0.5, -4, -10),
    ("c-div", "primes"): (0.45, -32, -6),
    ("c-div", "sqrt2"): (0.62, 34, -8),
    ("c-contra", "sqrt2"): (0.5, 46, -4),
    ("c-contra", "primes"): (0.40, 0, -14),
    ("c-induct", "sum"): (0.5, 40, -6),
    ("c-right", "pythagoras"): (0.5, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    label = EDGE_LABEL[d["relationship"]]
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    frac, ox, oy = EDGE_POS[(frm, to)]
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
pos_js = "var POS = { " + ", ".join(
    f'{LEGACY[t["id"]]}:{{x:{m["graph_positions"][t["id"]]["x"]},y:{m["graph_positions"][t["id"]]["y"]}}}'
    for t in m["theorems"]) + " };"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Idempotent: the v5 export already carries the model-generated form.
patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")

# ---- 6. LEVELS visit lists: legacy ids -> MN ids (graph uses legacy keys) ----
# LEVELS live in the PROOFS-derived section; visit arrays use legacy ids.
# They are correct as-is (render uses p.id = legacy id). No change needed,
# but assert all four legacy ids still appear in LEVELS.
for legacy in LEGACY.values():
    assert f'"{legacy}"' in html, f"LEVELS missing legacy id {legacy}"

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    <p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, 12 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs. The model is the source of truth; this page is generated from it.</p>",
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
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
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    if _still_verified:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified — "
              "refusing to ship a refuted proof beside a 'verified' "
              "label (spec §3.6/§4.5, Cycle 8 fail-closed build). "
              "Flip the affected proof(s) to failed (mint an MN-VRF) "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, "
                 "12 proof records, 8 dependency edges (1 theorem→theorem), "
                 "5 formal proofs, 6 verification runs. The model is the source "
                 "of truth; this page is generated from it.</p>")
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _footer_note = (" <em>Note: the latest re-run FAILED — the 6 "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification: present” rows record that same "
                        "MN-VRF history.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _footer_note = (" <em>Note: the latest re-run did not pass — the 6 "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the 6 verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}. The per-proof “Formal Lean "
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

open(OUT + ".tmp", "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), "/ 4")
print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
print("  'NQE' mentions:", html.count("NQE"), "| 'Theorem 8.7' mentions:", html.count("Theorem 8.7"))
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True)
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(OUT + ".tmp")
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(OUT + ".tmp", OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
```

---

## PART 12 — model/test_prototype.py (FULL)

```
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
      If the latest run is ERROR, the page must also carry the
      prominent top-of-page banner with the wording "verification
      status unconfirmed" (and must not carry one when the latest run
      is PASS). If the latest run is FAIL, the page must carry the
      banner with the wording "verification FAILED" — and a FAIL
      banner is only lawful when NO formal proof in the model still
      claims verification_status == "verified" (the generator refuses
      a FAIL build otherwise — see build_prototype.py step 12b, Cycle
      8 fail-closed build). The footer qualification note must be
      present iff the latest run is not PASS. If latest.json is
      missing, malformed or SHA-mismatched, R9 FAILS (the generator
      refuses to ship in that case — see build_prototype.py step 12b).
"""
import json
import re
import sys
from pathlib import Path

HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v10.html"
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
    # presence AND wording must match the result (Cycle 8): ERROR
    # -> banner "verification status unconfirmed"; FAIL -> banner
    # "verification FAILED", lawful only when no formal proof still
    # claims verified; PASS -> no banner. The footer qualification
    # note must be present iff the latest run is not PASS. Missing /
    # malformed / SHA-mismatched latest.json FAILS R9 (the generator
    # refuses to ship in that case, so a committed page that fails R9
    # here is stale or hand-edited).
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
            r" — (verification status unconfirmed|verification FAILED)\.",
            html, re.S)
        # Banner group(1) must equal the run result; group(2) must
        # equal run_finished_utc; the wording must match the result.
        expected_wording = {"ERROR": "verification status unconfirmed",
                            "FAIL": "verification FAILED"}.get(run_result)
        # PASS expects no banner at all, so there is no wording to
        # check; ERROR/FAIL require the banner with the exact wording.
        banner_wording_ok = (True if run_result == "PASS" else
                             bool(banner_m) and bool(expected_wording)
                             and banner_m.group(3) == expected_wording)
        # A FAIL banner is only lawful when no formal proof still
        # claims verified (Cycle 8 fail-closed build).
        still_verified = [f["id"] for f in model.get("formal_proofs", [])
                          if f.get("verification_status") == "verified"]
        fail_banner_lawful = run_result != "FAIL" or not still_verified
        banner_ok = ((run_result in ("FAIL", "ERROR")) == bool(banner_m)
                     and banner_wording_ok and fail_banner_lawful)
        # Footer qualification note present iff result != PASS.
        note_m = re.search(
            r"Note: the latest re-run (did not pass|FAILED) —",
            html)
        note_ok = (run_result != "PASS") == bool(note_m)
        if note_m and run_result != "PASS":
            note_ok = note_ok and (
                (run_result == "ERROR"
                 and note_m.group(1) == "did not pass")
                or (run_result == "FAIL"
                    and note_m.group(1) == "FAILED"))
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"with result wording; footer note "
                         f"{'present' if note_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR, wording must match "
                         f"result); banner wording="
                         f"{banner_m.group(3) if banner_m else 'NONE'}; "
                         f"footer note={'present' if note_m else 'absent'} "
                         f"(required iff not PASS); still-verified proofs="
                         f"{still_verified}")
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR with result wording; FAIL banner only when "
          "no proof still claims verified; footer note iff not PASS)",
          r9_ok, r9_detail)
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
```

---

## PART 13 — model/check_committed_html.py (FULL)

```
#!/usr/bin/env python3
"""MATHNET committed-HTML freshness check (Cycle 6, MN-BL-13 precursor;
Cycle 8: default output is v10, and the banner wording rule is now
per-result — R9 in test_prototype.py).

Checks that the COMMITTED generated prototype HTML on disk is fresh:
its footer latest-Lean-run line matches lean-test/runs/latest.json
exactly (result + run file + run_finished_utc + SHA prefix, banner
iff FAIL/ERROR with the result wording — R9 in test_prototype.py)
and the whole generated suite passes on it.

  python3 check_committed_html.py [generated-prototype-v10.html]

Exit 0 only if fresh; exit 1 otherwise, with the failing check
named. Pre-commit / CI-ready: a hook or workflow can run this
script before a commit or push. CI itself does NOT exist yet —
that is backlog item MN-BL-13, and this script does not claim it.

No model file, prototype HTML or GitHub state is changed by this
script — it only reads them and runs test_prototype.py.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v10.html"

html_path = HERE / HTML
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
```

---

## PART 14 — model/generated-prototype-v10.html (FULL)

```
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<link rel="icon" href="data:," />
<title>MATHNET — Mathematical Intelligence Network</title>
<style>
  :root{
    --bg:#050708; --bg2:#090d0f; --panel:#0c1214; --panel2:#10181b;
    --line:#26333a; --line-soft:#1a2429;
    --ink:#e9f1f2; --ink-dim:#a9bcc0; --ink-faint:#71868c;
    --silver:#c7d3d6; --cyan:#38e1e8; --teal:#2dd4bf; --cyan-dim:#155e63;
    --amber:#e8c476; --red:#e88a8a; --green:#7fe0b2;
    --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
    --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
  button,[role="button"],select,input{font-family:inherit}
  button{min-height:2.5rem;cursor:pointer}
  a{color:var(--cyan)}
  ::selection{background:var(--cyan-dim);color:#fff}

  .wrap{max-width:1180px;margin:0 auto;padding:0 20px 72px}

  /* ---------- Header ---------- */
  header.top{border-bottom:1px solid var(--line-soft);background:radial-gradient(900px 300px at 20% -80px,rgba(56,225,232,.08),transparent 60%),var(--bg)}
  .top-inner{max-width:1180px;margin:0 auto;padding:34px 20px 22px}
  .wordmark{font-family:var(--mono);letter-spacing:.42em;font-size:.78rem;color:var(--teal);text-transform:uppercase;margin:0 0 10px}
  h1.title{font-family:var(--serif);font-weight:500;font-size:clamp(2rem,5.2vw,3.4rem);line-height:1.05;margin:0;letter-spacing:.01em}
  h1.title .net{color:var(--cyan)}
  .tagline{color:var(--ink-dim);max-width:640px;margin:12px 0 0;font-size:1.02rem}
  .scope-strip{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
  .scope-strip span{font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:7px 12px;color:var(--silver);background:rgba(255,255,255,.02)}
  .scope-strip span b{color:var(--cyan);font-weight:600}
  .scope-strip span.warn b{color:var(--amber)}

  /* ---------- Nav ---------- */
  nav.tabs{position:sticky;top:0;z-index:40;background:rgba(5,7,8,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line-soft)}
  .tabs-inner{max-width:1180px;margin:0 auto;padding:8px 20px;display:flex;gap:6px;flex-wrap:wrap}
  .tab{appearance:none;background:transparent;border:1px solid transparent;color:var(--ink-dim);border-radius:8px;padding:9px 14px;font-size:.92rem;min-height:2.5rem}
  .tab:hover{color:var(--ink)}
  .tab[aria-selected="true"]{color:var(--cyan);border-color:var(--cyan-dim);background:rgba(56,225,232,.06)}

  main{padding-top:26px}
  .view{display:none}
  .view.active{display:block}

  h2.section{font-family:var(--serif);font-weight:500;font-size:1.65rem;margin:0 0 6px}
  .section-sub{color:var(--ink-dim);margin:0 0 20px;max-width:720px}
  h3.block{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--teal);margin:30px 0 12px}

  /* ---------- Graph ---------- */
  .graph-shell{display:grid;grid-template-columns:1fr 320px;gap:16px;align-items:stretch}
  @media (max-width:860px){.graph-shell{grid-template-columns:1fr}}
  .graph-box{background:#020304;border:1px solid var(--line);border-radius:14px;overflow:hidden;position:relative}
  .graph-toolbar{display:flex;flex-wrap:wrap;gap:8px;padding:10px;border-bottom:1px solid var(--line-soft);background:var(--bg2)}
  .graph-toolbar select,.graph-toolbar button{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.88rem;min-height:2.5rem}
  .graph-toolbar button:hover{border-color:var(--cyan-dim);color:var(--cyan)}
  .graph-stage{position:relative;height:520px;overflow:hidden;background:radial-gradient(700px 380px at 55% 40%,rgba(45,212,191,.05),transparent 65%),#020304;touch-action:none;cursor:grab}
  .graph-stage:active{cursor:grabbing}
  .graph-stage svg{width:100%;height:100%;display:block}
  .edge{stroke:#8fa6ad;stroke-width:1;opacity:.55}
  .edge-label{font-family:var(--mono);font-size:10.5px;fill:#9db8bf;letter-spacing:.04em;paint-order:stroke;stroke:#020304;stroke-width:4px;stroke-linejoin:round}
  .node{cursor:pointer}
  .node circle.core{fill:#0a1416;stroke:var(--silver);stroke-width:1.4}
  .node.theorem circle.core{stroke:var(--cyan);fill:#062a2e}
  .node.ainode circle.core{stroke:var(--amber);fill:#2e2406}
  .node.ainode .halo{stroke:rgba(232,196,118,.4)}
  .node.ainode .sub{fill:var(--amber)}
  .node text{fill:var(--ink);font-size:12.5px;font-family:var(--sans)}
  .node .sub{fill:var(--ink-faint);font-size:10px;font-family:var(--mono)}
  .node .halo{fill:none;stroke:rgba(56,225,232,.35);stroke-width:1}
  .node.dim{opacity:.18}
  .edge.dim{opacity:.06}
  .node.selected circle.core{stroke:#fff;stroke-width:2.2}
  .graph-legend{display:flex;flex-wrap:wrap;gap:14px;padding:10px 12px;border-top:1px solid var(--line-soft);font-size:.8rem;color:var(--ink-dim);background:var(--bg2)}
  .graph-legend i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:0}
  .side-panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px;display:flex;flex-direction:column}
  .side-panel h3{font-family:var(--serif);font-weight:500;font-size:1.25rem;margin:0 0 4px;line-height:1.25}
  .side-panel .field{color:var(--ink-faint);font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase}
  .side-panel p{color:var(--ink-dim);font-size:.94rem}
  .side-panel .stmt{font-family:var(--serif);font-style:italic;color:var(--ink);font-size:1.02rem;border-left:2px solid var(--cyan-dim);padding-left:12px;margin:12px 0}
  .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:rgba(56,225,232,.08);color:var(--cyan);border:1px solid var(--cyan-dim);border-radius:9px;padding:10px 16px;font-size:.92rem;text-decoration:none;min-height:2.5rem}
  .btn:hover{background:rgba(56,225,232,.14)}
  .btn.ghost{background:transparent;color:var(--ink-dim);border-color:var(--line)}
  .btn.ghost:hover{color:var(--ink)}
  .side-panel .spacer{flex:1}

  /* ---------- Badges & evidence ---------- */
  .badges{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
  .badge{font-family:var(--mono);font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;padding:5px 9px;border-radius:999px;border:1px solid var(--line);color:var(--silver)}
  .badge.human{border-color:#3d545e;color:#cfe0e4}
  .badge.machine{border-color:var(--cyan-dim);color:var(--cyan)}
  .badge.ai{border-color:#5c4d21;color:var(--amber)}
  .badge.pending{border-color:#5e3d3d;color:var(--red)}
  .badge.repro{border-color:#2c5c43;color:var(--green)}

  table.evidence{width:100%;border-collapse:collapse;font-size:.93rem}
  table.evidence th,table.evidence td{border-bottom:1px solid var(--line-soft);padding:11px 10px;text-align:left;vertical-align:top}
  table.evidence th{font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-faint);font-weight:500}
  table.evidence td.dim-name{width:34%;color:var(--ink);font-weight:600}
  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}
  .status{display:inline-block;font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:6px;white-space:nowrap}
  .status.present{background:rgba(127,224,178,.1);color:var(--green);border:1px solid #2c5c43}
  .status.absent{background:rgba(232,138,138,.08);color:var(--red);border:1px solid #5e3d3d}
  .status.unknown{background:rgba(232,196,118,.08);color:var(--amber);border:1px solid #5c4d21}
  @media (max-width:640px){
    table.evidence,table.evidence tbody,table.evidence tr,table.evidence td{display:block;width:100%}
    table.evidence thead{display:none}
    table.evidence tr{border:1px solid var(--line-soft);border-radius:10px;margin-bottom:10px;padding:6px 4px;background:var(--panel)}
    table.evidence td{border-bottom:none;padding:6px 12px}
    table.evidence td.dim-name{width:100%}
  }

  /* ---------- Cards / explore ---------- */
  .search-row{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
  .search-row input[type="search"]{flex:1;min-width:220px;background:var(--panel);border:1px solid var(--line);border-radius:10px;color:var(--ink);padding:12px 14px;font-size:1rem;min-height:2.75rem}
  .search-row input[type="search"]:focus{outline:2px solid var(--cyan-dim);outline-offset:1px}
  .search-row select{background:var(--panel);border:1px solid var(--line);border-radius:10px;color:var(--ink);padding:10px 12px;min-height:2.75rem}
  .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;display:flex;flex-direction:column;gap:8px}
  .card:hover{border-color:#33505a}
  .card .field{font-family:var(--mono);font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)}
  .card h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:0;line-height:1.25}
  .card .stmt{font-family:var(--serif);font-style:italic;color:var(--silver);margin:0}
  .card p.plain{color:var(--ink-dim);font-size:.93rem;margin:0}
  .card .meta{font-family:var(--mono);font-size:.76rem;color:var(--ink-faint)}
  .card .spacer{flex:1}
  .empty-note{border:1px dashed var(--line);border-radius:12px;padding:22px;color:var(--ink-dim);text-align:center}

  /* ---------- Proof detail ---------- */
  .back-link{display:inline-flex;align-items:center;gap:8px;background:none;border:none;color:var(--cyan);font-size:.95rem;padding:8px 4px;min-height:2.5rem}
  .detail-head{border-bottom:1px solid var(--line-soft);padding-bottom:18px}
  .detail-head h2{font-family:var(--serif);font-weight:500;font-size:clamp(1.7rem,4vw,2.5rem);margin:4px 0 8px;line-height:1.15}
  .formal{font-family:var(--serif);font-size:1.2rem;font-style:italic;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
  .formal .flabel{font-family:var(--mono);font-style:normal;font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal);display:block;margin-bottom:8px}
  .grid-2{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  @media (max-width:760px){.grid-2{grid-template-columns:1fr}}
  .prose{color:var(--ink-dim)}
  .prose strong{color:var(--ink)}
  .proof-steps{counter-reset:step;list-style:none;padding:0;margin:0}
  .proof-steps li{position:relative;padding:12px 0 12px 46px;border-bottom:1px solid var(--line-soft);color:var(--ink-dim)}
  .proof-steps li::before{counter-increment:step;content:counter(step);position:absolute;left:0;top:10px;width:30px;height:30px;border-radius:50%;border:1px solid var(--cyan-dim);color:var(--cyan);font-family:var(--mono);font-size:.82rem;display:flex;align-items:center;justify-content:center}
  .proof-steps li strong{color:var(--ink)}
  .math{font-family:var(--serif);font-style:italic;color:var(--ink)}
  .kv{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;font-size:.93rem}
  .kv dt{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);padding-top:3px}
  .kv dd{margin:0;color:var(--ink-dim)}
  .kv dd strong{color:var(--ink)}

  /* ---------- Ancestry timelines ---------- */
  .ancestry-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  @media (max-width:760px){.ancestry-grid{grid-template-columns:1fr}}
  .timeline{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--panel)}
  .timeline h4{margin:0 0 4px;font-family:var(--serif);font-weight:500;font-size:1.12rem}
  .timeline .t-sub{color:var(--ink-faint);font-size:.85rem;margin:0 0 14px}
  .tl-list{list-style:none;margin:0;padding:0;position:relative}
  .tl-list::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:1px;background:linear-gradient(var(--cyan-dim),var(--line))}
  .tl-list li{position:relative;padding:0 0 16px 32px}
  .tl-list li:last-child{padding-bottom:2px}
  .tl-list li::before{content:"";position:absolute;left:3px;top:5px;width:11px;height:11px;border-radius:50%;background:var(--bg);border:2px solid var(--cyan)}
  .tl-list li.concept::before{border-color:var(--silver)}
  .tl-list .tl-title{color:var(--ink);font-weight:600;font-size:.95rem}
  .tl-list .tl-when{font-family:var(--mono);font-size:.74rem;color:var(--teal);letter-spacing:.05em}
  .tl-list .tl-desc{color:var(--ink-dim);font-size:.9rem;margin-top:2px}
  .callout{border:1px solid #5c4d21;background:rgba(232,196,118,.05);border-radius:12px;padding:16px 18px;color:var(--ink-dim);font-size:.94rem}
  .callout strong{color:var(--amber)}
  .excluded{border:1px solid #5e3d3d;background:rgba(232,138,138,.04);border-radius:12px;padding:16px 18px;color:var(--ink-dim);font-size:.94rem;margin-top:22px}
  .excluded strong{color:var(--red)}
  .alt-card{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--panel);margin-bottom:14px}
  .alt-card h4{font-family:var(--serif);font-weight:500;font-size:1.15rem;margin:0 0 6px}
  .alt-card p{color:var(--ink-dim);margin:0 0 10px;font-size:.94rem}
  .alt-card .mini-tl{font-family:var(--mono);font-size:.8rem;color:var(--silver);background:var(--bg2);border:1px solid var(--line-soft);border-radius:8px;padding:10px 12px;line-height:1.9;white-space:normal;overflow-wrap:anywhere}

  /* ---------- Journey ---------- */
  .level{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:22px;margin-bottom:16px}
  .level-head{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap}
  .level-num{font-family:var(--mono);color:var(--cyan);font-size:.8rem;letter-spacing:.2em;text-transform:uppercase}
  .level h3{font-family:var(--serif);font-weight:500;font-size:1.45rem;margin:0}
  .level p.lede{color:var(--ink-dim);max-width:700px}
  .scaffold{list-style:none;padding:0;margin:14px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px}
  .scaffold li{border:1px solid var(--line-soft);border-radius:10px;padding:12px;background:var(--bg2);font-size:.88rem;color:var(--ink-dim)}
  .scaffold li b{display:block;color:var(--ink);font-family:var(--mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:5px;font-weight:500}
  .scaffold li.done{border-color:#2c5c43}
  .scaffold li.done b{color:var(--green)}
  .level .visit{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}

  /* ---------- Lean centre ---------- */
  .term{background:#020304;border:1px solid var(--line);border-radius:12px;overflow:hidden}
  .term-head{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-bottom:1px solid var(--line-soft);background:var(--bg2);font-family:var(--mono);font-size:.78rem;color:var(--ink-faint);flex-wrap:wrap;gap:8px}
  .term-head .ok{color:var(--green)}
  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}
  .term pre .cm{color:#5f7a80}
  .term pre .kw{color:var(--cyan)}
  .term pre .good{color:var(--green)}
  .versions{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-bottom:16px}
  .ver-box{border:1px solid var(--line);border-radius:10px;padding:14px;background:var(--panel)}
  .ver-box .vn{font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-faint)}
  .ver-box .vv{font-family:var(--mono);font-size:1.15rem;color:var(--ink);margin-top:4px}
  .check-list{list-style:none;padding:0;margin:0}
  .check-list li{padding:10px 0;border-bottom:1px solid var(--line-soft);color:var(--ink-dim);display:flex;gap:12px;align-items:baseline}
  .check-list .tick{color:var(--green);font-family:var(--mono)}
  .check-list code{font-family:var(--mono);color:var(--ink);font-size:.88rem}

  footer{border-top:1px solid var(--line-soft);margin-top:56px;padding-top:22px;color:var(--ink-faint);font-size:.88rem;max-width:760px}
  footer strong{color:var(--ink-dim)}
  .hidden{display:none !important}
</style>
</head>
<body>

<header class="top">
  <div class="top-inner">
    <p class="wordmark">Mathnet · Stage 2 Working Prototype</p>
    <h1 class="title">The Mathematical <span class="net">Intelligence Network</span></h1>
    <p class="tagline">A living map of <strong>proven</strong> mathematics. Four records here are established results with traceable proofs. No conjectures. No open problems. Nothing dressed up as proved when it isn't.</p>
    <div class="scope-strip" aria-label="Collection scope">
      <span><b>4</b>&nbsp; established proven results</span>
      <span><b>0</b>&nbsp; conjectures</span>
      <span><b>0</b>&nbsp; open problems</span>
      <span><b>5</b>&nbsp; evidence checks per proof</span>
      <span class="warn"><b>Proposed frameworks stay proposed</b></span>
    </div>
  </div>
</header>

<nav class="tabs" aria-label="Main">
  <div class="tabs-inner" role="tablist">
    <button class="tab" role="tab" aria-selected="true" data-view="universe">Mathematical Universe</button>
    <button class="tab" role="tab" aria-selected="false" data-view="explore">Explore Proofs</button>
    <button class="tab" role="tab" aria-selected="false" data-view="journey">Proof Journey · Levels 1–3</button>
    <button class="tab" role="tab" aria-selected="false" data-view="lean">Lean Verification Centre</button>
  </div>
</nav>

<div class="wrap">
<main>

  <!-- ============ UNIVERSE / GRAPH ============ -->
  <section class="view active" id="view-universe" aria-label="Mathematical Universe">
    <h2 class="section">Mathematical Universe</h2>
    <p class="section-sub">Each glowing cyan node is an established proven result. The smaller silver nodes are the ideas each result rests on. Every line is labelled with what the connection actually means — nothing here is decorative. Drag to move around, use the buttons to zoom, and tap a node to inspect it.</p>

    <div class="graph-shell">
      <div class="graph-box">
        <div class="graph-toolbar">
          <select id="filter-field" aria-label="Filter by area of maths">
            <option value="all">All areas</option>
            <option value="Number theory">Number theory</option>
            <option value="Geometry">Geometry</option>
            <option value="Algebra &amp; series">Algebra &amp; series</option>
          </select>
          <select id="filter-check" aria-label="Filter by how it was checked">
            <option value="all">Any checking status</option>
            <option value="lean">Has a Lean formalisation</option>
          </select>
          <button id="zoom-in" aria-label="Zoom in">+ Zoom</button>
          <button id="zoom-out" aria-label="Zoom out">− Zoom</button>
          <button id="zoom-reset">Reset view</button>
        </div>
        <div class="graph-stage" id="graph-stage">
          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>
        </div>
        <div class="graph-legend">
          <span><i style="background:var(--cyan)"></i>Established proven result</span>
          <span><i style="background:var(--silver)"></i>Supporting idea / definition</span>
          <span>Line label = the real relationship</span>
        </div>
      </div>

      <aside class="side-panel" id="node-panel" aria-live="polite">
        <p class="field" id="np-field">Select a node</p>
        <h3 id="np-title">Tap any glowing node</h3>
        <p class="stmt hidden" id="np-stmt"></p>
        <p id="np-plain">The panel will show what the result says in plain English, how strongly it has been checked, and a link through to its full proof page — statement, proof, evidence record and ancestry timeline.</p>
        <div class="badges" id="np-badges"></div>
        <div class="spacer"></div>
        <button class="btn hidden" id="np-open">Open full proof page →</button>
      </aside>
    </div>

    <h3 class="block">How to read the checking labels</h3>
    <div class="grid-2">
      <div class="prose">
        <p><strong>Proved is not one single thing.</strong> A result can be written down in a famous old book, printed in a checked journal, translated into a computer proof language like Lean, re-done independently by other people, or checked by an AI. Those are <strong>five different kinds of evidence</strong>, and MATHNET never merges them into one vague green tick. Every proof page scores all five separately: <strong>present</strong>, <strong>absent</strong>, or <strong>unknown</strong>.</p>
      </div>
      <div class="prose">
        <p><strong>AI help comes in three different kinds too.</strong> An AI can <strong>discover</strong> something genuinely new, <strong>formalise</strong> an existing proof by translating it into a formal language, or <strong>verify</strong> a result by checking it independently. Formalising an old theorem is useful work — but it is <em>not</em> discovering a new one, and MATHNET never presents it that way.</p>
      </div>
    </div>
  </section>

  <!-- ============ EXPLORE ============ -->
  <section class="view" id="view-explore" aria-label="Explore proofs">
    <h2 class="section">Explore Proofs</h2>
    <p class="section-sub">The whole collection — small on purpose. Four records: four established proven results, each traceable to a real source. If a date or an author can't be traced, the record says <em>unknown</em> rather than guessing.</p>
    <div class="search-row">
      <input type="search" id="search-input" placeholder="Search by title, topic or idea — try “primes”, “triangle”, “induction”…" aria-label="Search proofs" />
      <select id="search-field" aria-label="Filter by area">
        <option value="all">All areas</option>
        <option value="Number theory">Number theory</option>
        <option value="Geometry">Geometry</option>
        <option value="Algebra &amp; series">Algebra &amp; series</option>
      </select>
    </div>
    <div class="cards" id="cards"></div>
    <div class="empty-note hidden" id="cards-empty">No proven record matches that search. MATHNET only lists results with traceable proofs, so an empty result is an honest answer — try a different word.</div>
  </section>

  <!-- ============ DETAIL ============ -->
  <section class="view" id="view-detail" aria-label="Proof detail"></section>

  <!-- ============ JOURNEY ============ -->
  <section class="view" id="view-journey" aria-label="Proof Journey">
    <h2 class="section">Proof Journey — Levels 1 to 3</h2>
    <p class="section-sub">Maths maturity isn't one score. It's a set of skills that grow in stages: reading a statement carefully, working from definitions, then using the classic techniques — contradiction and induction. Each level below uses real proofs from this collection, and the support is gradually taken away: full explanation first, then a guided proof, then gaps for you to fill, then the proof on your own.</p>
    <div id="levels"></div>
  </section>

  <!-- ============ LEAN ============ -->
  <section class="view" id="view-lean" aria-label="Lean Verification Centre">
    <h2 class="section">Lean Verification Centre</h2>
    <p class="section-sub">Lean is a computer language where a proof isn't believed until the machine has checked every step. Below are two real recorded runs — small, honest, and exactly as recorded. First, a core-Lean demonstration that proves simple facts. Second, a local replay that type-checks the four classical theorems against the Mathlib library.</p>

    <div class="versions">
      <div class="ver-box"><div class="vn">Lean</div><div class="vv">4.36.0</div></div>
      <div class="ver-box"><div class="vn">Mathlib</div><div class="vv">v4.36.0 · rev fc4f59e…</div></div>
      <div class="ver-box"><div class="vn">Lake (build tool)</div><div class="vv">5.0.0</div></div>
      <div class="ver-box"><div class="vn">elan (installer)</div><div class="vv">4.4.0</div></div>
      <div class="ver-box"><div class="vn">Run date</div><div class="vv">5 Dec 2026 · two runs</div></div>
      <div class="ver-box"><div class="vn">Exit code</div><div class="vv" style="color:var(--green)">0 — success</div></div>
    </div>

    <h3 class="block">What the run checked</h3>
    <ul class="check-list">
      <li><span class="tick">✓</span><span><code>2 + 2 = 4</code> — proved by <code>rfl</code>, meaning “both sides work out to the same thing, so they're equal by definition.”</span></li>
      <li><span class="tick">✓</span><span><code>3 ∣ 12</code> — “3 divides 12”, proved by <code>decide</code>, meaning Lean worked it out directly and confirmed it.</span></li>
      <li><span class="tick">✓</span><span><code>a + b = b + a</code> — adding in either order gives the same answer, for any natural numbers a and b.</span></li>
      <li><span class="tick">✓</span><span><code>1 + 2 + 3 = 6</code> — a small sum, checked exactly.</span></li>
    </ul>

    <h3 class="block">Test.lean — the file as run</h3>
    <div class="term">
      <div class="term-head"><span>Test.lean · source file</span></div>
      <pre>theorem two_plus_two : 2 + 2 = 4 := rfl
theorem three_dvd_twelve : 3 ∣ 12 := by decide
theorem add_comm_example (a b : Nat) : a + b = b + a := Nat.add_comm a b
theorem sum_first_three : 1 + 2 + 3 = 6 := rfl
#check two_plus_two
#check three_dvd_twelve</pre>
    </div>

    <h3 class="block">Terminal transcript — the run</h3>
    <div class="term">
      <div class="term-head"><span>Recorded 5 Dec 2026, 16:35:58 UTC · lean run · exit code 0</span></div>
      <pre>$ lean Test.lean; echo "EXIT CODE: $?"
two_plus_two : 2 + 2 = 4
three_dvd_twelve : 3 ∣ 12
EXIT CODE: 0</pre>
    </div>

    <h3 class="block">Mathlib replay — VerifyClassics.lean</h3>
    <div class="prose" style="max-width:760px">
      <p>Two different facts, kept apart. First, the upstream formalisation: each of the four results exists as a formalised theorem in Mathlib, Lean's shared library — that is Mathlib's own work, done by its authors, not by MATHNET. Second, the local MATHNET replay: on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked locally against the Mathlib v4.36.0 pre-built library (revision fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed with exit code 0. The replay did not recompile Mathlib's proofs from source — it checked MATHNET's file against the pre-built library cache.</p>
    </div>

    <h3 class="block">VerifyClassics.lean — the five checks</h3>
    <div class="term">
      <div class="term-head"><span>VerifyClassics.lean — the five checks</span></div>
      <pre>example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime
example : Irrational (Real.sqrt 2) := irrational_sqrt_two
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 := Finset.sum_range_id (n + 1)
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) : dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 := EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E] (x y : E) (h : inner 𝕜 x y = 0) : ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h</pre>
    </div>

    <h3 class="block">Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, exit code 0</h3>
    <div class="term">
      <div class="term-head"><span>Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, exit code 0</span></div>
      <pre>'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]</pre>
    </div>

    <div class="prose" style="max-width:760px">
      <p>What this means, plainly: the four theorems were type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure; upstream proofs not recompiled from source. No declaration used a hidden axiom — none depends on sorryAx or any custom axiom.</p>
    </div>

    <h3 class="block">What a Lean tick does — and doesn't — mean</h3>
    <div class="prose" style="max-width:760px">
      <p>A successful Lean check means the <strong>exact statement as typed into Lean</strong> follows from the stated definitions and assumptions, with every step machine-checked. It does <strong>not</strong> by itself prove that the typed statement perfectly matches the everyday wording, and it is <strong>not</strong> the same as human peer review. That's why MATHNET keeps “formal Lean verification” as its own separate evidence dimension on every page, instead of letting it stand in for all the others.</p>
    </div>
  </section>

  <footer>
    <p><strong>Credibility first.</strong> MATHNET's collection is deliberately small: four established proven results, whose statements, sources and checking status can be traced. Unknown dates and authors are shown as unknown. Proposed frameworks that have not been proved are not in the collection at all.</p>
    <p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>
    <p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, 12 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs. The model is the source of truth; this page is generated from it.</p>
    <p>Latest Lean verification re-run: <strong>PASS</strong> — run-20261205T223445228269Z.json (5 Dec 2026, 22:34 UTC; run_finished_utc 2026-12-05T22:34:45.228119+00:00; verify_file_sha256 ad407d7b1531…). Routine re-runs are logged in <code>lean-test/runs/</code>; formal MN-VRF records are minted only for material events (spec §3.6).</p>
  </footer>
</main>
</div>

<script>
/* ================= DATA — real, traceable records only ================= */
var PROOFS = [
  {"id": "primes", "mnId": "MN-THM-000001", "title": "Infinitude of Primes", "field": "Number theory", "level": 2, "statement": "Prime numbers are more than any assigned multitude of prime numbers. In modern words: there is no largest prime — the primes never run out.", "plain": "However many primes you list, there is always another one you missed. The list of primes goes on forever.", "technique": "construction", "source": "Euclid, Elements, Book IX, Proposition 20", "author": "Euclid", "when": "c. 300 BCE", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Euclid's Elements, Book IX, Proposition 20 — one of the most reprinted and studied proofs in history."], ["Peer-reviewed publication", "absent", "Predates the modern journal system by about 2,000 years, so there is no journal peer review to point to. Its standing comes from the literature itself, not from a modern review process."], ["Formal Lean verification", "present", "Formalised in Mathlib as Nat.infinite_setOfPred_prime (Mathlib/Data/Nat/PrimeFin.lean:27). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."], ["Independent reproduction", "present", "Re-proved and re-taught continuously for over two thousand years, in countless textbooks and courses. Independent routes on record: Euler's analytic proof (MN-PRF-000002) and Fürstenberg's topological proof (MN-PRF-000003)."], ["AI contribution", "absent", "None in the original discovery — this is a human proof from around 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."]], "logical": [["Definition — prime number", "concept", "A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."], ["Definition — divisibility", "concept", "What it means for one number to divide another exactly, with nothing left over."], ["Fact — every number > 1 has a prime divisor", "concept", "Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."], ["Construction — multiply the list and add 1", "concept", "Builds the number N that no listed prime can divide."], ["Theorem — Infinitude of Primes", "theorem", "The conclusion: no finite list of primes is complete."]], "historical": [["c. 300 BCE", "Euclid, Elements Book IX, Proposition 20", "The earliest surviving traceable proof, written in Alexandria."], ["1737", "Euler's analytic proof", "Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."], ["1955", "Fürstenberg's topological proof", "A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."]], "alternatives": [{"name": "Euler's analytic proof (1737)", "desc": "Euler considered the sum 1/p over all primes. If there were only finitely many primes, that sum would settle to a finite value; Euler showed it grows without bound, so the primes cannot be finite in number. A genuinely different route — analysis instead of construction.", "ancestry": "Definition of prime → Harmonic series behaviour → Product formula for the zeta function → Divergence of Σ 1/p → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: unknown; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "Fürstenberg's topological proof (1955)", "desc": "Define a topology on the integers using arithmetic progressions as a basis. Every non-empty open set is infinite, and every arithmetic progression is both open and closed. The integers other than ±1 are the union of the sets of multiples of each prime; if there were only finitely many primes that union would be a finite union of closed sets, hence closed — but its complement {−1, +1} is finite and non-empty, so it cannot be closed. Contradiction: there are infinitely many primes.", "ancestry": "Definition of prime → Evenly spaced integer topology → Open and closed arithmetic progressions → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: present; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "Modern contradiction telling", "desc": "The version most textbooks teach today: suppose there are only finitely many primes, build N = (product of all of them) + 1, and derive a contradiction. Same heart as Euclid's construction, re-dressed as a proof by contradiction.", "ancestry": "Definition of prime → Assumption of a complete finite list → Construction of N → Contradiction → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Start with any finite list of primes</strong> — say <span class='math'>p₁, p₂, …, pₙ</span>. The claim is that this list can never be complete.", "<strong>Multiply them all together and add 1:</strong> <span class='math'>N = p₁·p₂·…·pₙ + 1</span>.", "<strong>N is bigger than 1</strong>, so N has at least one prime divisor — call it <span class='math'>q</span>. (Every whole number bigger than 1 is either prime itself or built from primes.)", "<strong>q cannot be on the list.</strong> Every listed prime divides the product exactly, so if q were listed it would divide both the product and N — and so it would divide their difference, which is 1. No prime divides 1.", "<strong>So q is a prime that was not on the list.</strong> Any finite list misses at least one prime, therefore there are infinitely many primes. ∎"], "mistakes": "A common slip is claiming N itself must be prime. It doesn't — N might be a product of new primes. The proof only needs N to have a prime divisor that isn't on the list.", "aiDetail": {"discovery": "Absent — human discovery, c. 300 BCE.", "formalisation": "Machine formalisation of this classic exists in the Lean/Mathlib ecosystem; that is translation of an existing proof, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "sqrt2", "mnId": "MN-THM-000002", "title": "Irrationality of √2", "field": "Number theory", "level": 3, "statement": "√2 is irrational: there are no whole numbers p and q with √2 = p/q. The diagonal of a unit square cannot be measured exactly as a ratio of whole numbers.", "plain": "No fraction — however clever — is exactly equal to the square root of 2. You can get fractions that come closer and closer, but never one that lands exactly on it.", "technique": "contradiction", "source": "Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)", "author": "Unknown", "when": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Preserved as a later interpolation in the Euclidean tradition (Elements, Book X, Appendix 27); earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE); in every standard number theory text since."], ["Peer-reviewed publication", "absent", "Ancient result; it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."], ["Formal Lean verification", "present", "Formalised in Mathlib as irrational_sqrt_two (Mathlib/NumberTheory/Real/Irrational.lean:139). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Reproduced in textbooks and courses worldwide for centuries; one of the most re-taught proofs in mathematics. An independent route (unique factorisation) is on record as MN-PRF-000006."], ["AI contribution", "absent", "None in the discovery. The author is unknown and the attribution to the Pythagoreans is traditional, not a documented byline — this record shows the author as unknown rather than guessing."]], "logical": [["Definition — rational number", "concept", "A number that can be written as p/q with p, q whole numbers and q ≠ 0."], ["Definition — lowest terms", "concept", "A fraction with no common factor left to cancel."], ["Lemma — if p² is even, p is even", "concept", "A parity fact proved from the definitions of even and odd."], ["Method — proof by contradiction", "concept", "Assume the claim is false and show the assumption destroys itself."], ["Theorem — √2 is irrational", "theorem", "The conclusion: no fraction equals √2."]], "historical": [["Unknown date", "Attribution to the Pythagoreans", "Tradition credits the Pythagorean school, but no surviving document names the individual discoverer. Shown as unknown — not guessed."], ["c. 300 BCE", "Euclidean tradition, Elements Book X", "The proof survives through the Elements tradition; the version in some editions appears as Proposition 117, whose authenticity scholars have debated — the record keeps that uncertainty visible."], ["Modern era", "Standard textbook proof", "The contradiction-and-parity proof above becomes the canonical classroom version."]], "alternatives": [{"name": "Proof using unique prime factorisation", "desc": "Write p² = 2q² and count how many times the prime 2 appears on each side. On the left it appears an even number of times (everything is squared), on the right an odd number of times. A number can't have both counts, so the equation is impossible. This route leans on the fundamental theorem of arithmetic — a heavier tool that was only proved much later, which is why its logical ancestry is longer even though the idea is quick.", "ancestry": "Definition of prime → Fundamental theorem of arithmetic (unique factorisation) → Count the factor 2 in p² = 2q² → Contradiction → Theorem — √2 is irrational", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Suppose the opposite:</strong> that <span class='math'>√2 = p/q</span> for whole numbers p and q, written in lowest terms — the fraction fully cancelled down, so p and q share no common factor.", "<strong>Square both sides:</strong> <span class='math'>p² = 2q²</span>. So p² is even, which forces <span class='math'>p itself to be even</span> — write p = 2r.", "<strong>Substitute back:</strong> <span class='math'>(2r)² = 2q²</span>, so <span class='math'>q² = 2r²</span>. By the same argument, <span class='math'>q is even too</span>.", "<strong>Contradiction:</strong> p and q are both even, so the fraction was never in lowest terms — it could have been cancelled by 2. That clashes with how we chose it.", "<strong>So the supposition was impossible.</strong> No such fraction exists, and √2 is irrational. ∎"], "mistakes": "The proof collapses without the “lowest terms” starting point — the contradiction comes precisely from the fraction being both fully reduced and reducible by 2. Forgetting that step is the most common error.", "aiDetail": {"discovery": "Absent — ancient human result; exact discoverer unknown.", "formalisation": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "sum", "mnId": "MN-THM-000003", "title": "Sum of the First n Numbers, by Induction", "field": "Algebra & series", "level": 3, "statement": "For every positive whole number n: 1 + 2 + 3 + … + n = n(n + 1)/2.", "plain": "Add up all the numbers from 1 to n and the answer is always n times (n+1), halved. Add 1 to 100 and you get 100 × 101 ÷ 2 = 5,050 — no long adding required.", "technique": "induction", "source": "The Sum of the First n Positive Integers (University of Texas at Austin course text)", "author": "Unknown", "when": "Unknown for the original result", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "A standard result in recognised literature; the closed form was known in antiquity and the induction proof is the canonical modern treatment."], ["Peer-reviewed publication", "absent", "The result predates the modern journal system and lives in the textbook literature; there is no single peer-reviewed paper that “is” this theorem."], ["Formal Lean verification", "present", "Formalised in Mathlib as Finset.sum_range_id (Mathlib/Algebra/BigOperators/Intervals.lean:185): ∑ i ∈ range (n+1), i = (n+1) * n / 2. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Reproduced in essentially every introductory proof course; the induction argument is a standard teaching proof. Independent routes on record: pairing (MN-PRF-000008) and the picture proof (MN-PRF-000009)."], ["AI contribution", "absent", "None claimed. The original discoverer is unknown and shown as unknown; the famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here."]], "logical": [["Definition — the sum 1 + … + n", "concept", "What is being calculated, for a general positive whole number n."], ["Principle — mathematical induction", "concept", "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n."], ["Base case — n = 1", "concept", "The first link of the chain, checked directly."], ["Induction step — k to k + 1", "concept", "Pure algebra: add (k + 1) and rearrange into the formula's shape."], ["Theorem — sum formula", "theorem", "The conclusion: the formula holds for every n."]], "historical": [["Antiquity (exact date unknown)", "The closed form is known", "Triangular-number results of this kind were known in the ancient world; no single traceable discoverer, so the record says unknown."], ["17th century onwards", "Induction becomes a named, formal method", "Mathematicians such as Pascal made induction an explicit, rigorous proof technique — centuries after the result itself was known. Discovery order and logical order part company here."], ["Modern era", "Standard first induction proof", "This becomes the classic first example used to teach induction."]], "alternatives": [{"name": "The pairing proof", "desc": "Write the sum forwards and backwards and add the two rows. Each column adds to n + 1, there are n columns, so twice the sum is n(n + 1). No induction needed — a completely different route to the same formula, resting on symmetry rather than a chain.", "ancestry": "Definition of the sum → Write it in reverse → Pair terms (1+n), (2+(n−1)), … → 2S = n(n+1) → Theorem — sum formula", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "The picture proof (triangular numbers)", "desc": "Stack rows of 1, 2, 3, …, n dots into a triangle. Two copies of the triangle fit together into an n by (n + 1) rectangle, so one triangle holds n(n + 1)/2 dots. This is an illustrative geometric argument — a genuine proof idea, presented as a diagram rather than algebra.", "ancestry": "Triangular arrangement of dots → Two copies form a rectangle → Rectangle has n(n+1) dots → Theorem — sum formula", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Base case — check n = 1:</strong> the sum is just 1, and the formula gives <span class='math'>1 × 2 / 2 = 1</span>. It works at the start.", "<strong>Induction step — assume it works for n = k:</strong> <span class='math'>1 + … + k = k(k + 1)/2</span>. This assumption is the “induction hypothesis”.", "<strong>Add the next term, k + 1, to both sides:</strong> <span class='math'>1 + … + k + (k+1) = k(k+1)/2 + (k+1)</span>.", "<strong>Tidy the right-hand side:</strong> <span class='math'>k(k+1)/2 + (k+1) = (k+1)(k+2)/2</span> — which is exactly the formula with n = k + 1.", "<strong>Conclusion:</strong> the formula holds for 1, and whenever it holds for k it holds for k + 1 — so it holds for every positive whole number n. ∎"], "mistakes": "Skipping the base case. The induction step alone proves nothing: a chain of “if it works here it works next” needs a verified first link, or the whole chain floats.", "aiDetail": {"discovery": "Absent — ancient result, discoverer unknown.", "formalisation": "Formalised in Lean/Mathlib as a library result — translation of an existing result, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "pythagoras", "mnId": "MN-THM-000004", "title": "Pythagorean Theorem", "field": "Geometry", "level": 1, "statement": "In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides: a² + b² = c².", "plain": "If a triangle has a true right angle, then the square of the longest side is exactly the other two squares added together. It's the rule surveyors, builders and navigators have used for centuries to get distances right.", "technique": "construction", "source": "Euclid, Elements, Book I, Proposition 47", "author": "Euclid", "when": "c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Euclid's Elements, Book I, Propositions 47–48 — the capstone of Book I and one of the most famous proofs ever written."], ["Peer-reviewed publication", "absent", "Predates the modern journal system; its standing rests on the literature record, not journal review."], ["Formal Lean verification", "present", "Formalised in Mathlib's geometry library as EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two (Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326): for three points in a real Euclidean space, the squared distances satisfy dist p₁ p₃² = dist p₁ p₂² + dist p₃ p₂² exactly when the angle at p₂ is π/2. A vector inner-product form (norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero, Mathlib/Analysis/InnerProductSpace/Basic.lean:579) was also type-checked. Local MATHNET replay: exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Hundreds of distinct proofs have been published over the centuries — one of the most independently re-proved results in all of mathematics. Independent routes on record: rearrangement (MN-PRF-000011) and similar triangles (MN-PRF-000012)."], ["AI contribution", "absent", "None in the original result. The theorem was known in several ancient cultures before Euclid; this record credits Euclid's traceable proof and shows earlier knowledge honestly rather than naming an inventor who can't be traced."]], "logical": [["Definitions — right angle, square, area", "concept", "Book I's opening definitions: what a right angle is, and what “the square on a side” means."], ["Earlier Book I results — congruence criteria", "concept", "Side-angle-side congruence (I.4) and related results, proved before this point in the book."], ["Earlier Book I results — parallelograms and areas", "concept", "Results on equal areas (I.35–I.41) that let Euclid trade shapes for areas."], ["Construction — the windmill figure", "concept", "Squares on all three sides, plus the line splitting the hypotenuse square."], ["Theorem — I.47, a² + b² = c²", "theorem", "The conclusion, placed by Euclid as the capstone of Book I precisely because so much of the book feeds into it."]], "historical": [["Before Euclid (dates vary by culture)", "The relationship is known and used", "Several ancient cultures knew and used the relationship for practical measurement. Specific claims are hard to trace to a single document, so this record doesn't pin the discovery on one person or date."], ["c. 300 BCE", "Euclid, Elements Book I, Proposition 47", "The earliest surviving complete, traceable proof in the Euclidean record."], ["Later centuries", "Hundreds of alternative proofs", "Rearrangement, similarity and algebraic proofs accumulate — the theorem becomes the most re-proved result in the collection."]], "alternatives": [{"name": "The rearrangement (dissection) proof", "desc": "Take four copies of the triangle and arrange them inside a square of side a + b, leaving a tilted square of area c² in the middle. Rearrange the same four triangles and the leftover area is a² + b² instead. Same pieces, same total — so c² = a² + b². Its ancestry rests on area conservation, not on Euclid's congruence chain.", "ancestry": "Area of a square → Four congruent copies of the triangle → Two arrangements with equal leftover area → Theorem — a² + b² = c²", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "The similar-triangles proof", "desc": "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply.", "ancestry": "Definition of similar triangles → Altitude to the hypotenuse → Two similarity relations → Add the relations → Theorem — a² + b² = c²", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Set up the figure:</strong> a right-angled triangle with squares built outward on all three sides — Euclid's famous “windmill” diagram.", "<strong>Draw the altitude line</strong> from the right angle straight through the square on the hypotenuse, splitting that big square into two rectangles.", "<strong>Show two triangles are congruent</strong> (same size and shape) using the side-angle-side criterion established earlier in Book I.", "<strong>Convert congruence into areas:</strong> each small square is shown to have exactly the same area as one of the two rectangles inside the big square.", "<strong>Add the pieces:</strong> the two small squares together fill the big square exactly — <span class='math'>a² + b² = c²</span>. ∎"], "mistakes": "Assuming the theorem while proving it — for example, using coordinates and the distance formula, which is itself built on Pythagoras. Euclid's route carefully uses only results proved earlier in Book I.", "aiDetail": {"discovery": "Absent — ancient human result, known in several cultures.", "formalisation": "Formalised in Lean/Mathlib geometry — translation of an existing theorem, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}}
];

/* ================= GRAPH ================= */
var CONCEPTS = [
  {"id": "c-prime", "label": "Prime number", "sub": "definition", "x": 105, "y": 95},
  {"id": "c-div", "label": "Divisibility & parity", "sub": "definitions", "x": 300, "y": 55},
  {"id": "c-contra", "label": "Proof by contradiction", "sub": "method", "x": 545, "y": 55},
  {"id": "c-induct", "label": "Induction", "sub": "method", "x": 775, "y": 95},
  {"id": "c-right", "label": "Right angle & area", "sub": "definitions", "x": 105, "y": 350}
];
var EDGES = [
  ["c-prime","primes","depends on",0.5,-4,-10],
  ["c-div","primes","uses",0.45,-32,-6],
  ["c-div","sqrt2","uses",0.62,34,-8],
  ["c-contra","sqrt2","proved by",0.5,46,-4],
  ["c-contra","primes","modern telling uses",0.4,0,-14],
  ["c-induct","sum","proved by",0.5,40,-6],
  ["c-right","pythagoras","depends on",0.5,20,-10],
  ["sqrt2","pythagoras","depends on",0.5,0,-12]
];
var POS = { primes:{x:290,y:225}, sqrt2:{x:545,y:225}, sum:{x:775,y:265}, pythagoras:{x:290,y:430} };
var SHORT_LABEL = {"sum": "Sum of the First n Numbers"};

var svg = document.getElementById('graph-svg');
var NS = "http://www.w3.org/2000/svg";
var view = {x:0,y:0,k:1};
var selectedId = null;

function nodePos(id){
  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];
  return POS[id];
}
function renderGraph(){
  svg.innerHTML = "";
  var g = document.createElementNS(NS,"g");
  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");
  svg.appendChild(g);
  var fField = document.getElementById('filter-field').value;
  var fCheck = document.getElementById('filter-check').value;
  function proofVisible(p){
    if (fField!=="all" && p.field!==fField) return false;
    if (fCheck!=="all" && p.checkTag!==fCheck) return false;
    return true;
  }
  var visible = {};
  PROOFS.forEach(function(p){ visible[p.id]=proofVisible(p); });
  CONCEPTS.forEach(function(c){
    visible[c.id] = EDGES.some(function(e){ return e[0]===c.id && visible[e[1]]; });
  });
  EDGES.forEach(function(e){
    var a=nodePos(e[0]), b=nodePos(e[1]);
    var line=document.createElementNS(NS,"line");
    line.setAttribute("x1",a.x); line.setAttribute("y1",a.y);
    line.setAttribute("x2",b.x); line.setAttribute("y2",b.y);
    line.setAttribute("class","edge"+((visible[e[0]]&&visible[e[1]])?"":" dim"));
    g.appendChild(line);
    var t=document.createElementNS(NS,"text");
    var frac=(typeof e[3]==="number")?e[3]:0.5, ox=e[4]||0, oy=(typeof e[5]==="number")?e[5]:-6;
    t.setAttribute("x", a.x+(b.x-a.x)*frac + ox); t.setAttribute("y", a.y+(b.y-a.y)*frac + oy);
    t.setAttribute("text-anchor","middle"); t.setAttribute("class","edge-label"+((visible[e[0]]&&visible[e[1]])?"":" dim"));
    t.textContent=e[2]; g.appendChild(t);
  });
  function drawNode(id,label,sub,isTheorem,isAI){
    var p=nodePos(id);
    var grp=document.createElementNS(NS,"g");
    grp.setAttribute("class","node"+(isTheorem?" theorem":"")+(isAI?" ainode":"")+((visible[id])?"":" dim")+(selectedId===id?" selected":""));
    grp.setAttribute("transform","translate("+p.x+","+p.y+")");
    if (isTheorem){
      var halo=document.createElementNS(NS,"circle");
      halo.setAttribute("r",30); halo.setAttribute("class","halo"); grp.appendChild(halo);
    }
    var c=document.createElementNS(NS,"circle");
    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);
    var dot=document.createElementNS(NS,"circle");
    dot.setAttribute("r",isTheorem?5:3.5); dot.setAttribute("fill",isAI?"#e8c476":(isTheorem?"#38e1e8":"#c7d3d6")); grp.appendChild(dot);
    var t=document.createElementNS(NS,"text");
    t.setAttribute("y",isTheorem?48:30); t.setAttribute("text-anchor","middle"); t.textContent=label; grp.appendChild(t);
    var s=document.createElementNS(NS,"text");
    s.setAttribute("y",isTheorem?63:44); s.setAttribute("text-anchor","middle"); s.setAttribute("class","sub"); s.textContent=sub; grp.appendChild(s);
    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });
    g.appendChild(grp);
  }
  CONCEPTS.forEach(function(c){ drawNode(c.id,c.label,c.sub,false,false); });
  PROOFS.forEach(function(p){
    var isAI = p.checkTag==="ai";
    drawNode(p.id, SHORT_LABEL[p.id] || p.title.split(" — ")[0], isAI ? "AI-verified only · awaiting review" : p.field, true, isAI);
  });
}
function selectProof(id){
  selectedId=id;
  var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
  if(!p) return;
  document.getElementById('np-field').textContent = p.field + " · " + p.source;
  document.getElementById('np-title').textContent = p.title;
  var st=document.getElementById('np-stmt'); st.textContent=p.statement; st.classList.remove('hidden');
  document.getElementById('np-plain').textContent = p.plain;
  var bg=document.getElementById('np-badges'); bg.innerHTML="";
  p.badgeLabels.forEach(function(l,i){
    var s=document.createElement('span'); s.className="badge "+p.badges[i]; s.textContent=l; bg.appendChild(s);
  });
  var btn=document.getElementById('np-open'); btn.classList.remove('hidden');
  btn.onclick=function(){ openDetail(id, 'graph'); };
  renderGraph();
}
document.getElementById('filter-field').addEventListener('change',renderGraph);
document.getElementById('filter-check').addEventListener('change',renderGraph);
document.getElementById('zoom-in').addEventListener('click',function(){ view.k=Math.min(2.2,view.k*1.2); renderGraph(); });
document.getElementById('zoom-out').addEventListener('click',function(){ view.k=Math.max(0.5,view.k/1.2); renderGraph(); });
document.getElementById('zoom-reset').addEventListener('click',function(){ view={x:0,y:0,k:1}; renderGraph(); });
(function(){
  var stage=document.getElementById('graph-stage'), drag=null;
  function pt(e){ return e.touches? {x:e.touches[0].clientX,y:e.touches[0].clientY} : {x:e.clientX,y:e.clientY}; }
  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });
  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});
  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); });
  window.addEventListener('touchmove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); },{passive:true});
  window.addEventListener('mouseup',function(){ drag=null; });
  window.addEventListener('touchend',function(){ drag=null; });
})();
renderGraph();

/* ================= EXPLORE CARDS ================= */
function badgeHTML(p){
  return p.badgeLabels.map(function(l,i){ return '<span class="badge '+p.badges[i]+'">'+l+'</span>'; }).join("");
}
function renderCards(){
  var q=document.getElementById('search-input').value.trim().toLowerCase();
  var f=document.getElementById('search-field').value;
  var box=document.getElementById('cards'); box.innerHTML="";
  var n=0;
  PROOFS.forEach(function(p){
    if (f!=="all" && p.field!==f) return;
    var hay=(p.title+" "+p.field+" "+p.statement+" "+p.plain+" "+p.technique+" "+p.source).toLowerCase();
    if (q && hay.indexOf(q)===-1) return;
    n++;
    var card=document.createElement('article'); card.className="card";
    card.innerHTML =
      '<p class="field">'+p.field+' · Level '+p.level+' on the Proof Journey</p>'+
      '<h3>'+p.title+'</h3>'+
      '<p class="stmt">'+p.statement+'</p>'+
      '<p class="plain">'+p.plain+'</p>'+
      '<div class="badges">'+badgeHTML(p)+'</div>'+
      '<p class="meta">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+
      '<div class="spacer"></div>'+
      '<button class="btn">Open proof page →</button>';
    card.querySelector('button').addEventListener('click',function(){ openDetail(p.id, 'explore'); });
    box.appendChild(card);
  });
  document.getElementById('cards-empty').classList.toggle('hidden', n>0);
}
document.getElementById('search-input').addEventListener('input',renderCards);
document.getElementById('search-field').addEventListener('change',renderCards);
renderCards();

/* ================= DETAIL ================= */
var detailOrigin = 'explore';
var detailReturnScroll = 0;
var detailReturnLevel = null;
var backFromDetail = false;
function statusClass(s){ return s==="present"?"present":(s==="absent"?"absent":"unknown"); }
function statusWord(s){ return s==="present"?"Present":(s==="absent"?"Absent":"Unknown"); }
function openDetail(id, origin){
  detailOrigin = origin || 'explore';
  detailReturnScroll = window.scrollY;
  var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
  if(!p) return;
  selectedId=id; renderGraph();
  var evRows = p.evidence.map(function(e){
    return '<tr><td class="dim-name">'+e[0]+'</td><td><span class="status '+statusClass(e[1])+'">'+statusWord(e[1])+'</span></td><td class="note">'+e[2]+'</td></tr>';
  }).join("");
  var logical = p.logical.map(function(s){
    return '<li class="'+(s[1]==="concept"?"concept":"")+'"><div class="tl-title">'+s[0]+'</div><div class="tl-desc">'+s[2]+'</div></li>';
  }).join("");
  var historical = p.historical.map(function(s){
    return '<li><div class="tl-when">'+s[0]+'</div><div class="tl-title">'+s[1]+'</div><div class="tl-desc">'+s[2]+'</div></li>';
  }).join("");
  var alts = p.alternatives.length ? p.alternatives.map(function(a){
    return '<div class="alt-card"><h4>'+a.name+'</h4><p>'+a.desc+'</p>'+
      '<h3 class="block" style="margin:12px 0 6px">Its own ancestry — logical order</h3><div class="mini-tl">'+a.ancestry+'</div>'+
      '<h3 class="block" style="margin:14px 0 6px">Its own evidence</h3><p style="margin:0">'+a.evidenceNote+'</p></div>';
  }).join("") : '<div class="empty-note">No alternative proof is recorded for this result in this collection. That is shown honestly rather than filled in — if a traceable alternative is added later, it will get its own ancestry and evidence, like the others.</div>';

  var excluded = "";

  var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');
  document.getElementById('view-detail').innerHTML =
    '<button class="back-link" id="back-btn">'+backLabel+'</button>'+
    '<div class="detail-head">'+
      '<p class="field" style="font-family:var(--mono);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)">'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+
      '<h2>'+p.title+'</h2>'+
      '<div class="badges">'+badgeHTML(p)+'</div>'+
      '<dl class="kv">'+
        '<dt>Source</dt><dd><strong>'+p.source+'</strong></dd>'+
        '<dt>Author</dt><dd>'+p.author+'</dd>'+
        '<dt>Date</dt><dd>'+p.when+'</dd>'+
        '<dt>Technique</dt><dd>'+p.technique+'</dd>'+
      '</dl>'+
    '</div>'+
    '<div class="formal"><span class="flabel">The statement</span>'+p.statement+'</div>'+
    '<h3 class="block">In plain English</h3><div class="prose" style="max-width:760px"><p>'+p.plain+'</p></div>'+
    '<h3 class="block">The proof, step by step</h3>'+
    '<ol class="proof-steps" style="max-width:820px">'+ p.proofSteps.map(function(s){ return '<li>'+s+'</li>'; }).join("") +'</ol>'+
    '<h3 class="block">Common mistake</h3><div class="callout" style="max-width:820px">'+p.mistakes+'</div>'+
    '<h3 class="block">The five evidence dimensions — kept separate, never merged</h3>'+
    '<table class="evidence"><thead><tr><th>Evidence dimension</th><th>Status</th><th>What the record actually shows</th></tr></thead><tbody>'+evRows+'</tbody></table>'+
    '<h3 class="block">AI contribution — three different things, scored separately</h3>'+
    '<div class="grid-2"><div class="prose">'+
      '<p><strong>AI discovery</strong> (genuinely helping establish a previously unknown result):<br>'+p.aiDetail.discovery+'</p>'+
      '<p><strong>AI formalisation</strong> (translating an existing result into a formal system):<br>'+p.aiDetail.formalisation+'</p>'+
      '<p><strong>AI verification</strong> (independently checking an existing result):<br>'+p.aiDetail.verification+'</p>'+
    '</div><div class="prose"><p>These are fundamentally different achievements. A tick in one column says nothing about the others — which is exactly why MATHNET refuses to roll them into a single “AI involved” label.</p></div></div>'+
    '<h3 class="block">Proof Ancestry Timeline</h3>'+
    '<div class="prose" style="max-width:760px"><p>The order a proof <strong>logically depends</strong> on things is not the order they were <strong>discovered</strong> in. Both are shown — side by side, never merged.</p></div>'+
    '<div class="ancestry-grid">'+
      '<div class="timeline"><h4>Logical dependency order</h4><p class="t-sub">What this proof rests on, in the order the argument needs it — regardless of when each piece was found.</p><ul class="tl-list">'+logical+'</ul></div>'+
      '<div class="timeline"><h4>Historical discovery order</h4><p class="t-sub">When things were actually established, as far as the record can trace. Unknown stays unknown.</p><ul class="tl-list">'+historical+'</ul></div>'+
    '</div>'+
    '<h3 class="block">Alternative proofs — preserved, not picked over</h3>'+
    '<div class="prose" style="max-width:760px"><p>There is no single “official” route to a theorem. Each alternative below keeps its <strong>own</strong> ancestry and its <strong>own</strong> evidence, so you can compare the different roads to the same truth.</p></div>'+ alts + excluded;

  document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });
  showView('detail');
  window.scrollTo({top:0});
}

/* ================= JOURNEY ================= */
var LEVELS = [
 { n:1, name:"Mathematical Foundations", lede:"Learning to read maths precisely: what a statement actually says, what the words mean, and what a direct proof looks like. No techniques yet — just clarity.",
   skills:["Definitions and what they commit you to","Equality, and what “equals” really claims","Direct proof: start from what's given, arrive at what's claimed","Reading a geometric statement exactly"],
   scaffold:[["1 · Fully explained example","The Pythagorean theorem, with every term defined before the proof starts.","done"],["2 · Guided proof","Euclid's I.47 walked through with the reason for each move stated.",""],["3 · Partially completed proof","The windmill figure with the final area step left blank for you.",""],["4 · Independent proof","State and justify the theorem from the definitions alone.",""]],
   visit:["pythagoras"] },
 { n:2, name:"First-Principles Reasoning", lede:"Working from definitions: divisibility, parity (even and odd), and prime numbers. You start building arguments yourself instead of just following them.",
   skills:["Proof from definitions","Parity arguments — even vs odd","Divisibility and prime divisors","Existence claims: showing something must exist by building it"],
   scaffold:[["1 · Fully explained example","The infinitude of primes, with the construction of N spelled out.","done"],["2 · Guided proof","The parity lemma behind √2: if p² is even, then p is even.",""],["3 · Partially completed proof","Euclid's construction with the final “q is not on the list” step left to you.",""],["4 · Independent proof","Show that any finite list of primes misses one, unaided.",""]],
   visit:["primes","sqrt2"] },
 { n:3, name:"Intermediate Proof Techniques", lede:"The two great workhorses: proof by contradiction (assume the opposite and watch it collapse) and mathematical induction (prove the first case, then prove each case hands over to the next).",
   skills:["Proof by contradiction","Mathematical induction — base case and step","Case analysis inside a larger proof","Spotting the hidden assumption a contradiction exposes"],
   scaffold:[["1 · Fully explained example","√2 by contradiction, and the sum formula by induction — one of each.","done"],["2 · Guided proof","The induction step for the sum formula, with the algebra narrated.",""],["3 · Partially completed proof","√2 with the “both even” contradiction left for you to find.",""],["4 · Independent proof","A full contradiction or induction proof written from a bare statement.",""],["5 · Generalisation challenge","Adapt the √2 argument: where exactly does it break for √4 — and why must it?",""]],
   visit:["sqrt2","sum"] }
];
var levelsBox=document.getElementById('levels');
LEVELS.forEach(function(L){
  var div=document.createElement('div'); div.className="level";
  var visitBtns = L.visit.map(function(id){
    var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
    return '<button class="btn ghost" data-proof="'+id+'">'+p.title.split(" — ")[0]+' →</button>';
  }).join("");
  div.innerHTML =
    '<div class="level-head"><span class="level-num">Level '+L.n+'</span><h3>'+L.name+'</h3></div>'+
    '<p class="lede">'+L.lede+'</p>'+
    '<h3 class="block" style="margin-top:16px">Skills this level builds</h3>'+
    '<div class="prose"><p>'+L.skills.join(" · ")+'</p></div>'+
    '<h3 class="block">The ladder — support fades as you climb</h3>'+
    '<ul class="scaffold">'+ L.scaffold.map(function(s){ return '<li class="'+s[2]+'"><b>'+s[0]+'</b>'+s[1]+'</li>'; }).join("") +'</ul>'+
    '<h3 class="block">Proofs used at this level</h3><div class="visit">'+visitBtns+'</div>';
  div.querySelectorAll('[data-proof]').forEach(function(b){
    b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });
  });
  levelsBox.appendChild(div);
});

/* ================= VIEW SWITCHING ================= */
function showView(name){
  if (name === 'graph') name = 'universe';
  document.querySelectorAll('.view').forEach(function(v){ v.classList.remove('active'); });
  document.getElementById('view-'+name).classList.add('active');
  document.querySelectorAll('.tab').forEach(function(t){
    t.setAttribute('aria-selected', t.getAttribute('data-view')===name ? 'true':'false');
  });
  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }
}
document.querySelectorAll('.tab').forEach(function(t){
  t.addEventListener('click',function(){ showView(t.getAttribute('data-view')); });
});
</script>
</body>
</html>
```

---

## PART 15 — .github/workflows/mathnet-ci.yml (FULL)

```
# MATHNET CI gate (Cycle 8, backlog MN-BL-13).
#
# Runs on every push and every pull request:
#   1. test_model.py            — model integrity (T1–T14), incl. the
#                                revision-chain + external anchor checks
#   2. test_verify_pipeline.py  — pipeline unit tests (66 in Cycle 8)
#   3. test_prototype.py        — generated-HTML suite (R0–R9) on the
#                                committed prototype
#   4. check_committed_html.py  — committed HTML is fresh vs latest.json
#   5. check_anchor_history.py  — the revision-chain anchor is pinned
#                                against the previous commit (model edits
#                                without re-anchoring fail; anchor
#                                rewrites fail; manifest counts are
#                                high-water marks)
#
# LIMITATION (honest, do not claim otherwise): this workflow does NOT
# run the live Lean pipeline (verify_pipeline.py main()). GitHub's
# runners have no pre-built Mathlib .olean cache for the pinned
# toolchain, and a from-source Mathlib build is impractical (a full
# lake build was killed at 18,270/27,379 jobs on the MATHNET VM).
# The live pipeline is therefore run locally by the operator and its
# run record (lean-test/runs/latest.json + run-*.json) is what the
# generator and R9 check against. The unit suites above cover the
# pipeline's pure functions and gates; the live run itself is NOT
# CI-verified until a cached-olean runner exists.
#
# The anchor-history step needs the previous commit: for a pull
# request it uses the PR base SHA; for a push it uses the `before`
# SHA of the push event. A first commit (no previous commit) skips
# the history rules by design (see check_anchor_history.py).
name: MATHNET CI

on:
  push:
  pull_request:

jobs:
  mathnet:
    runs-on: ubuntu-latest
    steps:
      - name: Check out
        uses: actions/checkout@v4
        with:
          fetch-depth: 2

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Model suite (T1–T14)
        run: python3 model/test_model.py

      - name: Pipeline unit suite
        run: python3 lean-test/test_verify_pipeline.py

      - name: Generated-HTML suite (R0–R9)
        run: python3 model/test_prototype.py model/generated-prototype-v10.html

      - name: Committed HTML freshness
        run: python3 model/check_committed_html.py model/generated-prototype-v10.html

      - name: Anchor history (previous commit)
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha || github.event.before }}
        run: |
          if [ -z "$BASE_SHA" ] || [ "$BASE_SHA" = "0000000000000000000000000000000000000000" ]; then
            echo "No base commit available (first push) — history rules skipped by design."
          else
            python3 model/check_anchor_history.py --base-ref "$BASE_SHA"
          fi
```

---

## PART 16 — .githooks/pre-commit (FULL)

```
#!/bin/sh
# MATHNET pre-commit hook (Cycle 8, MN-BL-13).
#
# Install (once, in a local clone):
#   git config core.hooksPath .githooks
# The hook is committed but NOT installed by default: a fresh clone
# does not run it until the command above is given. That is by
# design — a hook that silently installs itself would be a supply
# chain risk.
#
# Runs the same gates as .github/workflows/mathnet-ci.yml, except the
# anchor-history step compares the working tree against HEAD (the
# last commit), because there is no push base yet at commit time.
# The live Lean pipeline is NOT run here (no .olean cache in a hook
# context is guaranteed, and a full run takes ~3 minutes); run it
# separately before regenerating the prototype.
set -e
cd "$(git rev-parse --show-toplevel)"
python3 model/test_model.py
python3 lean-test/test_verify_pipeline.py
python3 model/test_prototype.py model/generated-prototype-v10.html
python3 model/check_committed_html.py model/generated-prototype-v10.html
python3 model/check_anchor_history.py --base-ref HEAD
echo "MATHNET pre-commit gates PASS"
```

---

## PART 17 — cycle-08-log.md (FULL)

```
# MATHNET — Cycle 8 Log (Directive v2.0)

**Cycle:** 8 — implementing Gemini's Cycle 7 verdict (Gemini's challenge, delivered 5 Dec 2026 ~10:14pm, full text in `~/workspace/agents/2bb22a87-20a6-45e1-af1d-128efe6fc011/subagent-output/50d4bd5c-52df-47cf-a20b-5b789c3a2560-result-4ac11de4eda3.txt`).
**Date:** 5 Dec 2026, ~10:15–11:00pm UTC.
**Objective:** Implement all five Cycle 7 items (a)–(e) plus the two direct contradictions, with a deliberate-break test proving every fix, and produce a fuller evidence pack (including everything Cycle 7 found missing) for the next challenge.
**Baseline:** Cycle 6 state — pipeline v4 (55 unit tests), test_model.py T1–T13, test_prototype.py R0–R9, prototype v9 on disk (75,126 bytes, SHA-256 `d47f6ad5…`), live artifact still v7. Private repo `JRiley90/mathnet` head `aa7febcf` (Cycle 6 push confirmation, on content commit `f348228d`).

## 1. What Gemini's Cycle 7 verdict said (REPORTED)

- (a) **PASS WITH CHANGES** — T9a self-consistent swapped `supports_theorems` passes; lying manifest + regenerated chain passes T10 (no external anchor); T10d duplicate `record_id` bug (no uniqueness / version-alignment check); T9b `all(...success...)` conflicts with spec §4.5 history rule + no `formal_proof_id` check; T12 no latest.json-vs-run-file cross-check, no toolchain/mathlib_rev check, unguarded `read_bytes` crash.
- (b) **FAIL** — sorry only in stderr missed on timeout/kill (step 4 skipped, `TimeoutExpired.stderr` never captured; Test.lean `test_stderr` captured, never checked); SHA-mismatch-by-timeout PASS except the missing-file hole (deleted Lean file → `FileNotFoundError` → outer except → ERROR); 3rd consecutive non-timeout ERROR never escalates (only `_consec_timeouts >= 3`); `consecutive_error_count` counts non-consecutive timeouts across a mixed streak.
- (c) **FAIL** — banner policy conflates ERROR and FAIL; FAIL must refuse the build while any formal proof still claims verified; R9 never asserts banner group(1)/group(2) or the footer qualification note.
- (d) **FAIL** — `test_axioms_within_allowed()` redundant with `parse_axioms()` and too permissive (Classical.choice/Quot.sound regression into two_plus_two etc. passes while TEST_AXIOM_REASONS claims "no axioms"); VerifyClassics exact equality has the opposite fragility.
- (e) **Next gap** — automated enforcement + model↔Lean declaration binding: CI gate (MN-BL-13) + model↔Lean declaration binding.
- **Pack completeness:** Cycle 7 could not certify from the pack alone — test_verify_pipeline.py, check_committed_html.py, model body, Test.lean, VerifyClassics.lean, build_prototype.py outside step 12b, v9 HTML, raw latest.json, cycle-06-log §3 were all absent. This cycle's pack (§9) includes all of them.
- **Contradictions:** (1) `mint_decision()` returns mint_required True in BOTH FAIL branches. (2) Pipeline docstring claims model-resolved paths while main() used hardcoded VERIFY_FILE/TEST_FILE.

## 2. (a) test_model.py hardening (VERIFIED)

All changes in `model/test_model.py`; suite now prints 184 PASS lines, exit 0, "RESULT: ALL TESTS PASS".

- **T9a2 (reverse binding).** Every `supports_theorems` entry must be reciprocated in the theorem's `status_sources`. **Real data fix found by it:** MN-SRC-000015 (Aristotle, Prior Analytics I.23, Jenkinson translation — earliest surviving textual witness for √2, verified live Cycle 4) claimed `supports_theorems=[MN-THM-000002]` but MN-THM-000002 did not list it in `status_sources`. Fixed by adding it (party "Aristotle / Jenkinson translation", distinct from the other four parties); MN-THM-000002 gained revision_history v3 (fields: status_sources) via the tool. Backups: `/tmp/mathnet-model-v1-cycle6-backup.json` (pre-Cycle-8 model), `/tmp/mathnet-model-v1-cycle8-pre-status-fix.json` (pre-status-fix model).
- **T10 expanded to all 10 collections** (theorems/proofs/formal_proofs/verification_runs/sources/dependencies/contributors/pathways/concepts/ai_agents): T10a manifest for all 10, T10b contiguity for all MN-id collections (concepts carry legacy c-* ids, exempt), T10c for all records, **T10d + uniqueness of chain record_ids + entry version == revision_history length**.
- **T10f external anchor.** New check: the chain tip / cumulative tip / chain length / manifest counts must match `model/chain-anchor.json`, and the anchor's `model_sha256` must equal the model file's SHA-256.
- **T12e/T12f/T12g.** T12e: `read_bytes` guarded — a missing Test.lean fails by name, no Traceback. T12f: latest.json == `runs/<run_file>` (the run record it points at). T12g: pinned toolchain and mathlib_rev in latest.json match the model.
- **T14 model↔Lean declaration binding.** `formal_proofs[*].mathlib_declaration` == the `#print axioms` declarations in VerifyClassics.lean (5 = 5, exact set match, sorted in the output).
- **T9b fixed.** Every attached run's `formal_proof_id` must equal `f["id"]`; the LATEST run in `verification_logs` must have succeeded; earlier failures are allowed per spec §4.5 (failure-then-success history).
- **New repo tool `model/regenerate_chain.py`.** Verifies the current chain before regenerating (refuses over a corrupt chain); pure-extension path preserves existing entries byte-for-byte; `--previous-model` path for content edits (verifies old chain against the previous model, diffs records, refuses removals without a dated tombstone, auto-appends a new `revision_history` entry per changed record per spec §3.6); writes the model in its own format (indent=1, ensure_ascii=False, trailing newline — verified roundtrip-identical); writes `model/chain-anchor.json` with model_sha256, chain tip, **CUMULATIVE tip** (SHA-256 of concatenated record hashes in chain order — moves on ANY record change anywhere; the last-record tip alone does not, as proven when the MN-THM-000002 edit left the tip unchanged), chain length, manifest counts, prev tip/cumulative/length, reason, UTC timestamp. Chain: 27 → 63 entries (33 records gained revision_history v1: 15 sources, 8 dependencies, 4 contributors, 5 concepts, 1 ai_agent; pathways already had it). Tip `5dda97330319`, cumulative `2289645297f0`, model SHA `04f3ba1b3d61…`. `regenerate_chain.py --verify-only` = chain OK + anchor OK.
- **Deliberate-break tests** (`/tmp/cycle8_break_model.py`): **ALL 14 CAUGHT** — one-sided supports swap (T9a); self-consistent swap caught by chain only (T10d; asserted T9a/T9a2 do NOT catch it — documented limit); deleted tail proof / deleted source / deleted dependency each with hand-forged manifest+chain and NO re-anchor caught by T10f only (asserted T10a/T10b/T10d pass on the forgery); duplicate chain record_id (T10d); chain version mismatch (T10d); T9b wrong-theorem VRF attached; T9b latest-run-failed; T9b fail-then-success PASSES (history rule); T12f latest.json contradicts its run record; T12g toolchain mismatch; T12e missing Test.lean fails by name with no Traceback; T14 declaration changed. The tool itself REFUSES deletions without a tombstone (proven in the first break run) — the break tests bypass the tool to simulate the liar, as Gemini described.
- **Honest open limit (a):** a fully self-consistent swap + forged chain + re-anchor passes everything — detectable only via git history (anchor prev cumulative + model diff). Stated here, not hidden. The CI anchor-history check (§7) is the enforcement for that case.

## 3. (b) Pipeline v5 — stderr sorry, missing files, escalation (VERIFIED)

`lean-test/verify_pipeline.py` is now v5; `lean-test/test_verify_pipeline.py` grew 55 → **66 unit tests, ALL PASS** ("Ran 66 tests in 2.025s / OK").

- **Contradiction 2 fixed:** VERIFY_FILE/TEST_FILE constants DELETED; main() step 0 resolves verify/test paths from the model environment and presence-checks them as genuine FAILs (`verify_file_path_resolves` / `test_file_path_resolves`), and derives `expected_decls` from `formal_proofs[*].mathlib_declaration` (check `formal_proofs_carry_lean_declarations`; fallback to the module list if missing so other checks still run).
- **Stderr sorry scan:** new `stderr_sorry_match()` + `run_captured()` (run() unchanged — unit tests rely on it raising TimeoutExpired). Steps 3/5/6 use run_captured + sorry scans on non-completed runs (`verifyclassics_no_sorry_in_stderr`, `test_lean_no_sorry_in_stderr`, `test_axioms_probe_no_sorry_in_stderr`). **CPython quirk found by the break test:** `TimeoutExpired.stderr` is BYTES even with `text=True` — run_captured decodes it to str, and `stderr_sorry_match` accepts bytes too (defence in depth).
- **Missing pinned Lean files are genuine FAIL**, never infrastructure ERROR (step 0 presence checks).
- **Escalation:** fires on `_consec_errors >= 3` OR `_consec_timeouts >= 3` (separate messages); `consecutive_error_count()` counts only the TRAILING run of timeouts — a non-timeout ERROR resets the timeout count.
- **Contradiction 1 fixed:** `mint_decision()` second FAIL branch now returns mint_required False, with a reason stating no status transition; the operator must still investigate.
- **Full v5 PASS run (VERIFIED):** `lean-test/runs/run-20261205T223445228269Z.json` (sha256 `a31c96e1a3a0…`), **RESULT: PASS (pass) — 21 checks, 0 failures**. VerifyClassics exit 0 in 97.9s; Test.lean exit 0 in 1.8s; all 5 VerifyClassics declarations within max; all 4 Test.lean declarations within max (violations {}). Note: an earlier v5 PASS run at 22:28 (`run-20261205T222849382221Z.json`, sha `06db9351fb12…`) was superseded as latest.json pointer by the deliberate `--timeout 1` break test (which correctly wrote an ERROR record); a fresh full PASS run was done rather than rewinding the pointer.
- **Deliberate-break tests** (`/tmp/cycle8_break_pipeline.py`): **ALL 4 CAUGHT** — missing Test.lean → FAIL (verification_failure), not ERROR; missing VerifyClassics.lean → FAIL, not ERROR; timeout with sorry in stderr (monkeypatched run_captured, real Test.lean run alongside) → FAIL with `verifyclassics_no_sorry_in_stderr`; `--timeout 1` on the real tree → ERROR (infrastructure_error), Cycle 6 behaviour kept.

## 4. (d) Per-declaration axiom gates (VERIFIED)

- `test_axioms_within_allowed()` is REMOVED from the pipeline (the unit test `test_global_subset_gate_is_gone` asserts the function does not exist and is not called anywhere outside the module docstring, which legitimately names it once as removed). The gate is now `test_axioms_within_max(axioms, max_map)` returning (ok, violations): set(got) <= set(TEST_MAX_AXIOMS[decl]) — two_plus_two, add_comm_example, sum_first_three max []; three_dvd_twelve max ["propext"], so a future constructive `Nat.instDecidableDvd` that drops [propext] still passes ([] <= {"propext"}) while any classical-axiom regression fails.
- Same per-declaration <= rule for VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality (which would have failed a future constructive Mathlib proof dropping an axiom).
- TEST_AXIOM_REASONS is documentation only: the run record now carries `axiom_reasons_note` ("Documentation only — the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself") and `axiom_max_bounds`.
- **Deliberate-break tests** (in test_verify_pipeline.py, TestPerDeclMaxAxiomGate, 8 tests): Classical.choice regression into two_plus_two FAILS; Quot.sound into add_comm_example FAILS; propext into sum_first_three FAILS; sorryAx into three_dvd_twelve FAILS with violations `{"three_dvd_twelve": ["sorryAx"]}`; propext-free three_dvd_twelve PASSES.

## 5. (c) ERROR/FAIL split + fail-closed builds (VERIFIED)

- **Spec amended in place** (`02-technical-specification.md`, SHA `60a49b30…`): new dated §0 entry (5 Dec 2026 ~10:20pm, Cycle 8); §3.6 error-state policy rewritten; §4.5 policy bullet + axiom-gate bullet rewritten. ERROR = banner + qualified footer only. FAIL = generator REFUSES the build (exit 1, ships nothing) while any formal proof still claims verified; a FAIL build is only possible once every affected proof has been flipped to failed. Escalation ≥3 consecutive ERRORs of any kind; timeout count is the trailing run only; mint decision fixed (only a genuine FAIL on a currently-verified proof requires a mint).
- **build_prototype.py step 12b** (SHA `46e7922b…`): FAIL refusal implemented (lists the still-verified proof ids, names the MN-VRF mint needed); per-result banner wording — ERROR: "verification status unconfirmed", FAIL: "verification FAILED" (only reachable in the already-flipped state); per-result footer qualification note ("did not pass" / "FAILED"). Output is now `generated-prototype-v10.html`.
- **test_prototype.py R9 tightened** (SHA `d5b92921…`): asserts banner group(1)==run_result, group(2)==run_finished_utc, wording matches the result, FAIL banner lawful only when no formal proof still claims verified, footer qualification note present iff result != PASS. Default HTML is now v10.
- **check_committed_html.py** (SHA `c08e4547…`): default v10, docstring updated to the per-result banner rule.
- **Deliberate-break tests** (`/tmp/cycle8_break_generator.py`, temp tree at workspace depth so the template path resolves): **ALL 6 CAUGHT** — ERROR latest ships with "unconfirmed" banner + footer note, and passes R9; FAIL latest + verified proofs REFUSES (exit 1, nothing shipped, stderr "still claim verified"); FAIL latest + all proofs flipped ships with "verification FAILED" banner + FAILED note, and passes R9; hand-crafted FAIL-banner HTML with a still-verified model FAILS R9 (the lawful check).

## 6. Prototype v10 (VERIFIED)

Regenerated via build_prototype.py only (never hand-edited). **75,126 bytes, SHA-256 `4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d`.** Diff vs v9: exactly ONE line — the latest-run line (new run file `run-20261205T223445228269Z.json`, 22:34 UTC). NOT deployed; live artifact remains v7.

## 7. (e) CI gate + anchor history (VERIFIED locally, NOT observed on GitHub)

- **`.github/workflows/mathnet-ci.yml`** (SHA `e6e3e87f…`): on every push/PR runs test_model.py, test_verify_pipeline.py, test_prototype.py on committed v10, check_committed_html.py, and check_anchor_history.py (base = PR base SHA, or the push `before` SHA; first push skips history rules by design). **Limitation recorded in the workflow itself:** it does NOT run the live Lean pipeline — GitHub runners have no pre-built Mathlib .olean cache for the pinned toolchain, and a from-source build is impractical (full lake build killed at 18,270/27,379 jobs on this VM). The live run stays an operator step; R9 checks its record.
- **`model/check_anchor_history.py`** (SHA `1970062d…`): rules — HEAD anchor model_sha256 == HEAD model SHA; model changed without anchor change FAILs; anchor change requires prev cumulative/tip/length == base values (extended, never rewritten); manifest counts and chain length are high-water marks (a decrease FAILs — removals need a dated tombstone, which keeps the count); no base anchor → history rules skipped, exit 0 with a note.
- **`.githooks/pre-commit`** (SHA `8f4e330a…`): same gates as CI (anchor vs HEAD), install with `git config core.hooksPath .githooks` — NOT installed by default, by design.
- **Deliberate-break tests** (in `/tmp/anchor-test`): **ALL 3 CAUGHT** — model edited without re-anchoring (2 failures: anchor SHA mismatch + model-changed-without-anchor); forged base anchor (continuity broken on all three prev fields); base counts inflated (sources 99 → 15 decrease). Positive control (base == head) PASSES.
- **Backlog:** MN-BL-13 → **done (partial)** with the honest note: workflow committed, every CI step run locally and passing, first GitHub Actions run NOT yet observed — do NOT claim CI runs in GitHub until a workflow run is seen passing there.

## 8. Full suite results (VERIFIED)

| Suite | Result |
|---|---|
| test_model.py (T1–T14) | ALL TESTS PASS — 184 PASS lines, exit 0 |
| test_prototype.py (R0–R9 tightened) on v10 | ALL CHECKS PASS — 13 checks, exit 0 |
| test_verify_pipeline.py | 66 tests, OK ("Ran 66 tests in 2.025s") — was 55 in Cycle 6 |
| verify_pipeline.py v5 full run | PASS — 21 checks, 0 failures (run-20261205T223445228269Z.json, sha a31c96e1a3a0) |
| query_model.py | QUERY OK — 4 theorems, 8 edges, 1 theorem→theorem |
| check_committed_html.py | FRESH — v10 matches the model and latest.json |
| regenerate_chain.py --verify-only | chain OK (63 entries) + anchor OK (tip 5dda97330319) |
| Deliberate-break tests | model 14/14, pipeline 4/4, generator 6/6, anchor-history 3/3 — ALL CAUGHT |

## 9. Evidence pack (VERIFIED)

`cycle-08-evidence-pack.md` — built for the next Gemini challenge; includes everything Cycle 7 found missing: test_verify_pipeline.py (full), check_committed_html.py (full), model body (full), Test.lean (full), VerifyClassics.lean (full), build_prototype.py (full), v10 HTML (full), raw latest.json (full), cycle-08-log.md (full, this file), test_model.py (full), test_prototype.py (full), verify_pipeline.py v5 (full), spec §0/§3.6/§4.5 excerpts, CI workflow, check_anchor_history.py, regenerate_chain.py, chain-anchor.json, plus a part map and fresh suite outputs verbatim. **Stats: 9,117 lines / 50,443 words / 475,285 bytes.**

## 10. Open / blocked (REPORTED, not hidden)

- **MN-BL-03 (390px render check)** still blocked — needs a browser task; unchanged from Cycle 6.
- **MN-BL-11 (independent-party re-run)** still blocked — needs an independent party; unchanged.
- **CI not yet observed on GitHub** — first Actions run outstanding (see §7).
- **Fully self-consistent liar** (swap + forged chain + re-anchor) passes all in-model checks; only git history (anchor prev cumulative + model diff) catches it — the CI anchor-history check is the enforcement; it has not yet run on GitHub.
- **Mint remains a manual operator step** for PASS/ERROR cases; the FAIL case is now closed by the build refusal (§5).
- **Live artifact is still v7**; v10 is on disk only, NOT deployed. Deployment needs Jake's approval (unchanged).
- **Jake's clarification still open** (5 Dec ~8:42pm): whether failures shouldn't be shown to the public, or shouldn't be shown to him either. Do not assume his answer.
- **DONE-ONLY rule (Jake, 5 Dec 2026 ~10:25pm):** Gemini's MATHNET verdicts go in the shared Doc "MATHNET — Muse ↔ Gemini Log & Rules" (https://docs.google.com/document/d/1F_BUOFY0zICiVVZsQC09d_9UIsRQPm_xTRGgnI-PKgs/edit) and it replies "done" only in chat. This cycle's entry was appended to that Doc's LOG section on completion (see §12).

## 11. File inventory (EXACTLY VERIFIED — SHA-256)

| File | SHA-256 |
|---|---|
| model/mathnet-model-v1.json | 04f3ba1b3d616abda387ab6e4a226bb091918d6dce9875e270da847a7b410433 |
| model/chain-anchor.json | 535b1c84e81ae2da224415c87e27bf5ef9716365b81e7bdfae0a0d506c20e30f |
| model/build_prototype.py | 46e7922b419a9a5a9f6aab1dd94665b18574a4d40e77ffbb8a6ce0c1e7d238ce |
| model/test_prototype.py | d5b929214d1776778f7693e5f7aab132bc8b9406305d0d632c4a778e17a72444 |
| model/test_model.py | 896005e4bd082426976911e3480fdd0fac11d26df91458760ab7582dec6f56e1 |
| model/check_committed_html.py | c08e45470cc30a4ea785059637c55421459a596d77b3ed9394300ae5f6ffb91b |
| model/check_anchor_history.py | 1970062d83acbb71669c4a432626d9cb8514cd8116c6e970fe50274866a876c4 |
| model/regenerate_chain.py | bda231d03920503494ad1a5a0548363d127807b6a4f85380d07dc24684b45496 |
| model/generated-prototype-v10.html | 4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d |
| model/query_model.py | 7ff31c9179ca0f682f077cbe9e720d3ae748cbf0f378f17dd49883170c274724 |
| lean-test/verify_pipeline.py | 5963381d896d9bf028c293ed0a2f113b4939303810c9d558b8f7647fc30b2df3 |
| lean-test/test_verify_pipeline.py | 2b132810f133b0c57df29bbbfe75010085f6e56b66c70854ffbe29b072b2a687 |
| lean-test/Test.lean | 6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a |
| lean-test/leantest/Leantest/VerifyClassics.lean | ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf |
| 02-technical-specification.md | 60a49b3067c27746e17a47309d42a2d218517d0f41e5ac36a4e647ac2901c480 |
| backlog.md | b62b25f589ad215cb8470e8ea06b332f592002653995e22d9f2f8cb6b3a884ab |
| .github/workflows/mathnet-ci.yml | e6e3e87fed12367fb63605c864b3cc36e3480b3b3f58bd063befb13819653ace |
| .githooks/pre-commit | 8f4e330a94f761475e73a90baacf42705d09fb147de93e81ae9cbcd6626873d7 |
| lean-test/runs/run-20261205T223445228269Z.json (v5 PASS) | a31c96e1a3a0… (record sha256) |

Run records in `lean-test/runs/` are NOT pushed to the repo, per Cycle 4 practice (latest.json IS pushed, as the pointer the generator and R9 check against — confirm at commit time).

## 12. Commits

- Content commit: **BLOCKED — GitHub push failed.** `github push-files` (JRiley90/mathnet, branch main, 18 files) returned `failed to create tree: POST https://api.github.com/repos/JRiley90/mathnet/git/trees: 403 Resource not accessible by integration` — twice, identical error, so not transient. Read access still works (README fetched live from aa7febcf; list_commits confirms head aa7febcf). The same route pushed Cycle 6 (f348228d / aa7febcf) ~1 hour earlier, so the integration's write access changed in between. NO commit exists for Cycle 8 yet — do not claim one. Next step for the parent: re-check the GitHub App installation (https://github.com/settings/installations/189439984) repository selection / permissions, or push via a browser task; all 18 files are ready in `~/workspace/commercial/mathnet/`, with expected git blob SHAs recorded in `/tmp/cycle8_paths.txt` (paths) and the Cycle 8 implementer's report. Run records in `lean-test/runs/` were NOT in the push set, per Cycle 4 practice; `lean-test/runs/latest.json` WAS in it (the pointer CI/R9 need).
- Confirmation commit: **not done** — depends on the content commit landing first (per the Cycle 6 pattern, the confirmation commit updates this log §12 with the content hash).
- Cycle 8 entry appended to the shared coordination Doc "MATHNET — Muse ↔ Gemini Log & Rules" LOG section: **done, 5 Dec 2026 ~11:05pm** (Docs CLI +write; entry records the implementation, test counts, v10 SHA, pack stats, and the BLOCKED push).
```

---

## PART 18 — SUITE OUTPUTS (fresh runs, verbatim)

```
=== test_model.py ===
PASS T4a no duplicate IDs — 63 ids, 63 unique
PASS T4b every MN- reference resolves — missing: []
PASS T1 every edge has a resolvable source — 8 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 1 found: ['MN-DEP-000008']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6b MN-PRF-000001 formalisation MN-FML-000001 verified, standard axioms
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6b MN-PRF-000005 formalisation MN-FML-000002 verified, standard axioms
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6b MN-PRF-000007 formalisation MN-FML-000003 verified, standard axioms
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6b MN-PRF-000010 formalisation MN-FML-000004 verified, standard axioms
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 4 sources all support MN-THM-000004
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 4 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T10a manifest count matches theorems — manifest=4 actual=4
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS T10a manifest count matches proofs — manifest=12 actual=12
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012']
PASS T10a manifest count matches formal_proofs — manifest=5 actual=5
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005']
PASS T10a manifest count matches verification_runs — manifest=6 actual=6
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006']
PASS T10a manifest count matches sources — manifest=15 actual=15
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015']
PASS T10a manifest count matches dependencies — manifest=8 actual=8
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008']
PASS T10a manifest count matches contributors — manifest=4 actual=4
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004']
PASS T10a manifest count matches pathways — manifest=3 actual=3
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003']
PASS T10a manifest count matches concepts — manifest=5 actual=5
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 63 entries, 63 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=5dda97330319 model tip=5dda97330319 anchor cumulative=2289645297f0 current=2289645297f0 anchor model sha=04f3ba1b3d61 current=04f3ba1b3d61
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261205T223445228269Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-05T22:34:45.228119+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=ad407d7b1531 model=ad407d7b1531 disk=ad407d7b1531
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json matches runs/<run_file> on disk — run file result=PASS latest result=PASS
PASS T12g latest.json lean_toolchain / mathlib_rev match the model — latest toolchain=4.36.0 model=4.36.0 latest mathlib=fc4f59e577fe model=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 4 statements, 4 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']

RESULT: ALL TESTS PASS


=== test_prototype.py generated-prototype-v10.html ===
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v10.html model=mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 exactly 4 theorems with MN- IDs matching the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result wording; FAIL banner only when no proof still claims verified; footer note iff not PASS) — footer shows PASS — run-20261205T223445228269Z.json (2026-12-05T22:34:45.228119+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS

RESULT: ALL CHECKS PASS


=== test_verify_pipeline.py ===
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 66 tests in 2.032s

OK


=== check_committed_html.py ===
latest.json: PASS — run-20261205T223445228269Z.json (2026-12-05T22:34:45.228119+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v10.html model=mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 exactly 4 theorems with MN- IDs matching the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result wording; FAIL banner only when no proof still claims verified; footer note iff not PASS) — footer shows PASS — run-20261205T223445228269Z.json (2026-12-05T22:34:45.228119+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v10.html matches the model and latest.json.


=== query_model.py ===
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)

Totals: 4 theorems, 8 edges, 1 theorem→theorem edge(s)
QUERY OK: complete correct list for all 4 theorems and all 8 edges.


=== regenerate_chain.py --verify-only ===
chain (Cycle 8 (10 collections)): OK — 63 entries verify
anchor: OK — tip=5dda97330319 model tip=5dda97330319
```
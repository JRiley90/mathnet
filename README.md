# MATHNET — The Global Mathematical Intelligence Network

**Owner:** Jake Riley (UK) · **Operator:** Muse · **Creative engine:** Gemini · **Formal verification:** Lean 4 + Mathlib
**Status:** Stage 1 complete, Stage 2 MVP prototype building. **Spec FROZEN 5 Dec 2026 ~4:42pm** — no new features until the prototype exists and is tested.
**Spend:** £0. Nothing purchased, nothing published, no external communications.

## Scope (frozen, Jake's corrections 5 Dec 2026)

- **~5:12pm — World proofs only.** MATHNET's collection is PROVEN, CHECKABLE proofs from the ENTIRE WORLD — not from Jake's work. Jake's own work (NQE, EMO, CCA, Ingression, EVG, Synthetic Minds, his books) does NOT go in as collection records unless and until it independently meets the same bar as any other world proof (established literature + human review, per spec §5.2). The app is ONE PLACE where users can see ALL proven proofs and ALL information about them — five evidence dimensions, ancestry, alternative proofs, sources. Prototype check 5 Dec ~5:13pm: the only Jake-work record in the main collection was NQE Theorem 8.7, removed under Jake's 5:10pm D2 decision; no other Jake-work item is in there.
- **~4:38pm — Proven only.** MATHNET is ONLY for proven mathematical proofs. Open problems, conjectures and unproven claims are OUT — Riemann, P vs NP, Birch–Swinnerton-Dyer, Hodge, Navier–Stokes and all Frontier/conjecture material. If a record cannot be shown as proven, it does not go in.
- **~4:39pm — Five evidence dimensions, no Lean gate.** Established results with traceable proofs qualify; a theorem does NOT need a Lean formalisation. Five separate evidence dimensions on every proof page, never conflated: (1) established proof in recognised literature, (2) peer-reviewed publication, (3) formal Lean verification, (4) independent reproduction, (5) AI contribution to discovery or formalisation. Each shown present / absent / unknown. Credibility and provenance over database size — a small, fully traceable collection beats a large, unverified one.
- **~4:40pm — Proof Ancestry Timeline + three-way AI split (verbatim).** Every theorem page shows its ancestry timeline (definitions, lemmas, earlier theorems, in order established, dates/authors/sources where traceable; no invented links, no guessed dates; unknown stated plainly). AI split: AI discovery — the AI genuinely helped establish a previously unknown mathematical result. AI formalisation — the AI translated an existing mathematical result or proof into a formal system. AI verification — the AI system independently checked an existing formal proof or result. Fundamentally different achievements — never conflate them. AI formalisation is never presented as discovery.
- **~4:42pm — Freeze.** No feature expansion until a working prototype exists.
- **Frozen distinctions (baked into the spec):** (1) Discovery order is NOT logical dependency order — the Ancestry Timeline shows them separately. (2) Alternative proofs are preserved — no single definitive ancestry; each proof route has its own timeline and evidence dimensions.

## Files

- [01-research-feasibility.md](sandbox://workspace/commercial/mathnet/01-research-feasibility.md) — Stage 1 research: competitor audit (Mathlib, arXiv, MathWorld, ProofWiki, Metamath + others), datasets and licences, £0 cost assessment, 7 risks. Verdict: feasible at £0 as a small static-first proven-only prototype; not feasible at £0 as a live Lean service or Mathlib/arXiv rival.
- [02-technical-specification.md](sandbox://workspace/commercial/mathnet/02-technical-specification.md) — FROZEN technical spec: canonical data model (11 entity types, MN- IDs), verification architecture, 11-status taxonomy, proof-page design, Levels 1–6 pathways, MVP record schema.
- [03-lean-test.md](sandbox://workspace/commercial/mathnet/03-lean-test.md) — Lean test record. **LEAN RUNS: Lean 4.36.0, Lake 5.0.0, elan 4.4.0.** Real kernel-checked run 5 Dec 2026, exit 0: `2+2=4` (rfl), `3 ∣ 12` (decide), `a+b=b+a`, `1+2+3=6`; lake build 11/11 jobs, exit 0. Mathlib: attempted, NOT completed (fetch still running at spec freeze) — untested, not claimed.
- `lean-test/` — Test.lean + Lake project (`leantest/`).
- MVP prototype — Muse web artifact "MATHNET — Mathematical Intelligence Network" (slug `mathnet-mathematical-intelligence-network`), building; card to be presented when the build lands. No public link without Jake's approval.

## MVP collection (proven only, traceable) — now FOUR classical theorems

1. Euclid — Infinitude of primes (Elements Book IX, Prop 20, c. 300 BCE).
2. Irrationality of √2 (Pythagoreans / Euclid Elements Book X; date/author unknown where not traceable).
3. Sum 1..n = n(n+1)/2 (induction).
4. Pythagorean theorem (Euclid Book I, Prop 47).
5. ~~NQE Theorem 8.7~~ — **REMOVED from the main graph 5 Dec 2026 ~5:10pm (Jake's D2 decision, enforcement of spec §5.2).** Quarantined record only, in the audit/spec files: AI-verified (SymPy), awaiting human specialist review, NOT human-refereed, NOT Lean-verified. It returns only if it passes human review. Proposed frameworks stay proposed.

## Development ledger

| Item | Status | Evidence |
|---|---|---|
| Stage 1 research & feasibility | TESTED | 01-research-feasibility.md, 49 source links |
| Technical specification (frozen) | VERIFIED | 02-technical-specification.md, FROZEN 5 Dec 2026 |
| Lean 4 runs in environment | VERIFIED | 03-lean-test.md, Lean 4.36.0, exit 0, 5 Dec 2026 |
| Mathlib verification | VERIFIED (strong path, bounded) | 03-lean-test.md §6, 5 Dec 2026: VerifyClassics.lean (SHA-256 ad407d7b…c8bbf), all four classical theorems incl. Geometry iff for Pythagoras, Mathlib rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842, `lake env lean` exit 0 + `#print axioms` standard closure only; boundary: type-checked against pre-built .olean cache, upstream proofs not recompiled from source |
| MVP prototype (graph, search, proof pages, Levels 1–3, Lean demo) | TESTED (4 records) | Artifact `mathnet-mathematical-intelligence-network`, build **v5** (shipped 5 Dec 2026 18:51 UTC, live per `artifact.status`, not shared): generated from the relational model (`model/mathnet-model-v1.json`) via `model/build_prototype.py` — MN- IDs on cards/detail pages, 8 dependency edges incl. the first theorem→theorem edge (√2 → Pythagoras), 12 proof records, back-nav fix retained. Builder verified byte-identical to `generated-prototype-v5.html` by diff/md5/sha256 — **RESOLVED 5 Dec 2026 ~18:53 UTC (audit §20.8):** the live artifact was v5 all along; the on-disk export was stale (written 18:43 UTC, before the v5 edit). Re-exported and verified by direct SHA-256: both files 74,336 bytes, SHA-256 `0cf980e5…9328d`. The generator's "73,671 bytes" figure was wrong/stale and is struck. Click-through B3–B5 NOT performed live on v5 — Q1–Q5 undetermined; Journey Back scroll-position defect open (see audit §19) |
| Relational MN- data model (Step 1) | VERIFIED | `model/mathnet-model-v1.json` (4 theorems, 12 proofs, 5 formal proofs, 6 verification runs, 8 dependencies, 12 sources, 3 pathways) + `model/query_model.py` (QUERY OK) + `model/test_model.py` (ALL TESTS PASS incl. Two-Person, Two-Source Rule; sum only just, 2 parties) + `model/build_prototype.py` + `model/README.md`. D6 closed as recorded debt (audit §20) |
| GitHub persistence | VERIFIED (live) | Private repo https://github.com/JRiley90/mathnet — v0.1 snapshot pushed 5 Dec 2026 5:56pm (commit `5fc57230`, 10 files, 0 NQE mentions); v4 export pushed 5 Dec 2026 6:45pm (commit `95b118eb`). v5 model + export pushed 5 Dec 2026 ~6:53pm under Jake's blanket permission ("Get it all done") — see audit §20.8/§20.9 for the commit SHA. |
| Public launch / publishing | NOT STARTED | Needs Jake's separate approval |
| Commercial pricing | NOT STARTED | Research pricing/demand before fixing prices; never present projected revenue as actual |

**Fixes log:** audit §17 (5 Dec 2026 ~5:10–5:35pm) — D4 fixed, D2 NQE 8.7 pulled out, D1 erratum added, D3 strong path passed, credits verified, scope clarified to world proofs only (§16). **Audit §18 (5 Dec 2026 ~17:45–17:50pm) — Gemini cross-check fixes:** Pythagoras Geometry iff checked, stale Lean Centre replaced with VerifyClassics replay + axiom audit, log split (timestamp as metadata), sum switched to direct /2 form, √2/Pythagoras credits corrected, §6 verdict boundary restated, AI subagent disclosure added. **Audit §19 (5 Dec 2026 ~18:30–18:33pm) — hardening cycle:** Back-nav fix applied as build v4 (origin-aware Back labels); genuine live click-through NOT performed on v4 (inspection dee4a9e3, 0 observes/acts) — Q1–Q5 undetermined live, Q6 confirmed; new finding: Journey Back lands at top of page, not at originating level (v4.1 candidate); Gemini brief 002 written (`gemini-brief-002-best-app.md`, parent to launch); GitHub repo live (v0.1 pushed 5:56pm), v4 push NOT attempted pending explicit confirmation. **Audit §20 (5 Dec 2026 ~18:35–18:51pm) — Step 1 relational model:** `model/mathnet-model-v1.json` is now the single source of truth (4 theorems, 12 proofs, 5 formal proofs, 6 verification runs, 8 dependencies incl. first theorem→theorem edge √2→Pythagoras, 12 sources); query + test suite pass (incl. Two-Person, Two-Source Rule); prototype rebuilt as v5 from the generated HTML; D6 closed as recorded debt. Byte-count discrepancy resolved 5 Dec 2026 ~18:53 UTC (audit §20.8 — live artifact was v5 all along, on-disk export was stale; re-export verified byte-identical, 74,336 bytes, SHA-256 `0cf980e5…9328d`). v5 model + export pushed to GitHub under Jake's blanket permission (audit §20.9). Remaining: live click-through on v5, Back scroll fix, Gemini brief 002 reply.

## Known discrepancy (flagged, not hidden)

The research file (§Scope, "Five evidence dimensions") lists a different five-dimensions set (mathematical maturity, proof ancestry, AI discovery, formal verification, human verification) from the frozen spec §3.3 (literature, peer review, Lean, independent reproduction, AI contribution). **The spec is authoritative** per Jake's 5 Dec 4:39pm clarification; the prototype uses the spec's five.

## Hard rules

£0 spent. No purchases, subscriptions, publishing, or external communications without Jake's approval. No copyrighted material without rights. Do not commercialise Jake's existing research/IP. No invented customers, testimonials, theorem statements, authors, publications, dates, proofs, verification logs or statistics. Prices in £ first. Plain layman's terms.

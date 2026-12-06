# MATHNET Research Lab — Design & Integration Spec

**Status:** spec for the integration agent (Cycle 20 build). Data verified 6 Dec 2026 against the paper Doc *"From Grokking to Geometry: New Discoveries in Intelligence and Mathematics"* (id `1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs`).

**Data file:** `model/research-preprints.json` — 39 items (RL-001 … RL-039), each with `id`, `paper_ref`, `title`, `statement`, `statement_plain`, `proof_summary`, `verification` (`hand_proof_in_paper`, `lean_bundle`, `lean_details`, `empirical_checks`, `human_refereed: false`), `paper_location`, `notes`.

**Lean bundles:** `model/research-lab-lean/` — `grokking_geometry_proofs.lean` (as published in the Doc; **fails** at `ridge_whitening_numerator`, see RL-036), `grokking_geometry_proofs.REPAIRED.lean` (one-rewrite repair; compiles), `theorem331_proofs.lean` (compiles as published), `mathlib_suite_329_330.lean` (Mathlib-dependent; algebra sympy-verified, not type-checked). All bundles were extracted from code blocks inside the paper Doc — no standalone `.lean` files exist in Drive or the workspace.

---

## 1. Purpose and epistemic contract

The Research Lab publishes Jake Riley's own proved results from *From Grokking to Geometry* **so anyone can check them**. Every item is author-side work that has **not** undergone independent human peer review. The Lab is a quarantine, not a promotion: nothing in it may borrow credibility from MATHNET's established classical collection, and nothing in the classical collection may borrow from it.

Non-negotiable rendering rules:

- Every item displays its verification status **exactly** as recorded in the data file — including part-level qualifications (conditional parts, refined claims, falsified sub-claims). Never collapse a mixed-status theorem into a single "proved" badge.
- The words "proved", "verified", "established" must never appear for a Lab item without the standing qualifier that it is unrefereed author work. Preferred verbs: "the paper proves…", "the paper's check found…".
- Lean status chips must use the scoped wording in `lean_details` (e.g. "algebraic core machine-checked"), never a bare "Lean verified" for the whole theorem. Only RL-039's bundle covers its stated identities in full; RL-010/034/037/038 cover algebraic kernels; RL-036's bundle fails as published.
- Falsified sub-claims (RL-030 Part 2, RL-031 Parts 2–3, RL-037 Part 3 implication, RL-038 v1 Parts 1 & 3) stay visible on the card, labelled falsified. Hiding them would misrepresent the paper, whose falsification loop is part of its value.

## 2. Navigation and page structure

- **Nav label:** `Research Lab (Unrefereed)` — a top-level tab alongside the existing views (Explore / Mathematical Universe / Proof Journey / Lean Verification Centre). The word "(Unrefereed)" is part of the label and must never be dropped for space; on narrow screens it may wrap to a second line.
- **URL hash:** `#view=lab` (consistent with the Cycle 19 deep-linking scheme `#view=universe|explore|journey|lean`); per-item `#lab=RL-010` style deep links are welcome.
- **Page order:**
  1. Permanent banner (§3).
  2. Short intro paragraph: what this is, how it differs from the classical collection, how to check an item (link to §6 affordance). Two or three sentences, plain language.
  3. Status summary strip: counts **of Lab items only** (e.g. "39 preprints · 6 with Lean bundles · 0 human-refereed"). These counts must be visually and structurally separate from the hero/footer canonical counts (§5).
  4. Optional filters: by paper part (Section 1 / 2 / 3), by Lean status (compiled / present / none), by empirical status (confirmed / refined / mixed). Filters operate only within the Lab list.
  5. Item cards (§4), in paper order (RL-001 … RL-039).
  6. Footer note repeating the unrefereed status and pointing to the paper.

## 3. Permanent banner (non-dismissible)

Render at the top of the Lab view, always visible, no close button, no collapse. Exact text:

> **AUTHOR'S RESEARCH PREPRINTS — NOT HUMAN-REFEREED.** These results are from Jake Riley's working manuscript 'From Grokking to Geometry'. They are strictly separated from MATHNET's established classical collection and have NOT undergone independent human peer review. They are published here so anyone can check them.

Style: visually distinct from canonical-collection surfaces (e.g. amber/warning treatment consistent with the app's existing banner policy for non-PASS states), readable at 390px, `role="note"` with an accessible label. The banner must also appear (in short form: "Research Lab (Unrefereed) — not human-refereed") anywhere a Lab item is linked from outside the Lab view — though by §5 no such links should exist.

## 4. Item card layout

Each card shows, in order:

1. **Header:** `paper_ref` (e.g. "Theorem 3.2") + `title`; small "Research Lab · Unrefereed" tag.
2. **Plain-language line:** `statement_plain` (one sentence).
3. **Statement:** `statement` in full. Maths is plain-text with Unicode (Σ, ≤, ⊥, subscripts as `_{...}` where the paper uses them); render in a readable serif/mono mix consistent with proof pages. Do not truncate; long multi-part statements may use a "Show full statement" expander only if the full text is one tap away and the expander defaults are honest (nothing hidden that changes meaning — part statuses must be visible without expanding; see chip row).
4. **Verification chips** (always visible, derived from `verification`):
   - `Hand proof in manuscript: Yes` (all 39 items) — wording: "Hand proof in manuscript".
   - `Lean bundle: <status>` where status ∈ {`Compiled — algebraic core`, `Compiled`, `Present — does not compile as published`, `None`}. Map from `lean_bundle`: RL-010/034/037/038 → "Compiled — algebraic core"; RL-039 → "Compiled"; RL-036 → "Present — does not compile as published"; all others → "None". The chip must link/expand to `lean_details`.
   - `Empirical checks: <short status>` — derive a 2–4 word label from `empirical_checks` (Confirmed / Refined / Mixed / Falsified in part); full text in the expandable detail.
   - `Human peer review: None yet` — on every card, no exceptions.
5. **Proof summary:** `proof_summary` under a "How the paper proves it" heading.
6. **Checks detail:** `empirical_checks` under "What the paper's checks found" (omit the heading only if the field is null; currently every item has checks or an explicit "no dedicated check" note).
7. **Caveats:** `notes` under "Caveats & part statuses". For mixed-status items (RL-003, 012, 016, 020, 021, 023, 024, 025, 029, 030, 031, 032, 033, 035, 036, 037, 038, 039) this section carries the part-level truth and must not be collapsed by default on desktop; on narrow screens it may collapse only with the part-status chips still visible.
8. **"How to check this" affordance** (§6).
9. **Source line:** `paper_location` + "From Grokking to Geometry" + Doc link (https://docs.google.com/document/d/1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs/edit).

Accessibility: cards are articles with heading hierarchy; chips are text, not colour-only; expanders are buttons with `aria-expanded`; the Lab list must be keyboard-navigable consistently with MN-BL-08 patterns.

## 5. Segregation rules (hard)

1. Lab data lives **only** in `model/research-preprints.json`. It is never merged into `model/mathnet-model-v1.json`, never assigned MN- ids, never entered into the revision chain.
2. Lab items never appear in: hero counts ("N established proven results"), footer data-model counts, Explore, Mathematical Universe graph, Proof Journey, Lean Verification Centre, search results for the classical collection, or any "theorems/proofs/verification runs" total. The generator must treat `PREPRINTS` as a disjoint dataset.
3. No edges/links from canonical records to Lab items or vice versa. (Lab items may reference each other by RL-id in prose, e.g. "resolved by RL-036".)
4. The classical collection's counts, R-checks, and chain are computed exactly as before; adding the Lab must leave `generated-prototype-v*.html` canonical regions byte-identical except for the new Lab view/nav.
5. The quarantined material (see §7) appears nowhere in the app, including the Lab.

### R17 guard spec (new test in `test_prototype.py`)

R17 asserts, on the generated HTML + both JSON files:

- **Disjointness:** the set of Lab item ids (`RL-*`) is disjoint from canonical theorem/proof/edge/level ids (`MN-*`); no canonical record references an RL id and no Lab item references an MN id.
- **Counts exclude preprints:** hero/footer count strings equal the canonical model counts (existing R12 derivation) and contain no Lab-derived numbers; the Lab status strip numbers equal counts computed from `research-preprints.json` alone.
- **Banner present:** the exact banner text of §3 appears in the Lab view; the nav label contains "Research Lab (Unrefereed)".
- **Per-item honesty:** every Lab card region contains "Human peer review: None yet" (or the chip text) and its `paper_ref`.
- **Quarantine:** Lab data + Lab HTML region contain **no** match for the regexes `/\bNQE\b/`, `/Theorem\s+8\.7\b/`, `/Jensen\s+stability/i`, `/Theorem\s+8\b/`. **Do not** implement these as bare substring scans: measured values such as "78.7%" (RL-024) contain the substring "8.7" legitimately, and "Jensen's inequality" / "Jensen denoising" (RL-014, RL-015) are classical mathematics that must remain. R2 (canonical collection) is unchanged and continues to scan canonical records + scope_note exactly as before; R17 is the Lab-scoped counterpart.
- **Lean-status truthfulness:** for each item, the rendered Lean chip text matches the mapping in §4 from `lean_bundle`; RL-036's card must contain "does not compile as published".
- Break-test R17 the usual way (inject an RL id into a canonical record; drop the banner; flip a chip; insert a quarantined token) and record the catches in the cycle log.

## 6. "How to check this" affordance

Each card ends with a compact "How to check this" block listing exactly what an independent checker needs:

- **Paper:** section reference (`paper_location`) in *From Grokking to Geometry* (Doc link). The proof is in that section; theorem statements and their Checks are adjacent.
- **Lean (where present):** bundle file name + declaration names + the one command `lean <file>.lean` (Lean 4.36.0, no Mathlib needed for the two pure-core bundles; the Mathlib suite needs a Mathlib checkout). State the scope limit in one line ("checks the algebraic core; the Gram-matrix setup is hand-proved in §3.3"). For RL-036, state the known failure and the one-rewrite repair, and link both files.
- **Empirical checks:** the paper's Check names/scripts as recorded in `empirical_checks` (e.g. `check328_v4_ridge_zlift.py`); note that checks are read-only analyses of saved Experiment 1 checkpoints (split seed 123) — a checker needs the checkpoints/results JSONs named in the paper, which are not bundled in the app.
- **What would falsify it:** where the paper pre-registered falsifiers, the card's checks detail already records outcomes; the affordance should say "the paper's Check X states its falsifiers in advance — see §X" rather than inventing new ones.

Offer the Lean files for download/copy from the card (the app is static; embed the file text in a `<pre>` with a Copy button, consistent with the Cycle 19 Copy-Lean pattern, or link to the repo copies under `model/research-lab-lean/`).

## 7. Excluded items (with reasons)

Verified against the paper Doc on 6 Dec 2026. "Excluded" means: not in `research-preprints.json`.

| Item | Reason |
|---|---|
| NQE Theorem 8.7 (Jensen stability bound) | **Quarantined by Jake (5 Dec 2026)** until human review; SymPy-only verification. Must not appear in the app in any form (R2/R17). The paper's Figure 10 caption is its only Doc-body trace. |
| NQE Theorems 8.2.1, 8.2.2, 8.3.1, 8.3.2, 8.1, 8.5, 8.6 | Listed in Part II contents by number only; **statements and proofs are not in the Grokking Doc body** (they live in the NQE manuscripts). Lab rule: only items whose statement was found in the paper. See Open Questions. |
| CCA frozen v1.9.3 pair verification | A software verification record (verify_all 14/14, SHA256SUMS 31/31, Gate 3 PASS), not a proved theorem; Gate 4 remains BLOCKED. Not Lab material. |
| EMO Theorem 5.1 | DRAFT/CONDITIONAL with open gaps G1–G6/C1–C3 (paper states this explicitly). Not proved. |
| NQE c_3 = 5/3 | Conditional (paper: NOT in this paper). |
| Findings 1.1–1.6 | MEASURED empirical findings (1.3 falsified as stated, 1.4 open, 1.5 measured/falsified) — experimental results, not proved theorems. Jake's directive was "the ones I have proved". |
| §1.5.3, §1.5.4, §1.5.5 | MEASURED — REFINED, not confirmed. Measurements, not proofs. |
| §2.5 Backbone-Only Platonic Alignment (Principle) | MEASURED principle; its mechanism is proved as Theorem 3.1 (RL-009), which is included. |
| §3.4 Universal Spectral Anti-Intermodulation Packing | MEASURED; the original multi-task interpretation is WITHDRAWN in the paper; mechanism labelled CONJECTURE; pigeonhole-boundary transition OPEN. Theorems 3.17/3.19 cite it as a measured premise (noted on their cards). |
| §4 Spectral Alignment Depth | A reporting standard (definition/proposal), not a proved result. |
| §5 Task-Frequency Interference | LABELLED HYPOTHESIS, one measured instance. |
| Track 9 Context-Keyed Superposition | Corpus measurement (n = 5,726), not a proved theorem. |
| §6 Experiments 2–8 "exact arithmetic foundations" (music commas etc.) | Standard known arithmetic stated as background for queued experiments; not claimed as new results. |
| Theorem 9.3 (Doc L842) | Reference-list artifact (Appendix D citations), not a result of the paper. |
| Conjecture 3.15-S | Labelled conjecture in the paper; recorded on RL-023's card as conjecture, not as proved content. |
| Gemini's 9 proposed items | All 9 verified present and included (as RL-001, RL-002, RL-009, RL-010, RL-007+RL-008, RL-011+RL-013, RL-025+RL-026, RL-028+RL-029, RL-036+RL-039). Gemini's pairing "3.5 & 3.7" skipped Theorem 3.6 (RL-012), which exists and is included. No Gemini item was excluded. |

## 8. Verification summary (6 Dec 2026 pass)

- **Paper inventory:** 39 proved items included (3 propositions, 3 exact-calculation results, 33 theorems incl. 3.10B/3.10C and the adjudicated 3.30). Every statement was located in the Doc; part-level statuses transcribed from the paper's own labels and Check verdicts.
- **Lean:** `theorem331_proofs.lean` compiles as published (exit 0; axioms [propext, Quot.sound]). `grokking_geometry_proofs.lean` fails as published — exactly one unsolved goal in `ridge_whitening_numerator` (h2 rewrite chain); all other 7 declarations compile; one added `Int.mul_add` rewrite repairs the file (axioms [propext, Quot.sound] throughout; no sorry, no custom axioms anywhere). The paper itself records that the bundles were never compiled when written (no toolchain on that machine) — this pass is their first compilation. Mathlib suite (4 Rat identities): not type-checked (Mathlib dependency); all four verified symbolically (sympy).
- **Spot arithmetic recomputed:** Uniform-Gauge Null (0.0959 / 0.1511), 3.452 ceiling, §1.5.1 cosine drops, Theorem 3.19 floors (45/529, 1519/12167, 89/529, 132/23) — all exact.
- **Hand-proof spot verification:** Propositions 1.1, 1.2 and Theorems 3.1, 3.2 proofs re-derived/checked in this pass. Remaining hand proofs are recorded as the paper presents them (several carry "verified by Muse" AI-verification timestamps from the paper's loop); full independent refereeing is precisely what the Lab invites and what has not yet happened.
- **Honest limits:** empirical Checks were not re-run in this pass (they need the Experiment 1 checkpoints); their outcomes are transcribed from the paper, including every REFINED/FALSIFIED verdict. Lean coverage is algebraic kernels, not full formalisations, except as scoped per item.

## 9. Open questions for Jake

1. **NQE 8.1–8.6 in the Lab?** They are listed as proved in the paper's Part II but their statements/proofs live in the NQE manuscripts, not the Grokking Doc. Including them needs: (a) statements sourced from the NQE manuscripts with their own verification pass; (b) a ruling on the app guard — 8.7/Jensen-stability stay out regardless, but the label "NQE" for 8.1–8.6 would need R2/R17 wording agreed; (c) their SymPy/AI-verification status stated per item. Recommendation: a separate verification pass before any inclusion.
2. **Measured findings in the Lab?** Findings 1.1–1.6 and §§1.5.3–1.5.5, 2.5, 3.4 are excluded as measurements, per "the ones I have proved". If Jake wants a clearly-labelled "measured results" shelf in the Lab, it can be added as a separate sub-section with MEASURED chips — never mixed with proved items.
3. **Repair the Doc bundle?** `grokking_geometry_proofs.lean` as published fails to compile (one missing rewrite). Recommendation: fold the one-line repair into the Doc (Gemini's turn) so the paper's bundle compiles end-to-end; until then the Lab ships both files with the failure stated.
4. **Checkpoint availability:** the empirical Checks need Experiment 1 checkpoints/results JSONs for full re-checking. Should those be published alongside (repo/Drive) so "ready to be checked by anyone" covers the empirical half too?
5. **Lab ordering/grouping:** paper order is the default. Alternative: group by arc (gauge/CKA arc §§1–3.4; denoising arc §§3.5–3.18; Main/Cayley arc §§3.19–3.31). Paper order recommended — it matches the source a checker reads.

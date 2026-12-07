# WS-H Research Lab Completeness Re-Check — MATHNET Cycle 23

**Verdict: COMPLETE-WITH-EXCLUSIONS.** Every proved item in the paper Doc
is in the Research Lab (39 items), or is excluded for a documented reason
that this re-check re-confirms against the current Doc text. **No genuinely
missed proved item was found; no additions are proposed this cycle.**

Counts: Doc items inventoried **71** = Lab **39** + excluded/accounted
**32** + missing **0** (see `item-inventory.md` for the per-item mapping
and counting convention).

## 1. Fresh export (Task 1)

- Method: per the Google Drive connector doc ("Never run `drive files
  export` … for a Google-native file"), the Doc was read through the
  Google Docs connector (`docs documents get`, `includeTabsContent: true`)
  and the text extracted structurally to `paper-doc-export.txt`. Raw JSON
  kept as `paper-doc-raw.json`; Drive metadata as `doc-meta.json`.
- Doc: "From Grokking to Geometry: New Discoveries in Intelligence and
  Mathematics" (`1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs`).
- **Modified time: 2026-12-02T19:49:35.636Z** (version 318). This is the
  same 2 Dec 2026 state the Cycle 19 Lab build was verified against —
  **the Doc has not changed since Cycle 19.** Internal evidence agrees:
  the latest Doc-internal timestamps are 2 Dec 2026 (last handover
  7:48pm, export L1157). No new proved items exist to flag.
- Export: 321,461 bytes, 314,367 chars, 52,102 words, 1,159 lines
  (1,158 paragraphs + 1 section break), SHA-256
  `711f31d5ded13c3216bb98d02f0592b792d7a637c52f2f991a371ff3f8338189`.
  (The Doc-internal "36,447 words" note at L751 predates the §3.30/§3.31
  folds and counts differently; Drive modifiedTime is the authority.)
- **Tables:** the structural JSON contains **zero table elements**
  (1,158 paragraphs, all NORMAL_TEXT; 0 tables, 0 TOCs, no
  headers/footers/footnotes). Consistent with the Doc's own rule (L14:
  "no Markdown tables"). There are therefore no table regions that could
  hide proved items. 40 inline images (figures) export as
  `[IMAGE:…]` placeholders; all figure captions are text paragraphs and
  were included in the grep sweeps (see §4).
- Equations: maths is plain Unicode text in textRuns (no equation
  elements), so the text export is faithful for statement/proof content.

## 2. Inventory (Task 2)

Full mapping in `item-inventory.md`: §A = 39 Lab items with part-level
statuses and export line locations; §B = 32 excluded/accounted items with
reason categories and evidence lines; §C = open/conjectured material.

Sweeps run over the export: `Theorem/Proposition/Lemma/Corollary/Result/
Conjecture` headings; `PROVED` (all occurrences inspected); `Proof:`,
`Proof (checked by hand)`, `Q.E.D.`, `∎` (none present — proofs are
inline); Findings 1.1–1.6; §§1.5.x, 2.x, 3.x, 4, 5, 5.4, 6; NQE/8.x/
Jensen-stability/Figure 10; Track 9; Appendix C/D; figure captions.

## 3. Cross-check of the 39 RL items (Task 3)

- **All 39 `paper_ref`s locate in the Doc** at the lines in
  `item-inventory.md` §A (headings verified individually; §1.5.1/§1.5.2/
  §2.3 use plain "1.5.1"-style numbering in the Doc vs "§" in the Lab
  data — same items, L112/L113/L498).
- **Part-level honesty flags all still accurate** against current Doc
  text (Doc unchanged, so no drift is possible; each flag was re-read
  against its Doc heading/body anyway). Spot confirmations:
  RL-003 SGD OPEN (L72); RL-012 Part 1 conditional on linear-difference
  encoding (L198); RL-016 decomposition CONFIRMED + bias hypothesis
  FALSIFIED (L215); RL-020/021/022 Part 2 conditional (L231/L237/L241);
  RL-023 Conjecture 3.15-S separate (L245–L246); RL-024 Part 3
  conditional (L250); RL-025 Part 3 conditional on §3.4 (L261);
  RL-030 Part 2 "does NOT hold identically" (L325); RL-031 Part 2 sd
  ~4.8× wrong + Part 3 FALSIFIED (L339, L353); RL-032 Part 2 model
  premise explicit (L363) and recorded as conditional in RL-032 notes;
  RL-033 Part 2 Gaussian-conditional (L382); RL-035 Part 3 lift
  conditional (L417); RL-037 Part 3 implication FALSIFIED (L459);
  RL-038 falsified/surviving split matches canonical verdict (L485) and
  tail audit (L1046); RL-039 Part 3 CONDITIONAL (L1109).
- Spot numbers re-verified in Doc text: §2.3 nulls 0.0959 / 0.1511
  (L500, L504); §1.5.1 drops 0.002097… (L112); Thm 3.19 floors
  45/529, 1519/12167, 89/529 (L285, spaced "45 / 529" in Doc);
  3.452 ceiling (L378 area). All match RL-004/006/027/033 records.
- **Lean bundles unchanged** (existence + SHA only; not recompiled, as
  instructed — nothing indicates change):
  - `grokking_geometry_proofs.lean` — 1efdb09e… (as published; fails at
    `ridge_whitening_numerator`, per RL-036)
  - `grokking_geometry_proofs.REPAIRED.lean` — 22974f4d…
  - `theorem331_proofs.lean` — de58d89e… (compiles as published, RL-039)
  - `mathlib_suite_329_330.lean` — 9920d509… (Mathlib-dependent,
    sympy-verified only)
  All declaration names cited in RL `lean_details` (rank2_circle_*,
  sign_even_odd_orthogonality, v4_parseval_identities,
  ridge_whitening_numerator, shortfall_odd_odd_lift_identity,
  hebbian_baseline_shift_identity, exact_6cell_interpolation,
  thm329_*, thm330_*) are present both in the Doc export and in the
  bundle files. Lean status distribution in data: 5 compiled
  (RL-010/034/037/038/039), 1 present_not_compiled (RL-036), 33 none —
  matches spec §4 mapping.
- Two cosmetic notes for the coordinator (not gaps, no action required):
  1. RL-039 `paper_location` says "Part I, §3.31", but the Doc has no
     canonical §3.31 heading — Theorem 3.31 lives in the 2 Dec tail
     block (L1077–L1159) after the canonical §3.30 fold (L465). The item
     is fully locatable; only the location string is loose.
  2. RL-038's statement covers the Pure-Memorizer √(2/3) corollary in
     substance (item (2)) and names its kernel in `lean_details`, but
     does not name the corollary in the statement text. Optional polish.

## 4. Exclusions re-confirmation (Task 4) — one line each, with evidence

- **NQE 8.1, 8.2.1, 8.2.2, 8.3.1, 8.3.2, 8.5, 8.6:** statements/proofs
  absent from Doc body — the only body trace is the number-only Part II
  listing at L43 ("Part II contains: NQE Theorems 8.2.1, 8.2.2, 8.3.1,
  8.3.2, 8.1, 8.5, 8.6 and 8.7 (AI-verified, NOT human-refereed)…");
  Part II body (L568+) contains only §5.4, §6 and appendices. Correctly
  excluded; manuscript sourcing + Jake's decision still required (not
  proposed this cycle, per brief).
- **NQE 8.7:** quarantine holds — appears in Doc only as Figure 10
  caption (L656, "NQE Theorem 8.7: the explicit Jensen stability
  bound"); **absent from Lab data**: regex scan of
  `research-preprints.json` gives `\bNQE\b` 0, `Theorem\s+8\.7\b` 0,
  `Jensen\s+stability` 0, `Theorem\s+8\b` 0 (sole "8.7" substring is
  "78.7%" in RL-024, legitimate per spec R17 note).
- **CCA pair verification:** L43 records it as a software verification
  (verify_all 14/14, SHA256SUMS 31/31, Gate 3 PASS) with Gate 4 BLOCKED
  (L612) — not a proved theorem; correctly excluded.
- **EMO Theorem 5.1:** DRAFT/CONDITIONAL with open gaps G1–G6/C1–C3
  (L44, L612, App C L626); no statement/proof in body; correctly
  excluded.
- **NQE c_3 = 5/3:** conditional, "NOT in this paper" (L44); correctly
  excluded.
- **Findings 1.1–1.6:** all MEASURED (1.3 FALSIFIED as stated, 1.4 OPEN,
  1.5 MEASURED/FALSIFIED) — L86–L105; correctly excluded as
  measurements, not proofs.
- **§§1.5.3–1.5.5:** MEASURED — REFINED, not confirmed (L114–L116);
  correctly excluded.
- **§2.5:** MEASURED principle (L506); its mechanism is Theorem 3.1 =
  RL-009, included; correctly excluded as a separate item.
- **§3.4:** MEASURED, multi-task siloing interpretation WITHDRAWN,
  mechanism CONJECTURE, pigeonhole boundary OPEN (L180, L189–L191);
  correctly excluded. Theorems 3.17/3.19 citing it as a measured premise
  is noted on RL-025.
- **Theorems 3.3 / 3.4:** do not exist — zero occurrences of
  "Theorem 3.3"/"Theorem 3.4" in the export; §3.3 holds Theorem 3.2,
  §3.4 holds the packing measurement.
- **§4:** reporting standard/definition (L527, L535), §5 LABELLED
  HYPOTHESIS (L543), §6 protocols LOCKED/QUEUED with CONJECTURE
  predictions (L578–L604), Track 9/§5.4 MEASURED corpus result
  (L570–L574), Conjecture 3.15-S labelled conjecture (L246) — all
  correctly excluded.
- **"Theorem 9.3":** Nielsen & Chuang citation in Appendix D (L630) —
  reference-list artifact, correctly excluded.

## 5. Missing-item hunt (Task 5)

Every Doc unit with proof text present was mapped. Candidates assessed
and found **not** to be missed items:

1. **§6 Exp. 2 "Exact mathematics (PROVED)" (L584)** — Pythagoras
   identity, sphere condition, Householder preservation. Standard
   identities stated as protocol background; the same content is proved
   as Theorem 2.6 (RL-007, L511). Not a new result; correctly excluded.
2. **§6 Exp. 3 "Exact arithmetic foundations (PROVED)" (L588)** —
   Pythagorean/syntonic commas, diesis. Standard known arithmetic,
   explicitly spec-excluded. Not missed.
3. **Thm 3.1 "Implication (PROVED)" (L162)** — direct interpretive
   consequence of RL-009's weight formula; no separate proof. Covered
   in substance by RL-009.
4. **Corollary (Zero-Preference, L782) and Pure-Memorizer √(2/3)
   Corollary (L833)** — both inside the Theorem 3.30 draft texts;
   covered by RL-038 adjudicated items (3) and (2) respectively
   (ablation E[M_flip]=0; held-out anti-correlation + named Lean kernel).
5. **§4.3 Whitened CKA / Gavish–Donoho threshold (L531–L533)** — cited
   standard diagnostic method, part of the §4 standard; no new proof
   claimed.
6. **Figure captions** — swept: only Figure 10 (8.7 quarantine trace,
   L656) and architecture/data figures referencing already-mapped
   sections. No proved item hides in a caption.
7. **Appendix C** — every entry labelled OPEN/HYPOTHESIS, including the
   φ_M ERR-freedom lemma "which could NOT be proved" (L626). Nothing
   proved is hiding there.

**Result: missing K = 0. No `proposed-additions.json` is produced** —
there is no genuinely missed proved+locatable item to draft. (Per brief,
NQE 8.1–8.6 are not proposed: they need manuscript sourcing + Jake's
decision first.)

## 6. Counts & integrity (Task 6)

- `model/research-preprints.json`: **39 items**, ids RL-001…RL-039
  sequential; `_meta.item_count` = 39.
- `human_refereed`: **false on all 39** (0 true). `hand_proof_in_paper`:
  true on all 39.
- Banned-token scan clean (see §4): `\bNQE\b`, `Theorem 8.7`,
  `Jensen stability`, `Theorem 8` all zero matches.
- SHA-256 of `research-preprints.json`:
  `69b1d29ffd40bff56f73c10e5f9795b9eb7a2574b92609a4019d083674dd6778`
  — **unchanged** from Cycle 19 (`69b1d29f…`). No model files were
  edited by WS-H.

## 7. Honest limits

- Export fidelity: text extraction from the Docs API is exact for
  paragraphs/textRuns; the 40 figure images themselves were not
  inspected pixel-wise (captions, which carry all textual claims, were).
  No tables/equations/footnotes exist to be dropped.
- This re-check verifies **completeness and transcription honesty**
  (every proved item present, part-level flags matching the Doc). It
  does not re-referee the hand proofs or re-run empirical Checks (they
  need Experiment 1 checkpoints) — that remains, by design, the
  independent checking the Lab invites. Lean bundles were checked for
  existence/SHA/declaration presence only, not recompiled.
- "Proved" throughout means "proved in the paper as labelled there";
  all 39 items remain unrefereed author work (`human_refereed: false`).

## Files produced (all under `cycle23-work/ws-h/`)

- `lab-recheck-report.md` — this report (main deliverable)
- `paper-doc-export.txt` — fresh Doc export (SHA above)
- `item-inventory.md` — per-item Doc → Lab mapping (71 items)
- Supporting evidence: `paper-doc-raw.json` (Docs API response),
  `doc-meta.json` (Drive metadata incl. modifiedTime)
- Not produced (by design): `proposed-additions.json` — no missed item
  found.

# MATHNET Cycle 24 — build log

Cycle 24 runs as small shippable increments (Jake, 7 Dec
2026 ~12:11am): each finished piece goes live alone after
audit + checks. Increment 1 is Jake's ownership +
open-contributions directive (7 Dec 2026 ~10:46am):
MATHNET is Jake Riley's property — no stealing, copying,
duplicating or editing — while anyone may view it and
submit new proofs, admitted only if real and verified at
the full bar. Gemini built the increment in the shared
Doc ("CYCLE 24 — INCREMENT 1 BUILD", 7 Dec 2026 ~3:30pm
GMT); Muse integrated, verified, and packed it on disk.
Disk only — the parent handles Gemini's verdict turn,
upload, CI, live check, and deploy.

Evidence labels: VERIFIED (checked on disk/live),
DERIVED (computed from verified inputs), REPORTED
(source-stated, not independently re-run), PROPOSED,
BLOCKED, FAILED.

## 1. Increment 1 — copyright/licence footer + proof submission channel — VERIFIED (disk)

### 1.1 What changed (generator + CSS + test-guard only)

Model and chain untouched: `model/mathnet-model-v1.json`
SHA-256 `840b59db684db8fa4929c22f1bd140160efc80dcd5ddb3eb0e1af93b5bfb3ac1`
and `model/chain-anchor.json` SHA-256
`111cd7e4bba68cee7a78cfb3d75127039b5757707bd944b82d92bbedbeabba7a`
are byte-identical before and after (recomputed). No
regeneration, no `VerifyClassics.lean` edit. 34 theorems,
status bar unchanged (34 / 5.0 of 6 / 77).

- **Footer legal block** (`model/build_prototype.py` step
  12c): Gemini's `.footer-legal` HTML inserted inside
  `<footer>` immediately after the derived `Data model:`
  paragraph (before the latest-Lean-run line). The Data
  model paragraph itself is unaltered and unduplicated —
  R7 reports `'Data model:' paragraphs=1`. Copy verbatim
  from Gemini §1: © 2026 Jake Riley, all rights reserved;
  viewing/learning free for personal non-commercial study;
  copying/scraping/duplicating/modifying/redistributing/
  mirroring/commercial reuse without prior written
  permission prohibited; explicit disclaimer that MATHNET
  does not claim ownership of the underlying theorems
  (public mathematics); Lean 4 / Mathlib under their own
  licences.
- **Contribute submission box** (`#contribute-submit`):
  Gemini's block inserted at the top of `#view-contribute`,
  directly after the Contribution Standards prose and
  before the four template cards. It links the exact live
  form URL
  `https://docs.google.com/forms/d/e/1FAIpQLScKvrLTCSO4Kquv_W-2bvOw7Z4BHNOQ4mrLXteFJCG-DqnbpA/viewform`
  (`target="_blank" rel="noopener noreferrer"`) and states
  the four terms: full-bar verification (sources checked
  live, proof read for gaps, Lean 4 type-check where
  possible, standard axioms, zero `sorry`); proven results
  only; credited by name; submitting transfers no
  ownership of MATHNET and grants non-exclusive permission
  to verify/record/publish with attribution.
- **Stale copy removed:** the old "Submitting today"
  paragraph ("MATHNET's public submission channel opens
  with its public repository — until then…") is replaced
  with a pointer to the live form at the top of the
  section (templates remain as preparation aids), so the
  section never contradicts its own form button.
- **CSS** (`model/cycle20.css`, appended): Gemini's
  `.footer-legal` / `.contribute-submit-box` /
  `.contribute-form-btn` / `.contribute-terms` block
  verbatim, plus a contrast comment recording the computed
  ratios. `.contribute-form-btn` introduces no colour
  override (layout/weight only); it inherits `.btn`.
- **Guard R29** (`model/test_prototype.py`, after R28d):
  Gemini's guard verbatim — footer needles (copyright
  line, free-viewing clause, no-copying clause,
  public-mathematics disclaimer), Contribute needles
  (exact form href, full-bar / proven-only / credit /
  no-ownership-transfer clauses), and the zero-affirmative
  "human checked" scan over footer, Contribute, and the
  full page. The `</section>` regex matched the real
  markup (verified on v23 before integrating: contribute
  region 4,048 chars ending at the section's own closing
  tag), so no regex adaptation was needed.
- **R24 extension:** `.btn` text-on-background pair now
  computed in both themes (base + hover alphas, composited
  over panel and page bg). Computed ratios: dark base
  10.16:1, dark hover 8.86:1, light base 5.14:1, light
  hover 4.97:1 — all ≥ 4.5:1. `.footer-legal` /
  `.contribute-terms` pairs (ink-dim on bg/panel, ink
  strong) were already R24 pairs: 9.53–17.74:1.
- **Version bump:** `OUT` → `generated-prototype-v24.html`;
  `test_prototype.py` and `check_committed_html.py`
  defaults bumped in lockstep; `run_all_checks.py` label
  updated to R0–R29. No-arg CI stays green by construction
  (workflow is no-arg since Cycle 17).

### 1.2 Truth-bar verification of Gemini's copy — VERIFIED

Checked line by line before integrating:

- Form URL exact (character-for-character vs the live
  form created 7 Dec 2026, formId
  `1xdujCTp9jhdpKnlFYBKkv0gzzFntzzBSOnivEogecSw`).
- Licence disclaims theorem ownership ("does not claim
  ownership of the underlying mathematical theorems…
  public mathematics belonging to no one") — no
  overclaim; third-party libraries left under their own
  licences; no registration/trademark claim made.
- Zero affirmative "human checked" in either block; the
  page's five pre-existing mentions are all negated
  ("does not yet say…", "do not label…", "still not…")
  and R29's full-page scan passes on the shipped build.
- R2 quarantine clean (R2 PASS, all six patterns 0).
- Submission terms match the live form's own description
  (verified at the full bar, credited by name, MATHNET
  belongs to Jake Riley, submitting transfers no
  ownership).
- The "Lean 4 type-check… zero `sorry` placeholders"
  wording matches the pipeline's enforced rule
  (sorryAx forbidden; standard axioms only).

### 1.3 Build and verification — VERIFIED

- v24: `model/generated-prototype-v24.html`, 1,603,764
  bytes, SHA-256
  `534895f9032770ac1d4fa5aff98bcac9f0306a80e59c538b4ace650182e6994c`.
- Generator's internal suite: ALL CHECKS PASS incl. new
  R29, R7 (`Data model:` paragraphs=1), R2 (0 matches),
  R24 (all pairs ≥ 4.5), R11 node --check OK (no JS
  changed this increment; R11 still ran).
- PRE-FLIGHT OK 7/7 (`run_all_checks.py --base-model
  cycle23-work/base-model-cycle22.json --base-anchor
  cycle23-work/base-anchor-cycle22.json`; anchor history
  OK, chain 296→422 continuity holds — model unchanged).
- R29 break-proofs (`cycle24-work/breakproofs/break_r29.py`,
  real suite run against mutated copies): **4/4 caught**,
  each failing R29 alone — R29-1 disclaimer stripped →
  "footer missing public-mathematics disclaimer"; R29-2
  form URL one character mutated → "Contribute section
  missing exact submission form href"; R29-3 "All proofs
  are human checked." inserted → "affirmative 'human
  checked' claim found in view-contribute; … in
  full-page"; R29-4 ownership clause stripped →
  "Contribute section missing no-ownership-transfer
  clause".
- Footer/Contribute rendering verified by direct
  extraction from the shipped HTML (legal block directly
  after the Data model paragraph; submit box directly
  after the standards prose; stale channel sentence
  absent; form URL occurs exactly once).

### 1.4 Deviations from Gemini's text

1. **R24 `.btn` pair added** (Gemini §3.2 made the R24
   extension conditional on a colour override;
   `.contribute-form-btn` has none, but the parent brief
   required the `.btn` contrast to be checked under R24,
   so the pair is now guarded explicitly — a
   strengthening, not a weakening).
2. **One extra stale-copy fix in the same section:** the
   "Offer independent verification" card said "L4 is
   empty for every theorem", which Cycle 23 made false
   (L4 present for the three community-certified
   landmarks). Reworded to "L4 is still empty for every
   locally verified theorem — only the
   community-certified landmarks carry independent
   machine re-verification." Same stale-copy class as
   Gemini's named sentence; no guard pinned the old text.
3. **Footer placement:** the legal block sits between
   the Data model paragraph and the latest-Lean-run line
   (Gemini: "immediately below the Data model paragraph";
   the latest-run line follows it). R29 guards presence
   inside `<footer>`, not adjacency to the latest-run
   line.
4. No other deviation: footer HTML, Contribute HTML,
   CSS rules, and the R29 guard are Gemini's verbatim
   (CSS gained only the contrast comment; the generator
   gained step-12c comments and a count assertion).

### 1.5 Honest limits

- Copyright/licence text is a notice, not a technical
  barrier: a public page's code can still be saved by a
  determined visitor (stated plainly to Jake 7 Dec 2026).
  Protection rests on copyright, the private source repo,
  and the verified evidence pipeline as the moat.
- No rendered-page/browser check was run by this agent
  (no DOM on the VM); layout of the new blocks is
  CSS-reasoned and contrast-computed. The parent's live
  test after deploy is the rendering authority.
- The submission form accepts responses now, but nothing
  is admitted without the full verification pass; the
  form itself performs no verification.
- `human_review_status` remains "unreviewed" for every
  theorem; "human checked" stays withheld.

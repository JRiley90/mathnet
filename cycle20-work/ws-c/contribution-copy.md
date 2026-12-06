# Contribution copy (ready to embed) — Gemini Part 2(f), transcribed

## Public standards copy (verbatim from Gemini Part 2(f))

> MATHNET Contribution Standards — High Bar, Public Trail.
> Anyone may propose a theorem, submit an alternative proof, challenge an existing proof, or offer independent re-verification. Every submission is evaluated against the same non-negotiable bar: (1) ≥2 independent, live-verifiable literature sources; (2) honest historical attribution (or "unknown" plainly); (3) a machine-checked formal proof in Lean 4 / Mathlib (or Isabelle/Coq) with zero `sorryAx` and standard axioms only; and (4) complete disclosure of any AI involvement. Conjectures, open problems, and unrefereed personal preprints do not enter the Established collection.

## 4 submission types (structured templates)

1. **Propose Theorem** — statement; ≥2 independent URLs; Mathlib declaration + commit; proposed dependencies.
2. **Submit Alternative Proof** — target `MN-THM` id; distinct route; literature source; step-by-step outline.
3. **Challenge a Proof** — target `MN-THM`/`MN-PRF` id; exact step or line number; specific logical gap or counterexample.
4. **Offer Independent Verification** — target `MN-FML` id; external machine/toolchain log or 2nd proof-assistant file + verifier identity.

## 6 pipeline states

- `PROPOSED` — Initial submission logged; never shown in Established counts or cyan graph.
- `UNDER_REVIEW` — Sources and statement checked against the Two-Source Rule and scope rules.
- `EVIDENCE_BUILDING` — Lean 4 formalisation (L3), computational checks (L5), and ancestry wiring in progress.
- `ESTABLISHED` — Generator-enforced gate passed (L1 + L2 + L3 green, `open_critical_challenges == 0`); earns the cyan glow.
- `UNDER_CHALLENGE` — Open critical challenge filed in L6; theorem shifts to amber warning state until resolved.
- `REJECTED` — Fails the bar; reason recorded permanently (no silent deletion).

## Wording adjustments (flagged)

- None to the public standards paragraph: transcribed verbatim, including "High Bar, Public Trail."
- Submission types and pipeline states: Gemini's parenthetical field lists and state definitions are reproduced as written; only list formatting (bold type names, em-dashes) was applied for embed-readiness. No semantic change.
- One consistency note for the coordinator (not a wording change): the ESTABLISHED state text says "L1 + L2 + L3 green" — under the Cycle 20 six-layer model the gate is L1+L2+L3 green AND L6.open_critical_challenges == 0, which the parenthetical already states; the two phrasings agree.

## Coordinator note (NOT public copy)

The GitHub repo is private, so v1 cannot offer live GitHub Issue pre-fill links to the public. Render the four submission types as copyable text templates (copy button + the field lists above) in v1. The public submission channel (public repo, form, email, or other) is Jake's decision — do not promise a channel in the public copy until he chooses one. The public copy above deliberately says "Anyone may propose…" without naming a channel; keep it that way until the channel exists.

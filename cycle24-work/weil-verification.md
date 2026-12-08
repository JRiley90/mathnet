# WEIL CONJECTURES — PRIMARY-SOURCE VERIFICATION

**Date of verification:** 8 Dec 2026 (Muse, read-only research; MATHNET model untouched)
**Claim under test (Gemini Part 3):** a LeanEval Comparator CI acceptance (10 Nov 2026) of a Weil
conjectures formalisation at `formal-arithmetic-geometry/weil-conjectures` (Liu/Merten et al.),
against Junyan Xu's statement.
**MATHNET gate:** admit only if verified against primary sources to the community-verified standard
(vetted statement, independent comparator/kernel check, standard axioms) — same bar as RH/FLT/Poincaré.

## VERDICT: ADMIT-READY (community-certified), with recorded caveats

Gemini's claim is **confirmed in every particular**: the repo exists, the authors are as named, the
statement is Junyan Xu's LeanEval problem, and LeanEval's own leaderboard records the solution as
**Accepted, 10 Nov 2026, Verification Passed — original CI run, first accepted solution**.

Admission must carry these honest labels (see §8): scope excludes the Betti-number comparison;
L3 is community-certified (LeanEval Comparator CI), not MATHNET-local; L4 machine re-verification
has thinner spots than RH (cache build, external-kernel run on an ancestor commit, proof bodies not
human-reviewed, CI log/issue not public).

---

## 1. The repository: formal-arithmetic-geometry/weil-conjectures

- **Exists, public:** https://github.com/formal-arithmetic-geometry/weil-conjectures
  (created 2026-07-23T04:18:32Z; default branch `master`; HEAD at verification
  `8323c3caafae4dda4627e2cd5cba7df8d8b5dc54`, updated 2026-11-22).
- **Authors (README):** Bin Dong, Nailin Guan, Jiedong Jiang, Ruochuan Liu, Christian Merten,
  Xiangyu Pan, Tingxiao Shi, Bin Wu, Edison Xie, Wei Yang. `formalization.yaml` lists the same
  nine minus Edison Xie; responsible maintainers: Guan, Jiang, Merten, Pan, Shi, Wu, Yang.
  "Most of the proof was written by AI agents (Anthropic Claude models), orchestrated and
  supervised by the authors." Development started July 2026; 12,000+ commits, mostly AI-authored;
  integration branch merged into `master` 2026-11-06; self-reported spend ≈ $80,000.
- **What it proves (README + `WeilConjectures/Statement.lean`, author Christian Merten):**
  for a smooth, proper, geometrically integral scheme X of dimension d over a finite field with
  q elements:
  1. **Rationality** (Dwork 1960): Z(X,t) rational — `AlgebraicGeometry.Scheme.zetaSeries_rational`
     (holds for any finite-type X).
  2. **Factorisation + functional equation** (Grothendieck 1965): Z(X,t) = (P₁⋯P₂d₋₁)/(P₀⋯P₂d),
     Pᵢ ∈ ℤ[t], Pᵢ(0)=1, P₀=1−t, P₂d=1−q^d·t; α ↦ q^d/α matches inverse roots of Pᵢ with P₂d₋ᵢ.
  3. **Riemann hypothesis** (Deligne 1974): inverse roots of Pᵢ have absolute value q^{i/2}
     under every complex embedding (integrality automatic from ℤ-coefficients).
  Headline: `AlgebraicGeometry.Scheme.weil_conjectures` (Statement.lean:95), predicates
  `IsWeilFactorization`, `WeilFunctionalEquation`, `WeilRiemannHypothesis` in
  `Comparator/Weil/Definitions.lean`.
- **Scope exclusion, stated in the source itself:** "Weil's fourth conjecture — … `deg Pᵢ` is the
  i-th Betti number of the associated complex manifold — needs singular cohomology of the
  analytification and **is not stated here**." (Statement.lean, module doc.) The formalisation
  covers three of Weil's four conjectures plus integrality/factorisation; the Betti comparison
  is absent. The hard part (Deligne's RH) **is** included.
- **Proof route:** ℓ-adic; étale/pro-étale six functors, Weil sheaves with ℚ̄_ℓ coefficients,
  Grothendieck–Lefschetz trace formula, Deligne's Weil II via Laumon/Katz Fourier transform.
  Builds on Mathlib (Andrew Yang et al.) + Joël Riou's localization branch.
- **LeanEval form:** `WeilConjectures/LeanEval/WeilConjectures.lean` contains the verbatim
  LeanEval statement, derived from the main theorem; Comparator challenge in `Comparator/`
  (`config.json` for the repo's own form, `config-leaneval.json` for the LeanEval form).

## 2. LeanEval acceptance — the record

Primary source: the Lean project's own leaderboard,
https://lean-lang.org/eval/problems/weil_conjectures/ ("Weil conjectures in terms of point counts"):

> **Accepted solutions — Claude Opus 5.5 and earlier Claude Opus models (human-orchestrated)**
> Submitter **@littlebin530** · **Accepted, Nov 10, 2026** · **Verification: Passed — original CI run**
> · Submitted via **GitHub issue #2179** · Result: **First accepted solution** · Source: Public when submitted.
> Production (self-reported): "Most proof code was written by Claude Code agents using Claude
> Opus 5.5 and earlier Claude Opus models, orchestrated and supervised by the project authors.
> The human authors supplied the statements, definitions, blueprint, pro[of architecture…]"

- This is the **only** accepted solution listed for the problem (count 1). Measurement data is
  "Unavailable: not-materialized".
- **Caveat (transparency):** GitHub issue #2179 is not publicly retrievable — `leanprover/lean-eval`
  issue 2179 returns 404 and issue search finds no matching public issue (LeanEval submissions are
  private-source with delayed release). The leaderboard entry is the public acceptance record;
  the underlying CI log is not public. This is thinner public evidence than RH's, and the record
  must say so.
- **Link repo ↔ accepted solution:** convergent primary evidence — the repo ships the verbatim
  LeanEval statement proved from its main theorem with `config-leaneval.json`; its
  `formalization.yaml` marks `LeanEval.AlgebraicGeometry.WeilConjectures.weil_conjectures`
  "proved … independently verified on 91ebbc09a7"; leaderboard production text matches the repo's
  automation record (Claude Code agents, human-supplied statements/blueprint); timing aligns
  (sorry-free development merged 2026-11-06; acceptance 2026-11-10). Submitter @littlebin530;
  repo authors include Bin Dong (identity not asserted beyond the handles/names as published).

## 3. What LeanEval/Comparator acceptance certifies

Comparator (leanprover/comparator, now `lake comparator` in Lean v4.35.0) guarantees, when the
check succeeds:
1. the solution theorems **prove the same statement** as the Challenge module;
2. they **use no more axioms than `permitted_axioms`**;
3. they are **accepted by the Lean kernel** (external kernels such as nanoda optional).

The Weil LeanEval config (`Comparator/config-leaneval.json` in the repo):
```json
{ "challenge_module": "LeanEvalWeil.Challenge", "solution_module": "LeanEvalWeil.Solution",
  "theorem_names": ["LeanEval.AlgebraicGeometry.WeilConjectures.weil_conjectures"],
  "definition_names": [], "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
  "enable_nanoda": false }
```
So the LeanEval CI acceptance = statement identity + axiom whitelist + **Lean-kernel** acceptance,
run on the benchmark's infrastructure (not the authors'). `enable_nanoda: false` — no second
kernel in the CI run itself (see con-ron below for the external-kernel evidence).

**Reconciliation note:** the repo's `formalization.yaml` says "(a full Comparator run has not
completed yet)" in its review notes. Read in context, that refers to the authors' own full run of
their in-repo challenge; LeanEval's leaderboard records its CI verification as passed on
10 Nov 2026. Both statements are recorded here; the admission rests on LeanEval's run.

## 4. Statement fidelity

- **Author:** Junyan Xu (GitHub @alreadydone), lean-eval PR #500, commit
  `4990f12e3debe7ecdd87bc5c53de49077c2a549b`, 2026-08-03. Commit history shows the statement was
  iterated in review ("strengthen conclusions", "switch to proper/complete and arbitrary finite
  base field", "idiomatic statement following Jacobian challenge") — i.e. vetted through the
  benchmark's PR process, by a statement author independent of the solution team.
- **Statement** (`LeanEval.AlgebraicGeometry.WeilConjectures.weil_conjectures`,
  LeanEval/AlgebraicGeometry/WeilConjectures.lean:37–47): for F finite, X smooth of relative
  dimension d, proper, geometrically irreducible over F, there exist multisets Aᵢ ⊂ ℂ with
  A₀={1}, point-count formula #X(E) = Σᵢ (−1)ⁱ Σ_{α∈Aᵢ} α^[E:F] for every finite extension E/F,
  Poincaré duality A₂d₋ᵢ = q^d/Aᵢ, invariance under all ℂ-automorphisms, and every α ∈ Aᵢ an
  algebraic integer with |α| = q^{i/2}.
- **Fidelity caveats (from the problem's own docstring):** point-count form; "This statement does
  not include the identities between sizes of the multisets and the Betti numbers of a complex
  variety…" X is proper, not required projective (correct generality for the Weil I form);
  multisets are existentially quantified, pinned only by the listed properties (which jointly
  encode rationality + functional equation + integrality + RH). The repo's own headline theorem
  is the stronger classical form (integer polynomials Pᵢ with P₀=1−t, P₂d=1−q^d t), from which
  the LeanEval form is derived — so the accepted statement is not a weakened substitute for the
  repo's claim; the repo proves more than the benchmark asks, minus Betti in both.
- **No fidelity dispute found:** no public challenge to the statement or the acceptance was
  located (web search 8 Dec 2026; disputes coverage is Axiom-focused, §7).

## 5. Axioms, sorry, native_decide

- `#print axioms` on all three main results (`zetaSeries_rational`, repo `weil_conjectures`,
  LeanEval `weil_conjectures`): **[propext, Classical.choice, Quot.sound]** only — audited on
  commit `91ebbc09a7`, re-run on master `2cf5ba93` (2026-11-06). Comparator whitelist enforces
  the same set in CI.
- **sorry:** main results `sorry_count: 0`. The repo contains 208 `sorry`s in total, all outside
  the dependency closure of the main theorems (a reachable `sorry` would surface as `sorryAx`
  in `#print axioms`; it does not). Definitions: `sorry_in_definitions: 0`.
- **native_decide etc.:** audit records no `native_decide`/`implemented_by`/`extern`/
  `skipKernelTC` on the main path. Master is `91ebbc09a7` ported to Lean v4.35.0-rc3 with
  statements unchanged.

## 6. Independent verification beyond the authors

1. **LeanEval CI (Lean project):** acceptance 10 Nov 2026, verification passed — an independent
   Comparator run (statement match + axiom whitelist + Lean kernel) on benchmark infrastructure.
   This is the load-bearing external check.
2. **External kernel (con-ron):** `con-ron --verified` (Lean v4.35.0-rc3) accepted all
   **301,418 declarations** of the lean4export 3.1.0 export of `zetaSeries_rational` +
   `weil_conjectures` — **caveat:** run on ancestor commit `8c7f1719cfd4ba1e2e5f3876e86910362faf61e8`
   (branch `sheaf/final-candidate`) and its pruned variant, **not on `91ebbc09a7` itself**.
3. **Independent build:** the sorry-free development was built by the producing team (Bin Wu's
   cluster) and independently built + audited on the project's own infrastructure **from the
   shared Lake build cache (not from scratch)** — weaker than RH's from-scratch builds; recorded.
4. **Human review:** review status "agent-reviewed". Statements and Comparator definitions are
   human-written and human-reviewed; definitions on the main path audited for degenerate/vacuous
   formulations; **proof bodies have not been reviewed line-by-line by humans** — correctness
   rests on kernel + axiom check + Comparator, exactly as with RH (machine re-verification, not
   human comprehension).
5. **Downstream use:** the TauCeti project adapts code from this repo (citing revision
   `a762b776d63676e8be90bf4f609614ad067333a9`) — weak adoption signal, noted for completeness.
6. **Disputes:** none located against this formalisation or its acceptance.

## 7. AxiomMath/Weil (separate claim) — NOT community-verified

- Repo https://github.com/AxiomMath/Weil created 2026-11-06; HEAD `27cdb2049be62ee2911429b47f54774078450e32`.
  Follows Freitag–Kiehl (1988), built on Axiom's Stacks formalisation. README claims **all four**
  conjectures incl. the Betti-number statement; no `sorry`, no `native_decide`, no added axiom;
  `#print axioms` example shows the three standard axioms; ~980 modules AI-written, **"has not
  yet been reviewed by humans"**; Lean v4.34.0-rc2. Deligne's theorem via Stacks
  `LAdicSheaf.weightBound` (Tag 03VH, Laumon route).
- **Status:** self-reviewed only. LeanEval has **not** accepted Axiom's submissions (project file
  lists review as "self-assessed"; Axiom's Carina Hong, 24 Nov 2026: submissions are large with
  "technical challenges for LeanEval to accept them"; the LeanEval-solutions repo ships Comparator
  configs but reports no Comparator run and has no automated build). Kim Morrison's 7 Nov 2026
  review concerned Axiom's Stacks release, not a verification of the Weil proof.
- **MATHNET handling:** queue as a second, claimed-unverified formalisation (broader claimed scope
  — Betti included — but no independent check). Not admissible on current evidence. Same gate
  applies to Axiom's other ten LeanEval claims.
- A third claim (Google Antigravity/LEAP, announced 13 Nov 2026, ~1.8M lines) circulates in
  news/social coverage; no LeanEval acceptance or public repository verification was located.
  Not admissible; noted only.

## 8. Admission specification (if staged)

- **Theorem:** The Weil Conjectures (Deligne's theorem) — record scope line must read:
  "rationality, functional equation and the Riemann hypothesis for smooth proper varieties over
  finite fields; the Betti-number comparison is not part of this formal statement."
- **Statement declaration to cite:** `LeanEval.AlgebraicGeometry.WeilConjectures.weil_conjectures`
  (Junyan Xu's LeanEval statement), proved in
  `formal-arithmetic-geometry/weil-conjectures`, `WeilConjectures/LeanEval/WeilConjectures.lean`,
  derived from `AlgebraicGeometry.Scheme.weil_conjectures` (`WeilConjectures/Statement.lean:95`).
  Cite commits: verified development `91ebbc09a7`; master at verification
  `8323c3caafae4dda4627e2cd5cba7df8d8b5dc54`; statement source lean-eval `4990f12e3`.
- **L3 classification:** **community-certified** — LeanEval Comparator CI acceptance
  (10 Nov 2026, first accepted solution; statement match + axiom whitelist + Lean kernel).
  NOT type-checked locally by MATHNET (project scale: 301,418-declaration export; local replay
  not attempted). Not-replayed boundary wording as for RH/FLT/Poincaré.
- **L4 classification:** machine re-verification present but partial — LeanEval CI (independent)
  + con-ron external kernel on ancestor commit `8c7f1719` + independent cache build. Record
  verbatim caveats: con-ron not run on `91ebbc09a7`; independent build from shared cache, not
  from scratch; proof bodies not human-reviewed; CI log/issue #2179 not public. L4 =
  machine re-verification, not human comprehension.
- **L5:** not_applicable (as RH/Poincaré).
- **Credit lines (draft):**
  - Conjectures: André Weil, 1949 ("Numbers of solutions of equations in finite fields").
  - Rationality: Bernard Dwork, 1960. Functional equation: Alexander Grothendieck, 1965
    (with Artin, Verdier; after Dwork). Riemann hypothesis: Pierre Deligne, 1974
    (Weil I; Weil II 1980; proof route via Laumon 1987 / Katz).
  - Formal statement: Junyan Xu (LeanEval problem, 2026).
  - Formal proof: Bin Dong, Nailin Guan, Jiedong Jiang, Ruochuan Liu, Christian Merten,
    Xiangyu Pan, Tingxiao Shi, Bin Wu, Edison Xie, Wei Yang, with Claude Code agents
    (Claude Opus 5.5 and earlier, Anthropic), human-orchestrated; submitted to LeanEval by
    @littlebin530; accepted 10 Nov 2026.
- **key_numbers (draft, all sourced above):** conjectured 1949; RH proved 1974; formalisation
  Jul–Nov 2026; 12,000+ commits; 301,418 declarations in verified export; axioms 3 standard;
  LeanEval acceptance 10 Nov 2026 (first accepted solution); 208 sorries in repo, 0 in main
  theorems' dependency closure; Betti comparison: not included.

## 9. Evidence table

| Claim | Primary source | Date |
|---|---|---|
| Repo exists; authors Liu/Merten et al.; scope (3 conjectures, Betti excluded) | github.com/formal-arithmetic-geometry/weil-conjectures README + WeilConjectures/Statement.lean | repo created 2026-07-23; HEAD 8323c3ca, 2026-11-22 |
| LeanEval acceptance: @littlebin530, first accepted, CI passed | lean-lang.org/eval/problems/weil_conjectures/ | accepted 2026-11-10 |
| Comparator certifies statement match + axiom whitelist + kernel | leanprover/comparator README; repo Comparator/config-leaneval.json | accessed 2026-12-08 |
| Statement by Junyan Xu, vetted via PR | leanprover/lean-eval commit 4990f12e3 (PR #500) | 2026-08-03 |
| Axioms standard only; main theorems sorry-free | repo formalization.yaml (status section) | #print axioms re-run 2026-11-06 |
| External kernel: con-ron, 301,418 declarations (ancestor commit) | repo formalization.yaml (review notes) | commits 8c7f1719 / 8a9124e0 |
| Independent build from shared cache; proof bodies not human-reviewed | repo formalization.yaml (review notes) | — |
| AxiomMath/Weil: all-four claim, unreviewed, not LeanEval-accepted | github.com/AxiomMath/Weil README; vibemathlab 2026-12-01 report | repo 2026-11-06; post 2026-12-01 |
| Weil 1949; Dwork 1960; Grothendieck 1965; Deligne 1974 | Statement.lean references; lean-eval problem docstring | — |

## 10. What is still missing (recorded, not blocking under the RH/FLT/Poincaré precedent)

1. Public CI log / issue #2179 for the acceptance (leaderboard entry only).
2. External-kernel (con-ron/nanoda) run on the final commit `91ebbc09a7` itself.
3. From-scratch independent build (current independent build used the shared cache).
4. Human line-by-line review of proof bodies (not expected; RH admitted without it).
5. Betti-number comparison (out of scope of both statements; a future formalisation — e.g.
   Axiom's, if it ever passes LeanEval — would be needed to claim all four).

None of 1–4 drops the result below the bar MATHNET applied to Poincaré (Comparator + external
kernel + community statement); item 5 is a scope label, not a defect in what is claimed.

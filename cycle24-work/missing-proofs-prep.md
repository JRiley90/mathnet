# Missing-Proofs Prep — Proofs-Only Completeness Audit (7 Dec 2026)

**Scope (Jake, 7 Dec 2026 6:00–6:03pm):** every proof done in the whole Muse↔Gemini back-and-forth, across all of Jake's works, that is good enough for the app. **Bar (Research Lab standard):** a complete proof exists in the work and is checkable — a Lean bundle that compiles, an exact calculation, or a complete written proof with no gaps the source itself flags. Drafts, conditionals with undischarged hypotheses (unless the conditional itself is the proved statement and is labelled as such), claims without complete proofs, and measured/conjectured items do not meet the bar. NQE 8.7 stays quarantined/out. NQE 8.1–8.6 sourcing is a separate parallel prep; overlaps noted only.

**Sources audited:** paper Doc `1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs` exported 7 Dec 2026 6:01pm (323,426 bytes; v318, unmodified since 2 Dec 2026); 46 `reply-paper-*.txt` files; `model/research-preprints.json` (39 items); 4 Lean bundles in `model/research-lab-lean/`; EMO Paper A v0.2 + S1 + S2 + `EMO_Stage1_and_CA.lean` (Drive, read-only exports); CCA frozen v1.9.3 manuscript `gauge_cycle_multiplicity.tex` + Delta-C3 addendum; 9 book manuscripts (Drive consolidated Docs, exported read-only).

---

## 1. Grokking Doc: proved set vs Lab 39 — COMPLETE, one part-level gap

### 1.1 The Doc's proved set (39 items — all in the Lab)

Every item the Doc presents as PROVED, cross-checked against `research-preprints.json`:

| Doc item | Doc label (verbatim) | Lab |
|---|---|---|
| Proposition 1.1 | "PROVED" | RL-001 |
| Proposition 1.2 | "PROVED" | RL-002 |
| Proposition 1.3 | "PROVED for global optima; SGD trajectory OPEN" | RL-003 (open half recorded) |
| §1.5.1 BLCA Curvature Law | "PROVED and MEASURED — CONFIRMED" | RL-004 |
| §1.5.2 Dual k=1 Ablation | "PROVED and MEASURED — CONFIRMED" | RL-005 |
| §2.3 Uniform-Gauge Null | "PROVED by exact calculation" | RL-006 |
| Theorem 2.6 | "PROVED by hand" | RL-007 |
| Theorem 2.7 | "PROVED by hand" | RL-008 |
| Theorem 3.1 (Rank-Amplification Mirage) | "PROVED and MEASURED"; "Statement (PROVED)"; "Implication … (PROVED)" | RL-009 |
| Theorem 3.2 (Rank-2 Circle) | "PROVED and MEASURED"; "Statement (PROVED)"; "Proof (checked by hand) … Q.E.D." | RL-010 |
| Theorems 3.5, 3.6, 3.7, 3.8, 3.9 | each "PROVED by hand" | RL-011…015 |
| Theorem 3.10 | "PROVED by hand" | RL-016 |
| Theorem 3.10B | "PROVED by hand" | RL-017 |
| Theorem 3.10C | "PROVED by hand" | RL-018 |
| Theorems 3.11–3.21 | each "PROVED" / "PROVED by hand" | RL-019…029 |
| Theorem 3.22 | "Part 1 PROVED exact; Part 2 REFINED" | RL-030 |
| Theorem 3.23 | "Part 1 PROVED exact; Part 2 REFINED; Part 3 FALSIFIED" | RL-031 |
| Theorem 3.24 | "Part 1 PROVED (exact core); Part 2 PROVED" | RL-032 |
| Theorem 3.25 | "Part 1 PROVED exact; Part 2 PROVED, conditional on Gaussian margin" | RL-033 |
| Theorem 3.26 | "Part 1 PROVED exact; Part 2 PROVED exact for symmetric additive fiber kernels" | RL-034 |
| Theorem 3.27 | "Parts 1–2 PROVED exact by hand; Part 3 exact algebraic invariance + conditional prediction" | RL-035 |
| Theorem 3.28 | "Parts 1–2 PROVED exact …; Part 3 PROVED exact partition + probit scaling" | RL-036 |
| Theorem 3.29 | "Parts 1–2 PROVED exact by hand as corrected; Part 3 orthogonality PROVED exact; alignment implication FALSIFIED" | RL-037 |
| Theorem 3.30 (v1 + v2, adjudicated) | v1/v2 drafts "PROVED exact by hand"; Check 3.30 verdict REFINED; "v1 Part 2's corrected form and v2 Parts 2–3 stand as proved and confirmed" | RL-038 (see §1.3 gap) |
| Theorem 3.31 | "Parts 1–2 PROVED exact …; Part 3 conditional" | RL-039 |

**Count: Doc proved set = 39 items (3 propositions + 3 exact-calculation results + 33 theorems incl. 3.10B/3.10C and adjudicated 3.30). Lab = 39. No proved item is missing at item level.** Theorems 3.3/3.4 do not exist in the Doc (numbering goes 3.2 → §3.4 measured section → 3.5); "Theorem 9.3" is a reference-list citation (Fuchs–van de Graaf), not a result.

### 1.2 Excluded items: proved-sub-part audit (none missed)

- **Findings 1.1–1.6** — all MEASURED / FALSIFIED / OPEN as labelled. No standalone proved component. Finding 1.5's falsification of Strong Symmetry Erasure is *explained by* Theorem 3.5 (RL-011, in Lab); Finding 1.6's anti-periodicity is a measured confirmation (cos = 0.986/0.987/0.985), not a proof.
- **§§1.5.3, 1.5.4, 1.5.5** — "MEASURED — REFINED, not confirmed". The "refined mechanisms" are interpretations of measurements; no proved component.
- **§2.5 Backbone-Only Platonic Alignment** — "MEASURED" principle; the Doc itself states "Section 3 proves the linear-algebraic mechanism" — that proof is Theorem 3.1 (RL-009, in Lab).
- **§3.4 Universal Spectral Anti-Intermodulation Packing** — "MEASURED; Multi-Task Siloing Interpretation WITHDRAWN"; mechanism "CONJECTURE"; pigeonhole-boundary transition "OPEN". No proved component. (Theorems 3.17/3.19 cite it as a measured premise; noted on RL-025/RL-027 cards.)
- **§4 Spectral Alignment Depth** — reporting standard (definition + adoption), no proof claim.
- **§5 Task-Frequency Interference** — "LABELLED HYPOTHESIS, one measured instance".
- **Track 9a Context-Keyed Superposition (§5.4)** — "MEASURED" corpus association (n = 5,726; r = 0.139), explicitly "association only, not causal".
- **Conjecture 3.15-S** — labelled conjecture; recorded on RL-023's card as conjecture, correctly not proved content.
- **§6 Experiments 2–8 foundations** — two blocks carry a "(PROVED)" label:
  - *Experiment 2 "Exact mathematics (PROVED)"* (Pythagoras split ‖P⊥x‖² = ‖x‖² − ‖Px‖²; norm-preserving sphere; Householder evasion): **already in the Lab** — this is Theorem 2.6 (RL-007) restated as the protocol's foundation; RL-007's statement covers the sphere + Householder parts verbatim in substance. No gap.
  - *Experiment 3 "Exact arithmetic foundations (PROVED)"* (Pythagorean comma 531441/524288, syntonic comma 81/80, diesis 128/125 in the kernel of the Z₁₂ projection; (6/5)⁴ ≠ 2): **not in the Lab.** These are standard classical arithmetic, computed in the loop as background for a queued experiment; the Doc does not claim them as new discoveries. Strictly under "every proof done in the back-and-forth" they qualify as exact calculations; under the Lab contract ("Jake's own proved results") they are textbook facts. Drafted as candidate RL-040 in §5 for parent/Jake decision.
- **Part II contents listings** (NQE 8.1–8.7, EMO 5.1, CCA pair, c₃ = 5/3): statements/proofs are not in the Grokking Doc body; handled in §3–§4 below and the parallel NQE prep. The Doc's own Part II banner labels 8.7 "AI-verified, NOT human-refereed" — quarantine stands regardless.

### 1.3 Part-level survivals — all presented, one omission

Verified against Lab statements/notes:

- Prop 1.3 SGD half OPEN — recorded (RL-003). ✓
- Thm 3.6 Part 1 conditional on linear-difference encoding; Check 3.6A shows richer regimes don't use it — recorded (RL-012). ✓
- Thm 3.10: decomposition confirmed, B-dominance hypothesis falsified — recorded (RL-016). ✓
- Thm 3.22 Part 2 refuted-as-identity — recorded (RL-030). ✓
- Thm 3.23 Part 2 sd wrong / Part 3 falsified — recorded (RL-031). ✓
- Thm 3.25 Part 2 conditional on Gaussian margin — recorded (RL-033). ✓
- Thm 3.27 Part 3 invariance exact, lift conditional — recorded (RL-035). ✓
- Thm 3.28 Part 3 exact partition + probit scaling — recorded (RL-036). ✓
- Thm 3.29 Part 3: orthogonality exact, alignment implication FALSIFIED — recorded in RL-037 statement. ✓
- Thm 3.31 Part 3 conditional — recorded (RL-039). ✓
- Thm 3.30 adjudication — RL-038 presents (1) self-adjoint identity, (2) held-out anti-correlation, (3) corrected margin identity, (4) baseline-shift algebra exact / levels falsified, plus both falsified drafts. **Gap: the pure-memorizer √(2/3) corollary is missing from the statement.** Doc v2 Part 2 is titled "Exact Self-Adjoint Train-Test Odd-Odd Leakage Identity & Pure-Memorizer sqrt(2/3) Corollary — PROVED exact by hand"; the v2 audit states "The pure-memorizer sqrt(2/3) corollary algebra is exact by hand" (with a precision caveat: it concerns the aggregate cosine, while Check 3.29 reported per-triple mean cosines); Check 3.30's verdict leaves "v2 Parts 2–3 stand as proved and confirmed". The corollary's algebra is in the Lab's Lean suite (`thm330_pure_memorizer_v4_cosine_sq`: (M/4)²/((3M²/16)·(1/2)) = 2/3, sympy-verified) and is mentioned in RL-038's `lean_details`, but the Lab statement never states the corollary as surviving proved content. Drafted completion in §5.

### 1.4 Lean bundles — every proved declaration maps to a Lab item

15 declarations across 4 files (REPAIRED file = same 8 as the published bundle):

| Declaration | Lab item |
|---|---|
| `rank2_circle_identity`, `rank2_circle_bound`, `rank2_circle_eq_iff` | RL-010 (Thm 3.2) |
| `sign_even_odd_orthogonality` | RL-034 (Thm 3.26) |
| `v4_parseval_identities`, `ridge_whitening_numerator` | RL-036 (Thm 3.28; bundle fails as published at `ridge_whitening_numerator`, one-rewrite repair compiles — stated on card) |
| `shortfall_odd_odd_lift_identity` | RL-037 (Thm 3.29) |
| `hebbian_baseline_shift_identity` | RL-038 (Thm 3.30) |
| `thm329_y1_constants`, `thm329_shortfall_identity` (Mathlib suite) | RL-037 |
| `thm330_baseline_shift_identity`, `thm330_pure_memorizer_v4_cosine_sq` (Mathlib suite) | RL-038 (corollary: see §1.3 gap) |
| `exact_6cell_interpolation`, `exchangeable_t_mixture_second_diff`, `relu_coincidence_superadditivity` | RL-039 (Thm 3.31) |

No orphan declarations; no Lab Lean claim without a declaration behind it.

---

## 2. Reply files — no proved result outside the Doc

46 `reply-paper-*.txt` files (28 Nov–2 Dec 2026, `workspace/goals/nqe-emo-cca-and-books-finish-work/hidden_files/discovering/`). They are Muse's loop turns: audits, steering, visual checks, and theorem folds. Theorem-number sweep: every Theorem/Proposition number mentioned is inside the Doc proved set, except EMO 5.1 (DRAFT/CONDITIONAL), "Theorem 9.3" (reference citation), and NQE 8.6/8.7 + historical Theorem 16.4 in `reply-paper-2348.txt` (an audit of Jake's *other* manuscripts, Part II scoping — NQE handled by the parallel prep; 8.7 quarantined). No Theorem 3.32+ exists anywhere. The 3.30/3.31 folds in `reply-paper-1470*.txt` are the Doc's adjudication record, already reflected in RL-038/RL-039.

**Finding: nothing proved in the back-and-forth is missing from the Doc's proved set, and nothing in the replies adds a proved result the Lab lacks** (beyond the §1.3 corollary presentation gap, which is a Doc item).

---

## 3. EMO (External Mathematical Observer) — 4 items meet the bar; headline theorems do not

Sources: EMO Paper A v0.2 (27 Nov 2026 state), Supplementary Specifications S1 (M*, 1,324 transitions) and S2 (M_SAT, 999 transitions), `EMO_Stage1_and_CA.lean` (reconstruction, 25 Nov 2026). Paper A's own status line, repeated throughout: "NOT submission-ready and Theorem 5.1 remains DRAFT and CONDITIONAL"; "no machine-checked proof of either theorem and no independent replication by a second person."

### 3.1 Meets the bar

1. **M_SAT all-size correctness + halting (S2 §7 Lemma D2 + §7B Lemmas M1–M4).** Complete transition-level hand proofs: D2 ERR-freedom by joint induction (invariants I-kind/I-sync/I-region + boundary analysis + CA-level step), §7B semantic correctness (M1 literal evaluation, M2 clause evaluation, M3 formula evaluation, M4 binary-counter exhaustion) concluding M_SAT decides every valid encoded CNF (n ≥ 1, m ≥ 0) and always halts, runtime O(2ⁿ(M_lit·n·k·L + L)). Source status: "PROVED (hand proof)"; corroborated by batteries (5,273 instances, 705M steps, 0 ERR/STUCK) and a control-graph corroboration of I-sync. Caveats the source itself states: hand proof only — not Lean-compiled, not specialist-audited, no second-person replication. Same epistemic class as the Grokking hand proofs. **Meets the bar** (complete written proof; checking still needed = specialist read + optional Lean formalisation).
2. **M* ERR-freedom for φ_M (S1 §7: mark-presence fixpoint + 17-case positional induction).** Mark-presence half proved at control-graph level (55-node fixpoint, 0 dangerous edges, phase-mark table; independently corroborated blind by Grok, verified by Muse from the filed CSV, with the 278-row excluded-rows lemma). Positional half: Gemini's 17-case hand proof, checked line-by-line against the filed 1,324-row table (1,924 transition-level assertions pass; 9,402 simulated instances, 0 failures). Source: "the ERR-freedom lemma for phi_M now rests on this hand proof… not machine-checked in Lean 4 and not audited by a complexity specialist." **Meets the bar** as a hand-proof item with those caveats stated.
3. **M* all-size semantic correctness + halting (S1 §7, L_semantic + L_term, 27 Nov 2026).** Leaf-evaluation lemma + quantifier-tree induction P(d) concluding M* decides TQBF for all n, m, halting in O(2ⁿm²n²) steps. Source: "complete hand proof of L_semantic and L_term; NOT compiled in Lean 4, NOT machine-checked, NOT specialist-audited." **Meets the bar** as a hand-proof item. (Note: S1 §7's older "What is NOT proved" text predates the 26–27 Nov additions; the updates supersede it — the Lab record must cite the update text, not the stale paragraph.)
4. **EMO Stage-1/Stage-3 Lean theorems (`EMO_Stage1_and_CA.lean`, 7 declarations).** L2 composition, L3 fibre consistency, L3b quotient descent (all: no axioms), Proposition E.2 six-cell counterexample (cells 2–3) and Theorem E.3 boundary-gated repair (cells 2–3) (propext only). **I compiled the file myself on 7 Dec 2026: exit 0, no sorry; `#print axioms` confirms the axiom lists above.** Caveats: the file is a reconstruction from Framework v0.19 Listing M3.1 (original missing; replace if found); erratum E-EMO-08 flags `validBndTriple`'s sixth triple (R,L,R) as wrong vs (L,I,R) elsewhere — E.2/E.3 are proved about the file's definitions as written, and the Lab record must carry the erratum. The module is a formal specification of Stage 1/3, expressly not a verification of Paper A's CA embedding (that is D8). **Meets the bar** (machine-checked; strongest checking status of any EMO item).

### 3.2 Rejected at the bar

- **Theorem 5.1 (conversion / ETH lower bound)** — source-labelled DRAFT and CONDITIONAL throughout, even after the 27 Nov conversion-proof incorporation and Pass-1 gap fixes (G1–G6/C1–C3). Conditional on ETH (legitimate as a labelled conditional) and on M_SAT correctness (now hand-proved, item 1 above), but the source itself does not present it as final: specialist audit, Lean formalisation and replication all open, and the (3/ε)⁹ constant carries a sourcing caveat (primary source gives (k/ε)^{3k} without the O(·) form; the O(·) caveat is Muse's labelled addition). **Rejected for now** — re-audit when the source lifts DRAFT, or admit explicitly as "DRAFT/CONDITIONAL per source" only on Jake's explicit say-so. Drafted in §5 as a held record so the decision is one tap.
- **Theorem 4.3 family (PSPACE-completeness via M*)** — rests on M* correctness (now hand-proved, item 3) + Lemma 4.1 timing + cited TQBF PSPACE-completeness. Paper A presents the two main theorems as "mathematically argued hand proofs, conditional on machines…" — with items 2–3 admitted, 4.3's machine condition is discharged at hand-proof level; but Paper A still frames both theorems as conditional candidates pending specialist audit/replication. **Held with 5.1** — same decision.
- **φ_M ERR-freedom as originally attempted (pre-26 Nov)** — superseded by item 2; the earlier "could NOT be proved" record is history, not current state.
- **EMO v1.0 "CLOSED / PROVED WITHIN FORMALISED AXIOMS"** — source expressly disowns it ("SUPPLIED SOURCE, NOT VERIFIED BY ME"; later documents contradict it). Rejected.
- **Battery/fuzz results, D8 rule-identity checks, transcription verifications** — computations/corrob­oration, not proofs of stated theorems. Rejected as Lab items (they belong in items 1–3's checks detail).

---

## 4. CCA (CCA_GAUGE) — exact results meet the bar; Gate 4 sensitivity flagged

Source: frozen v1.9.3 manuscript `gauge_cycle_multiplicity.tex` (578 lines) + Delta-C3 100-dp addendum (25 Nov 2026). The manuscript's own epistemic classes: A = exact analytic theorems in the stated finite model; B = canonical numerical computations (frozen pipeline); C = finite-window empirical diagnostics; D = phenomenological attenuation assumptions. **Gate 4 sensitivity (parent decision required):** Gate 4 is BLOCKED for CCA *publication* (licence/affiliation + physical checks). Lab inclusion is a different act, but the Lab is public — admitting CCA results discloses the frozen manuscript's theorems ahead of its own release. Drafted records below are marked HELD pending that decision; nothing here recommends pre-empting Gate 4.

### 4.1 Meets the bar (all HELD for Gate 4 decision)

1. **Gauss-projection + logical-encoding package (Class A).** P_G Z_e P_G = 0, [X_e, P_G] = 0, P_G X_e P_G ≠ 0; dim H_phys = 2^{β₁}; logical isometry U(P_G X_e P_G)U† = X_L(b_e) ("This is a proof (Class A), not an assumption"); single-edge gap Δ_e = 2(J + K·k_e). Complete short proofs printed in the manuscript. **Meets the bar.**
2. **Series-class proposition (Class A).** b_e = b_e' iff {e,e'} is a cut (2-edge cut / same cycles), hence X_e = X_e' on H_phys; edge partition into series classes is basis-independent; m² coherent-addition weight follows. Proof printed (ker B = C⊥ argument). **Meets the bar.**
3. **Exact second-order crossing (Class A|D; CLM-004/005).** C₂(T₁₀,τ) = 5.5 + 8e^{−2τ} + 9e^{−4τ}, C₂(P₅) = 10, u_c = (√226−8)/18 = 0.39073868768738379…, τ_c = −½ln u_c = 0.46985813017791666…. Exact within the explicitly defined effective model (Class D ansatz labelled). **Independently recomputed by me at 50 digits: exact agreement.** Meets the bar as an exact-calculation record with A|D labelling.
4. **Third-order XOR closure + analytic a₁ (Class A|D; CLM-006).** Five T₁₀ closures {1,2,3},{2,4,6},{4,8,12},{8,16,24},{16,32,48}; C₃(T₁₀,τ) = 8 + 16e^{−τ} + 24e^{−3τ}; C₃(P₅) = 27.5; ΔC₃ = −3.63661174439125539…; a₁ = −ΔC₃/C₂′(τ_c) = −0.30954679241997721… (rests on third-order truncation + analyticity of the perturbation branch — stated in source). **Independently recomputed by me: closures enumerated exactly; mask-sum = closed form to 50 digits; a₁ agrees.** Meets the bar as exact calculation with A|D labelling. (The manuscript's a₂ is explicitly *not* derived analytically — Class C extrapolation; rejected below.)

### 4.2 Rejected at the bar

- **Class B numerics** (CLM-001/002/003/007–009/012/013/015/016: E₀ values, finite-g ladder roots) — reproducible floating-point computations with residuals, expressly "not rigorous interval enclosures". Checkable by rerunning the frozen pipeline, but they are computations, not proofs; the E₀ ordering rests on them. Rejected as Lab proof items (could be cited as checks detail under item 3–4 if admitted).
- **Class C diagnostics** (CLM-010 â₂ extrapolation ≈ −8.404; CLM-014 basis robustness sampling) — source-labelled empirical, "not asymptotic theorems" / "not a proof of invariance". Rejected.
- **Class D attenuation ansatz** (CLM-011) — postulated model assumption. Rejected as a result; must be stated as the assumption inside items 3–4.
- **a₂/a₃ analytic proofs** — parked for v2.0 (not in the frozen manuscript). Nothing to admit.
- **Pair verification (verify_all 14/14, SHA256SUMS 31/31, Gate 3 PASS)** — software verification record, not a proved theorem (unchanged from Cycle 23 assessment).

---

## 5. Books — no complete checkable proofs found (verified, not assumed)

All 9 consolidated manuscripts exported and searched for theorem/lemma/QED/proof structure:

- **Ingression Engine** — contains formal derivations (Ch. 30 field equations from an action principle; scaling/invariants). Its own epilogue is explicit: "This framework is not proved… The field equations are derived from an action principle, not measured… the places where the book gestures — the stability proofs, the scaling arguments, the Ingression Limit — need to be either proved or withdrawn… the field equations need the kind of rigorous treatment that turns a derivation into a result." Derivations inside a proposed framework, flagged by the source as not yet results. **Rejected at the bar by the source's own standard.**
- **Student's Guide to Ingression** — exposition of the same framework. No proofs. Rejected.
- **EVG Codex, Primordial Blueprint, Triangle, Lost Blueprint, Giza Manuscript, Traveller's Journal, Synthetic Minds** — argument/narrative/framework texts; zero theorem/lemma/QED structure. "Proved" appears only colloquially (e.g. Synthetic Minds narrative). Giza's Appendix of Measured Data reports literature measurements (0.06° alignment, resonance frequencies) — not Jake's proofs. **Rejected.**

---

## 6. Drafted records for missing / held items (data only — no model edits made)

### 6.1 RL-038 completion — pure-memorizer √(2/3) corollary (add to statement as item 5)

> (5) Pure-memorizer cosine corollary (v2 Part 2 — PROVED exact by hand): for a pure memorizer the aggregate V₄ cosine satisfies cos² = (E_ip²)/(E_L2·E_Y2) = 2/3 exactly (E_ip = M/4, E_L2 = 3M²/16, E_Y2 = 1/2), i.e. cos = √(2/3). Precision caveat (paper's own audit): the corollary concerns the aggregate cosine; Check 3.29 reported per-triple mean cosines — the two statistics differ and must not be conflated. Lean: `thm330_pure_memorizer_v4_cosine_sq` (Mathlib suite; sympy-verified 6 Dec 2026, not type-checked here).
>
> Readiness: **ready now** — statement amendment only; no new checking needed beyond the existing sympy verification. Human-refereed: false (as all Lab items).

### 6.2 Candidate RL-040 — Experiment 3 comma foundations (decision: include or exclude-by-design)

> paper_ref: §6 Experiment 3. Title: Exact Arithmetic Foundations of the 5-Limit Lattice vs Z₁₂. Statement: Pythagorean comma (3/2)¹²/2⁷ = 3¹²/2¹⁹ = 531441/524288 ≈ 1.01364 (23.46 cents), syntonic comma 81/80 (21.51 cents), enharmonic diesis 128/125 (41.06 cents) lie in the kernel of the Z₁₂ projection (fifth = 7 semitones, major third = 4 semitones); in just intonation (6/5)⁴ = 2.0736 ≠ 2, so diminished-7th four-way root symmetry is a product of tempering. Verification: exact rational arithmetic (recomputable by hand/sympy in seconds); standard classical results, computed in the loop as foundations for a queued experiment — **not claimed as new discoveries**. Human-refereed: false.
>
> Readiness: ready now if Jake wants textbook exact calculations in the Lab; otherwise exclude-by-design (Lab = Jake's own results). Parent/Jake decision.

### 6.3 EMO records (ready to stage; checking = specialist read)

- **RL-EMO-1 — M_SAT decides SAT (all-size correctness + halting).** Statement: for every n ≥ 1, m ≥ 0 and every valid encoded CNF ψ (all literal indices < n), M_SAT halts in ACC iff ψ is satisfiable, in O(2ⁿ(M_lit·n·k·L + L)) steps; ERR never occurs on encoded inputs (Lemma D2). Proof: S2 §7 (D2 joint induction) + §7B (M1–M4). Checks: batteries 5,273 instances / 705M steps, 0 ERR; control-graph corroboration of I-sync. Caveats: hand proof only; not Lean-checked; not specialist-audited; no second-person replication; 93 battery-unexercised transitions covered by the proof's invariants, not by runs. Checking still needed: complexity-specialist read; Lean formalisation optional (outline filed in carve-out report).
- **RL-EMO-2 — φ_M ERR-freedom.** Statement: ERR never occurs on well-formed, ACC-free, single-head S1-encoded inputs under φ_M, at any t. Proof: mark-presence fixpoint (55 nodes, 0 dangerous edges; Grok blind corroboration + 278-row lemma) + 17-case positional induction checked against the filed 1,324-row table (1,924 assertions). Caveats: hand proof; Lean draft hand-checked only, not compiled; not specialist-audited. Checking still needed: specialist read; compile the Lean draft.
- **RL-EMO-3 — M* decides TQBF (all-size semantic correctness + halting).** Statement: M* reaches BTAT(val) per quantifier-tree induction P(d); halts ACC iff the TQBF instance is true; O(2ⁿm²n²) steps, below the Lemma 4.2 horizon. Proof: S1 §7 L_semantic/L_term (27 Nov 2026). Caveats: hand proof only; rests on RL-EMO-2 for ERR-freedom at CA level. Checking still needed: specialist read.
- **RL-EMO-4 — Stage-1/3 Lean theorems.** L2 composition; L3 fibre consistency; L3b quotient descent; E.2 six-cell counterexample; E.3 boundary-gated repair. Verification: `EMO_Stage1_and_CA.lean` compiles exit 0 (re-verified 7 Dec 2026); axioms: none (L2/L3/L3b), [propext] (E.2/E.3). Caveats: reconstruction file (original missing); erratum E-EMO-08 on `validBndTriple` sixth triple; specification of Stage 1/3, not a verification of Paper A's embedding. Checking still needed: none for the declarations as written; erratum fix would need re-verification.
- **HELD — Theorem 5.1 / Theorem 4.3 family.** Draft record exists in substance (conversion proof §5.1 + RL-EMO-1/3 discharge the machine conditions at hand-proof level; conditional on ETH for 5.1). Held because the source labels both DRAFT/CONDITIONAL and NOT submission-ready. Admit only on Jake's explicit say-so, labelled "DRAFT/CONDITIONAL per source; conditional on ETH (5.1); hand proofs, not specialist-audited".

### 6.4 CCA records (HELD — Gate 4 decision required before any Lab inclusion)

- **RL-CCA-1 — Gauss projection & logical cycle-flux encoding (Class A).** P_G Z_e P_G = 0; [X_e,P_G] = 0; P_G X_e P_G ≠ 0; dim H_phys = 2^{β₁}; U(P_G X_e P_G)U† = X_L(b_e); Δ_e = 2(J + K·k_e). Proof: manuscript §§2–3. Checking: specialist read; all steps elementary.
- **RL-CCA-2 — Series classes & m² multiplicity (Class A).** b_e = b_e' iff {e,e'} is a cut; X_e = X_e' on H_phys; partition basis-independent; second-order weight g²m(v)². Proof: manuscript Prop. (ker B = C⊥). Checking: specialist read.
- **RL-CCA-3 — Exact second-order crossing (Class A|D; CLM-004/005).** C₂(T₁₀,τ) = 5.5 + 8e^{−2τ} + 9e^{−4τ}; C₂(P₅) = 10; u_c = (√226−8)/18; τ_c = 0.46985813017791666… (100-dp addendum). Exact within the Class D attenuation model (ansatz stated). Independently recomputed 7 Dec 2026 (50-digit agreement). Checking: none outstanding for the arithmetic; basis-dependence caveat (τ_c conditional on minimum-length basis rule; invariance over all such bases not proved — Class C sampling only).
- **RL-CCA-4 — Third-order closure & a₁ (Class A|D; CLM-006).** Five XOR closures; C₃(T₁₀,τ) = 8 + 16e^{−τ} + 24e^{−3τ}; C₃(P₅) = 27.5; ΔC₃ = −3.63661174439125539…; a₁ = −0.30954679241997721…. Rests on third-order truncation + analyticity (stated). Independently recomputed 7 Dec 2026 (closures enumerated; mask-sum = closed form). Checking: none outstanding for the arithmetic.

### 6.5 NQE overlaps (parallel prep owns these)

NQE 8.1, 8.2.1, 8.2.2, 8.3.1, 8.3.2, 8.5, 8.6: listed in Grokking Part II contents and audited in `reply-paper-2348.txt` (sup R = 2(1−1/d), hex supremum 12−8√2, C₂ ≤ 4, C₃ ≤ 9 "SymPy-verified 61/61", Delta_8 obstruction, c₉ = 29/9 classical closure via DHR 2002) — sourcing/verification is the parallel prep's task. NQE 8.7: quarantined, out. NQE c₃ = 5/3: conditional per source (Green κ(2) = 5/3 classical; continuous separable construction open) — parallel prep to rule.

---

## 7. Summary counts

- **Grokking Doc:** proved set 39 = Lab 39. Complete at item level; 1 part-level completion drafted (√(2/3) corollary); 1 borderline candidate (Exp-3 commas, RL-040 decision).
- **Reply files:** 46 audited; 0 proved results outside the Doc set.
- **Lean bundles:** 15/15 declarations mapped.
- **EMO:** 4 records meet the bar (M_SAT correctness, φ_M ERR-freedom, M* correctness, Stage-1/3 Lean theorems — the last machine-checked by me today); Thm 5.1/4.3 held (source DRAFT/CONDITIONAL).
- **CCA:** 4 records meet the bar (2 Class A proof packages + 2 Class A|D exact calculations, independently recomputed) — all HELD pending Gate 4 decision.
- **Books:** 0 meet the bar (verified across all 9 manuscripts; Ingression's own epilogue agrees).

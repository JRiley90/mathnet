# WS-J Landmark Dossiers — MATHNET Cycle 23

**Date:** 6 December 2026. **Author:** WS-J subagent (landmark dossiers).
**Authority:** parent task, 6 Dec 2026 ~10:35pm. Every parent-verified lead was
re-verified against primary sources opened directly on 6 Dec 2026; where a lead
was wrong or incomplete, the correction is stated with its evidence.
**Rules applied throughout:** proven-only truth bar; the words "human checked"
are held back (collection-wide and per record); NQE 8.7 quarantine untouched
(no Research Lab material enters Established records); attribution distinguishes
discovery / proof / formalisation / verification (Directive v2.0 §F); MATHNET
never claims discovery. Disk only — no model edits, no uploads.

**Mathlib pin used for all statement greps:** revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (Mathlib v4.36.0, Lean 4.36.0),
tree `lean-test/leantest/.lake/packages/mathlib` (read-only). Greps run
6 Dec 2026.

**Evidence model (Directive v2.0, `model/evidence_layers.py`):** L1 literature
proof (≥2 distinct source parties; peer-reviewed is a sub-badge), L2 structured
proof (≥2 steps + misconceptions + logical ancestry), L3 machine verification,
L4 independent re-verification, L5 computational checks, L6 challenge log.
Established gate: L1+L2+L3 present and 0 open critical challenges. Strength:
L1 20, L2 15, L3 25, L4 20, L5 10, L6 5 (+5 if ≥1 independent human review);
L5 not-applicable renormalises over 90. Depth counts present layers (L5 n/a
does not count). **Directive v2.0 acceptance limb (VERIFIED):** "successful
compilation against the recorded environment (Lean) **or a separate
reproducible process (independent reproduction)**." Community certification
uses the second limb.

**Verdicts at a glance:**

| Landmark | Verdict | Gate |
|---|---|---|
| Fermat's Last Theorem | **ADMIT** (records proposed) | passes every checklist item cleanly |
| Poincaré conjecture (3D) | **ADMIT** (records proposed) | passes; L4 present with stated caveats + fallback arithmetic |
| Weil conjectures | **QUEUE — community-verified, admit-ready** | statement-home / T20 remedy (no Mathlib Weil definition at pin) |
| Navier–Stokes (forced C/D) | **HOLD** | independent statement-fidelity audit vs Fefferman (1)–(11) |
| Navier–Stokes (unforced) | **HOLD — claimed** | publish certificate + independent interval verification |
| Navier–Stokes (smoothness A/B) | **OPEN** | follows only if unforced claim verifies |
| Yang–Mills existence | **QUEUE — claimed-contested** | resolution of statement-fidelity dispute; mass gap separately open |
| Smooth 4D Poincaré (separate problem) | **QUEUE — claimed-unverified** | Lean/Comparator were not run; independent verification |

---

## 1. Fermat's Last Theorem (FLT)

### 1.1 Primary sources opened (accessed 6 Dec 2026)

1. Anthropic, "Formalizing Fermat's Last Theorem" (published 4 Sept 2026,
   updated 13 Nov 2026). https://www.anthropic.com/research/formalizing-fermats-last-theorem
2. Anthropic, repository `anthropics/fermats-last-theorem` (README read in
   full; commit shown 6e837e7…; created 4 Sept 2026; Apache-2.0).
   https://github.com/anthropics/fermats-last-theorem
3. Kevin Buzzard, "FLT: Anthropic has beaten me to it", Xena Project blog,
   4 Sept 2026. https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/
4. Kevin Buzzard, "And the proof is checked in Lean", Xena Project blog,
   12 Nov 2026. https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
5. Papex audit, "Fermat's Last Theorem Lean formalization" (sources checked
   12 Nov 2026; drafted with Claude — weighed accordingly).
   https://papex.org/blog/fermats-last-theorem-lean-formalization-ai-agents
6. AI Wiki summary of the repo's PROOF-PATH.md (opened for the six-step route;
   the repo README itself names PROOF-PATH.md as the step-by-step map).
   https://aiwiki.ai/wiki/fermats_last_theorem_formalization
7. Wikipedia, "Wiles's proof of Fermat's Last Theorem" (bibliography:
   Wiles, Annals 141(3) 1995, 443–551; Taylor–Wiles, Annals 141(3) 1995,
   553–572; submitted 24 Oct 1994; announced 23 June 1993).
   https://en.wikipedia.org/wiki/Wiles%27s_proof_of_Fermat%27s_Last_Theorem
8. Mathlib at pin fc4f59e (local grep): `Mathlib/NumberTheory/FLT/Basic.lean`
   and `Mathlib/NumberTheory/FLT/Four.lean`.

### 1.2 Exact formal statements (verbatim)

**Mathlib canonical statement at the pin** (`Mathlib/NumberTheory/FLT/Basic.lean`):

- `:50` `def FermatLastTheoremWith (R: Type*) [Semiring R] (n: ℕ): Prop:= ∀ a b c: R, a ≠ 0 → b ≠ 0 → c ≠ 0 → a ^ n + b ^ n ≠ c ^ n`
- `:54` `def FermatLastTheoremFor (n: ℕ): Prop:= FermatLastTheoremWith ℕ n`
- `:62` `def FermatLastTheorem: Prop:= ∀ n ≥ 3, FermatLastTheoremFor n`

File header (same file): "finally solved by Andrew Wiles, assisted by Richard
Taylor, in 1994"; the header points to the Imperial College FLT project.
Authors of the Mathlib file: Kevin Buzzard, Yaël Dillies, Jineon Baek (2023).
Supporting Mathlib results at the pin: `Mathlib/NumberTheory/FLT/Four.lean:266`
`theorem fermatLastTheoremFour: FermatLastTheoremFor 4`; `:275`
`theorem FermatLastTheorem.of_odd_primes (hprimes: ∀ p: ℕ, Nat.Prime p → Odd p → FermatLastTheoremFor p): FermatLastTheorem`.

**Anthropic headline theorem** (`Theorems/Thm_fermat_last_theorem.lean`):

```lean
theorem fermat_last_theorem (n: ℕ) (hn: 3 ≤ n) (a b c: ℕ)
    (ha: 0 < a) (hb: 0 < b) (hc: 0 < c): a ^ n + b ^ n ≠ c ^ n
```

The repo's `FinalCheck.lean` derives Mathlib's own `FermatLastTheorem` from
this theorem, and carries the guard `#print axioms fermat_last_theorem`
returning `[propext, Classical.choice, Quot.sound]`.

### 1.3 Verification evidence

- **Build (Anthropic):** from-scratch `lake build`, Lean 4.33.1 / Mathlib
  v4.33.0, 60,475 modules; 5h32m at 96 jobs, peak 153 GB.
- **Comparator (Anthropic):** comparator v4.33.0 against
  `verification/comparator/Challenge.lean` (Mathlib-only challenge) →
  "Your solution is okay!"; comparator run ~15h, allow 300 GB.
- **Second kernel (Anthropic):** nanoda 0.4.13 accepted the export
  ("Checked 1052234 declarations with no errors"). Disclosure: nanoda was
  built with four small Anthropic patches (progress output + three
  definitional-equality speedups; "None of the patches adds, removes or
  weakens a typing rule").
- **Escape-hatch scan:** no `axiom`/`sorry`/`native_decide`/`unsafe`/`extern`/
  `implemented_by`/`partial def`/`#eval` outside `Challenge.lean` (repo README).
- **Independent check (Buzzard, Imperial):** "I've compiled the code base and
  run comparator on it — it checks out" (Xena, 4 Sept 2026). Anthropic gave
  him access to a 96-core / 500 GB machine after his own sandboxed attempt ran
  out of memory (Xena, 12 Nov 2026). Per the Papex audit, Buzzard also read
  the statement himself and "manually inspected every line of the code base
  which (according to Claude) was not a mathematical definition or proof".
  Buzzard's four-questions framework (12 Nov 2026): statement match / compiles
  / proves as stated via comparator / kernel-bug risk via multiple kernels.
  Buzzard did **not** rerun nanoda — the second-kernel evidence is Anthropic's
  (patched, disclosed).
- **Scale:** 13M+ lines; 30,300 theorems proved, 29,500 used (Anthropic post);
  Papex counts 29,511 theorems in the September proof. Route: Darmon–Diamond–
  Taylor (1995) simplified Wiles route (Langlands–Tunnell + Ribet
  level-lowering, Fontaine theory, Mazur Eisenstein ideal; no Frey curve point
  of order p; small irregular prime 37 covered by flt-regular). 106 files
  adapted from the Imperial FLT project and flt-regular.
- **Excluded evidence:** the 30-hour November run (9 Nov 2026, ~1,000 Fable 5.2
  agents, 28.7h) — code not released as of 12 Nov, no outside check found, no
  comparator/second-kernel report. **Excluded from all judgements below; the
  September proof only.** The repo's own metadata still shows review status
  "self-assessed" with empty reviewers (formalization.yaml, via Papex) — the
  independence claim therefore rests on Buzzard's published compile +
  comparator, not on repo metadata.
- **Cross-version caveat:** the proof targeted Mathlib v4.33.0; MATHNET's pin
  is v4.36.0 (fc4f59e). The statement definitions at the pin were grepped
  verbatim above (`FermatLastTheorem`, Basic.lean:62); statement identity is
  established by (a) comparator constants-identical check against the
  Mathlib-only challenge, (b) `FinalCheck.lean` deriving `FermatLastTheorem`,
  (c) Buzzard's own statement read. Recorded as a caveat, mirroring RH.

### 1.4 L1–L6 judgements

- **L1 (literature proof): PRESENT, peer-reviewed.** Wiles, "Modular elliptic
  curves and Fermat's Last Theorem", Annals of Mathematics 141(3), 1995,
  443–551; Taylor–Wiles, "Ring-theoretic properties of certain Hecke
  algebras", Annals 141(3), 1995, 553–572. Distinct source parties:
  Anthropic, Kevin Buzzard / Imperial College London, Wikipedia community
  (literature record), Papex. ≥2 parties satisfied.
- **L2 (structured proof): PRESENT, genuinely.** Unlike RH, a complete
  human-readable proof exists and the formalisation follows a published
  exposition (Darmon–Diamond–Taylor 1995, 154pp, Current Developments in
  Mathematics). The repo's PROOF-PATH.md names the Lean theorem for each step:
  (1) reduction to prime p≥5 via Mathlib `FermatLastTheorem.of_odd_primes` +
  `fermatLastTheoremThree`; (2) Frey package (`FreyPackage.no_frey_package`,
  adapted from Imperial); (3) irreducibility (Mazur): p≥17 Eisenstein-ideal
  argument, p=5 descent, p=7/11/13 Kummer regular primes from flt-regular;
  (4) modularity (Wiles): Langlands–Tunnell weight-2, two modularity-lifting
  theorems via Taylor–Wiles patching (Diamond formulation), 3-5 switch;
  (5) level lowering (Ribet) via Čerednik–Drinfeld + Mazur–Ribet;
  (6) S₂(Γ₀(2))=0 from Mathlib alone. Buzzard: "formalization just faithfully
  follows the early literature". The structured proof in the proposed record
  presents these six steps and labels them as the formalisation's architecture
  following Darmon–Diamond–Taylor — the human-readable route, not a claim that
  MATHNET re-derived Wiles's proof.
- **L3 (machine verification): PRESENT via separate reproducible process**
  (Directive v2.0 second limb). Anthropic's from-scratch build + comparator
  against a Mathlib-only challenge + nanoda acceptance, plus Buzzard's
  independent compile + comparator. MATHNET did not type-check this proof
  locally.
- **L4 (independent re-verification): PRESENT.** Kevin Buzzard (Imperial
  College London) independently compiled the codebase and ran comparator,
  read the statement himself, and inspected every non-definition/non-proof
  line (4 Sept 2026). Caveat recorded: the nanoda second-kernel run is
  Anthropic's (patched nanoda, patches disclosed); Buzzard's independence
  covers compile + comparator + statement read, not a nanoda rerun. This is
  machine re-verification, not human comprehension of the proof.
- **L5 (computational checks): PRESENT via exact specification** (computed
  6 Dec 2026, Python integers, exact): exhaustive bounded searches — no
  solutions for n=3 with c≤100, n=4 with c≤50, n=5 with c≤30 (a≤b); near miss
  6³+8³=728 vs 9³=729 (difference 1); 3³+4³=91≠125=5³; n=2 witnesses
  (3,4,5), (6,8,10), (5,12,13), (9,12,15), (8,15,17) marking the boundary the
  statement starts after; wrong-variant exclusions ("3³+4³=5³" false; "a
  solution exists with n≥3 and a,b,c≤10" false); modular instance facts
  (cubes mod 9 ∈ {0,1,8}; fourth powers mod 16 ∈ {0,1}); taxicab contrast
  1729 = 1³+12³ = 9³+10³. L5 verifies instances only, never the universal
  statement.
- **L6 (challenge log): PRESENT, open, 0 independent human reviews, 0 open
  critical challenges.** "Human checked" remains withheld.

**Strength projection: 20+15+25+20+10+5 = 95, depth 6/6, Established.**

### 1.5 Credit lines

- **Proposer:** Pierre de Fermat, c.1637 (marginal note).
- **Proof:** Andrew Wiles (announced 23 June 1993; gap found; completed with
  Richard Taylor; published 1995, Annals of Mathematics).
- **Formalisation:** Anthropic (Claude agents, largely autonomous over 11
  days; human input limited to occasional high-level instructions from Tianyi
  Peng; Prove2Me platform; internal model "roughly comparable to Claude Fable
  5.1"; ~6B output tokens), released 4 Sept 2026. Portions adapted from the
  Imperial FLT project, flt-regular, and Mathlib (106 files from the first
  two). **AI role: formalisation evidenced; discovery none** — Anthropic
  itself contrasts this with RH ("what's novel here is the verification");
  Buzzard: "mathematically this work of anthropic tells us essentially
  nothing… formalization just faithfully follows the early literature".
- **Verification:** Kevin Buzzard (Imperial College London), independent
  compile + comparator + statement read, 4 Sept 2026; Anthropic comparator
  and nanoda runs (disclosed patches).

### 1.6 Checklist verdict

| # | Checklist item | Verdict | Evidence |
|---|---|---|---|
| 1 | Statement identity vs Mathlib at pin | PASS | `FermatLastTheorem` (Basic.lean:62) grepped at fc4f59e; comparator vs Mathlib-only challenge; `FinalCheck.lean` derives `FermatLastTheorem`; Buzzard read the statement |
| 2 | L1 literature proof, ≥2 parties, peer-reviewed | PASS | Wiles + Taylor–Wiles, Annals 1995; parties Anthropic / Buzzard-Imperial / literature record |
| 3 | L2 structured proof (human-readable route) | PASS | Darmon–Diamond–Taylor 1995 exposition; PROOF-PATH six steps with named Lean theorems |
| 4 | L3 machine verification (Directive limb) | PASS | separate reproducible process: Anthropic build + comparator + nanoda; Buzzard compile + comparator |
| 5 | L4 independent re-verification | PASS | Buzzard independent compile/comparator/statement read (nanoda caveat recorded) |
| 6 | L5 computational checks | PASS | exact spec computed 6 Dec 2026 (bounded searches, near miss, n=2 witnesses, wrong-variant exclusions) |
| 7 | Axioms standard only | PASS | `[propext, Classical.choice, Quot.sound]` (FinalCheck guard) |
| 8 | Edges honest, no forced edges | PASS | FTA depends_on (prime-exponent reduction traced); c-contra proves_using; c-prime uses_definition; Fermat's Little (000008) explicitly rejected — name kinship only |
| 9 | Attribution honest (discovery/proof/formalisation/verification) | PASS | ai_discovery: none; formalisation evidenced (Claude agents, Peng direction) |
| 10 | "Human checked" withheld | PASS | L6 human reviews = 0 |

**Recommendation: ADMIT.** Records proposed in `proposed-records-flt.json`
(MN-THM-000033, MN-PRF-000060, MN-FML-000042, MN-VRF-000043).

**Edge judgements (pruned, honest):**
- FLT → FTA (`MN-THM-000005`), `depends_on`: the reduction to prime exponents
  traces through Mathlib `FermatLastTheorem.of_odd_primes` and
  `Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt` — prime-divisor
  existence is FTA/Euclid content. Statement-level traced; FTA is not a lemma
  inside the modularity core, and the record says so.
- FLT → `c-contra`, `proves_using`: assume a counterexample → Frey curve →
  modular (Wiles) ∧ non-modular (Ribet) → contradiction. This is the proof's
  spine.
- FLT → `c-prime`, `uses_definition`: the statement and reduction are about
  prime exponents.
- **Rejected:** FLT → Fermat's Little Theorem (`MN-THM-000008`) — despite the
  shared name, Little is about a^(p−1) mod p and plays no logical role in
  FLT's proof or statement. FLT → Bezout (`000007`) / CRT (`000018`) — no
  traced use in the recorded architecture; ambient algebra only. Rejections
  recorded so the graph does not imply kinship that is not there.

---

## 2. Poincaré Conjecture (3D)

### 2.1 Primary sources opened (accessed 6 Dec 2026)

1. Ziyang Qin, Yuan Liao, Ayush Khaitan, Bennett Chow, "A Lean Formalization
   of the Hamilton–Perelman Proof of the Three-Dimensional Poincaré
   Conjecture", arXiv:2609.33842v1 (27 Sept 2026), read in full.
   https://arxiv.org/pdf/2609.33842v1 — artifact:
   https://github.com/qinz1yang/differential-geometry (tag v0.1.3, commit
   `7a48598d35109aa99d1cc678e2724c213cdf4ff3`, Lean/Mathlib v4.33.1).
   Affiliations: Cornell / UCSD / Princeton PLI.
2. FrenzyMath (Zhang, Delaval, Chen, Chen, Xu, Liao, Jiang, Liu, Dong), "An
   AI-Assisted Formalization of the Poincaré Conjecture", arXiv:2610.08329
   (6 Oct 2026), pp.1–11 + verification footnotes read.
   https://arxiv.org/pdf/2610.08329 — repo:
   https://github.com/frenzymath/PoincareConjecture
3. FrenzyMath announcement. https://frenzymath.com/news/poincare-formalization/
4. Independent check archive (Zenodo record 23288534, published 10 Oct 2026,
   v1.0.0): copies frenzymath/PoincareConjecture at commit 62db01a unchanged
   and adds an independent check by Deep Bhattacharjee
   (d.bhattacharjee@erl-forschung.de). http://zenodo.org/records/23288534
5. Djalil Chafai digest, 28 Sept 2026 (FrenzyMath claim status at that date:
   "Independent mathematical review was not established" — pre-dates the
   Zenodo check; both recorded).
   https://djalil.chafai.net/aim/archives/20260928-retrospective.html
6. Wikipedia, "Poincaré conjecture" and "Millennium Prize Problems"
   (Perelman 2002–03; Fields Medal 2006 declined; Clay Millennium Prize
   awarded 18 Mar 2010, declined; only Millennium Problem Clay lists as
   solved). https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture ·
   https://en.wikipedia.org/wiki/Millennium_Prize_Problems
7. Mathlib at pin fc4f59e (local grep):
   `Wanted/Geometry/Manifold/PoincareConjecture.lean` (Junyan Xu, 2024) and
   `Mathlib/Geometry/Manifold/PoincareConjecture.lean`.

> **⚠ Warning — different problem, never conflate.** OpenAI's 4 Dec 2026
> claimed disproof of the **smooth 4D** Poincaré conjecture (six manuscripts,
> lead paper "Exotic four-spheres detected by Khovanov homology", 177pp, plus
> a monopole route) is a different problem from the 3D conjecture admitted
> here. Its Lean target is the negation of smooth 4D Poincaré only (a seventh
> argument, differing from the papers); the PR states "Lean and Comparator
> were not run as part of preparing this PR"; Nature (5 Dec 2026): "yet to be
> independently verified"; a public Lean check by Kim Morrison is in
> progress. Status: **claimed-unverified**, queued separately. Sources:
> https://www.nature.com/articles/d41586-026-03994-0 ·
> https://dev.to/paullovelace/openai-says-its-ai-disproved-the-smooth-4d-poincare-conjecture-what-we-actually-know-1on4
> Nothing about the 4D claim affects the 3D record, and the 3D record must
> never be cited as bearing on it.

### 2.2 Exact formal statements (verbatim)

**Mathlib statement home at the pin** — `Wanted/Geometry/Manifold/PoincareConjecture.lean`
(`variable (M: Type*)`; 𝕊ⁿ macro = `sphere (0: EuclideanSpace ℝ (Fin (n+1))) 1`):

- `:28` `proof_wanted ContinuousMap.HomotopyEquiv.nonempty_homeomorph_sphere [T2Space M] (n: ℕ) [ChartedSpace ℝⁿ M]: M ≃ₕ 𝕊ⁿ → Nonempty (M ≃ₜ 𝕊ⁿ)`
- `:32` `proof_wanted SimplyConnectedSpace.nonempty_homeomorph_sphere_three [T2Space M] [ChartedSpace ℝ³ M] [SimplyConnectedSpace M] [CompactSpace M]: Nonempty (M ≃ₜ 𝕊³)`
- `:37` `proof_wanted SimplyConnectedSpace.nonempty_sdiffeomorph_sphere_three [T2Space M] [ChartedSpace ℝ³ M] [IsManifold (𝓡 3) ∞ M] [SimplyConnectedSpace M] [CompactSpace M]: Nonempty (M ≃ₘ⟮𝓡 3, 𝓡 3⟯ 𝕊³)`

(Also `:43` exotic 7-sphere and `:50` small exotic ℝ⁴ `proof_wanted`s — not
part of this record.) The smooth Poincaré Prop for all n,
`ContinuousMap.HomotopyEquiv.NonemptyDiffeomorphSphere`, is defined at
`Mathlib/Geometry/Manifold/PoincareConjecture.lean:41`; its comment (true for
n=1,2,3,5,6,12,56,61, open for n=4) predates and is unaffected by the Dec 2026
4D claim.

**Qin et al. topological endpoint** (arXiv:2609.33842, verbatim type):

```lean
theorem DifferentialGeometry.Topology.poincare_conjecture
  (M: Type u) [TopologicalSpace M]
  [ChartedSpace (EuclideanSpace ℝ (Fin 3)) M]
  [T2Space M] [CompactSpace M] [SimplyConnectedSpace M]:
  Nonempty (M ≃ₜ Metric.sphere (0: EuclideanSpace ℝ (Fin 4)) 1)
```

"This proves the three-dimensional topological Poincaré statement marked
`proof_wanted` in Mathlib v4.33.1… Both matches were checked in Lean by
applying our endpoints directly, with no additional hypotheses." The other
endpoints: `exists_isManifold_three` (Moise smoothing) and
`smoothPoincareConjecture_holds` (smooth). Universe note: Qin's endpoint is
`Type u`; Mathlib's `proof_wanted` is `Type 0` — the `Type u` endpoint implies
the `Type 0` case, recorded in the FML.

**FrenzyMath endpoints:** `PoincareLib/Topology/Manifold/Poincare/Statement.lean`
defines topological and smooth endpoints over compact, Hausdorff,
second-countable, simply connected 3-manifolds, using Mathlib's charted-space
and simply-connected predicates, concluding homeomorphism / diffeomorphism to
the 3-sphere; `scripts/check_poincare_endpoints.lean` checks full recursive
axiom closures against `[propext, Classical.choice, Quot.sound]` at every
carrier universe. Challenge file: `Comparator/Challenge.lean` (commit
3d7318c, paper footnote 7).

### 2.3 Verification evidence

- **Qin et al.:** build `lake build DifferentialGeometry.Topology.ThreeManifold.Poincare`
  at v0.1.3 / `7a48598…`; four `#print axioms` queries return
  `[propext, Classical.choice, Quot.sound]`; no sorryAx or project axiom.
  Route: Hamilton–Perelman Ricci flow with surgery + finite-time extinction
  via least-area width W, Dini derivative bound, extinction threshold T_*;
  cut-and-cap reconstruction; van Kampen; PL approximation + smoothing.
  "Automated assistance was used for proofs and prose; the authors retain
  responsibility." Incorporates attributed adaptations (Armstrong–Kempe De
  Giorgi, Begué Jordan–Schönflies, ClassificationOfSurfaces, Tau Ceti,
  Kudryashov Riemann mapping).
- **FrenzyMath:** "passes a full Lean build and Comparator verification against
  target statements written using only Mathlib"; configuration also checks
  proofs with the independent Nanoda kernel. Follows Morgan–Tian (2007
  monograph). Preparation from May 2026 (3 AI engineers + mathematicians, ~90
  reviewed milestones); main phase restarted September, "slightly more than
  two weeks", publicly available commercial models, ~$25,000. ~3.2M lines →
  ~2.8M after dependency extraction; ~48% is background infrastructure
  (~650k lines smooth structures alone). Mathematicians reviewed final and
  key intermediate statements; milestone statements reviewed before/in
  parallel. Models: GPT-6-Astra formalised milestone statements; GPT-6-Astra +
  Fable 5.1 statement review. Acknowledged statement reviewers: Zekun Sheng,
  Nan Wu, Wanxu Yang, Hongyu Chen. Developed **independently of Qin et al.**
  (different Ricci-flow interfaces/assemblies).
- **Independent check (Bhattacharjee, Zenodo 10 Oct 2026):** static scan of
  23,559 proof files (3,061,741 lines) — no sorry/axiom/native_decide/escape
  hatch; statement audit against the Comparator challenge; chained CI build
  with `#print axioms` + leanchecker kernel replay; plus C/C++/Julia/Regina
  object checks (triangulated S³ homology, binary icosahedral group of the
  Poincaré homology sphere, Ricci flow on round S³). File md5
  4c736287f47521f0f109e84528bf09af. Caveats: single named rebuilder; the
  Zenodo record's creators are the FrenzyMath authors (the check itself is
  Bhattacharjee's, archived with the code); Chafai's 28 Sept digest said
  independent review "was not established" — that pre-dates the 10 Oct check.
- **Dual formalisation:** two mutually independent formalisations (Qin et al.
  and FrenzyMath, different interfaces and assemblies) prove the same Mathlib
  statement — independent reproduction of the theorem, not just of one
  codebase.
- **Cross-version caveat:** both formalisations targeted Mathlib v4.33.1;
  MATHNET's pin is v4.36.0 (fc4f59e). The `proof_wanted` statement at the pin
  was grepped verbatim above (Wanted/…:32, :37). Recorded as a caveat,
  mirroring RH/FLT.

### 2.4 L1–L6 judgements

- **L1: PRESENT, peer-reviewed.** Perelman 2002–03 (three preprints, <70pp);
  Kleiner–Lott, Geometry & Topology 2008; Morgan–Tian monograph 2007
  (>500pp expansion); Clay Millennium Prize awarded 18 Mar 2010. Distinct
  parties: Qin et al. (Cornell/UCSD/Princeton PLI), FrenzyMath (Peking
  University/BICMR and others), Bhattacharjee, literature record. ≥2 parties
  satisfied.
- **L2: PRESENT, genuinely.** Complete human-readable accounts exist
  (Morgan–Tian; Kleiner–Lott). Structured steps: Ricci flow deforms the metric
  toward roundness; surgery cuts and caps neck pinches; finite-time
  extinction (width argument with extinction threshold T_*); reconstruction
  identifies the original manifold as a connected sum of spherical pieces;
  simple connectedness (van Kampen) kills all pieces except S³; Moise
  smoothing lifts the smooth result to the topological statement. FrenzyMath's
  ~90 reviewed milestones give the same architecture in milestone form.
- **L3: PRESENT via separate reproducible process.** FrenzyMath comparator
  against Mathlib-only targets + Nanoda configuration; Qin direct application
  to the Mathlib `proof_wanted` endpoints; standard axioms in both. MATHNET
  did not type-check these proofs locally.
- **L4: PRESENT, with caveats.** Bhattacharjee's independent rebuild +
  leanchecker kernel replay + statement audit (Zenodo, 10 Oct 2026), plus two
  mutually independent formalisations of the same Mathlib statement. Caveats:
  one named rebuilder; record creators are FrenzyMath authors; the 28 Sept
  "independent review not established" digest pre-dates the check. This is
  weaker than RH's Sutherland + Lean FRO evidence. **Fallback arithmetic if
  the coordinator/Gemini downgrades L4: strength 72, depth 4/6 — still
  Established (L1+L2+L3 present, 0 open critical challenges).**
- **L5: NOT APPLICABLE, with justification.** The statement quantifies over
  arbitrary closed simply connected 3-manifolds; no exact finite instance
  procedure decides homeomorphism to S³ for arbitrary manifolds. Finite
  triangulation/Regina checks (as in Bhattacharjee's object checks) instance
  finite complexes and specific objects, not the universal statement.
  Requires an L5 allowlist entry for MN-THM-000034 (staging fix).
- **L6: PRESENT, open, 0 human reviews, 0 open critical challenges.**
  "Human checked" remains withheld.

**Strength projection: L4 present → (20+15+25+20+5)/90 = 94, depth 5/6,
Established. L4 downgraded → 72, depth 4/6, still Established.**

### 2.5 Credit lines

- **Proposer:** Henri Poincaré, 1904.
- **Proof:** Grigori Perelman, 2002–03, completing Richard Hamilton's
  Ricci-flow programme; Clay Millennium Prize 2010 (declined).
- **Formalisation:** (a) Ziyang Qin, Yuan Liao, Ayush Khaitan, Bennett Chow,
  27 Sept 2026 (automated assistance used, models unspecified in sources
  opened — recorded as unspecified, never invented); (b) FrenzyMath (Zhang,
  Delaval, Chen, Chen, Xu, Liao, Jiang, Liu, Dong; Peking University/BICMR
  and others), 6 Oct 2026 — GPT-6-Astra formalised milestone statements and
  most proofs, Claude Fable 5.1 helped review statements, mathematicians
  reviewed milestones. **AI role: formalisation evidenced; discovery none**
  (formalisation of Perelman's proof).
- **Verification:** Deep Bhattacharjee, independent rebuild + kernel replay +
  statement audit, 10 Oct 2026; FrenzyMath comparator + Nanoda configuration;
  Qin endpoint application to Mathlib `proof_wanted`s.

### 2.6 Checklist verdict

| # | Checklist item | Verdict | Evidence |
|---|---|---|---|
| 1 | Statement identity vs Mathlib at pin | PASS | `SimplyConnectedSpace.nonempty_homeomorph_sphere_three` (Wanted/…:32) + smooth (:37) grepped at fc4f59e; Qin endpoint application; FrenzyMath Mathlib-only comparator targets |
| 2 | L1 literature proof, ≥2 parties, peer-reviewed | PASS | Perelman 2002–03; Kleiner–Lott 2008; Morgan–Tian 2007; Clay 2010 |
| 3 | L2 structured proof | PASS | Morgan–Tian / Kleiner–Lott human-readable route; Qin §2 architecture; FrenzyMath milestones |
| 4 | L3 machine verification (Directive limb) | PASS | separate reproducible process: comparator + Nanoda (FrenzyMath); endpoint application (Qin) |
| 5 | L4 independent re-verification | PASS (caveats) | Bhattacharjee rebuild + leanchecker replay; dual independent formalisations; fallback arithmetic recorded |
| 6 | L5 computational checks | PASS (n/a justified) | universal topological statement; no finite instance procedure; allowlist entry required |
| 7 | Axioms standard only | PASS | `[propext, Classical.choice, Quot.sound]` both formalisations, all carrier universes (FrenzyMath scripts) |
| 8 | Edges honest, no forced edges | PASS | zero theorem edges — prerequisites `[]`; concept edges judged and rejected (below) |
| 9 | Attribution honest | PASS | ai_discovery: none; formalisation evidenced; Qin models unspecified |
| 10 | "Human checked" withheld | PASS | L6 human reviews = 0 |
| 11 | 4D claim not conflated | PASS | warning box §2.1; separate queue entry claimed-unverified |

**Recommendation: ADMIT.** Records proposed in
`proposed-records-poincare.json` (MN-THM-000034, MN-PRF-000061,
MN-FML-000043, MN-VRF-000044). FML home: `mathlib_declaration:
SimplyConnectedSpace.nonempty_homeomorph_sphere_three`, file
`Wanted/Geometry/Manifold/PoincareConjecture.lean`, line 32,
`declaration_home: mathlib` with proof_wanted note (T20 Wanted-home staging
caveat, §6).

**Edge judgements (zero-edge, explicit):** prerequisites `[]`, no dependency
records. Judged and rejected: `c-cont` / `c-limit` (continuity and limits are
ambient infrastructure for Ricci flow, not a traced dependence on the recorded
concepts); `c-contra` (the extinction argument is direct estimation, not a
contradiction argument in the recorded sense); no existing MATHNET theorem is
a logical prerequisite of the recorded proof architecture. Zero edges is the
honest graph position; forcing one would misstate the dependence structure.

---

## 3. Weil Conjectures

### 3.1 Primary sources opened (accessed 6 Dec 2026)

1. Axiom, Weil project page (Lean Reservoir). Lean v4.34.0-rc2; follows
   Freitag–Kiehl (1988); built on Mathlib + Stacks Project in Lean.
   https://reservoir.lean-lang.org/@AxiomMath/Weil
2. LeanEval problem page, `weil_conjectures` (statement by Junyan Xu,
   outsider, active since August; source Deligne 1974).
   https://lean-lang.org/eval/problems/weil_conjectures/
3. VibeMathLab, "Axiom's eleven Lean proofs" (1 Dec 2026, read in full).
   https://vibemathlab.com/news/axiom-eleven-lean-proofs-leaneval-weil-conjectures-2026-12
4. Honesty.tools audit of AxiomMath/Weil (6 Nov 2026).
   https://www.honesty.tools/blog/axiom-weil-lean-reading-note/
5. Buzzard, Xena 12 Nov 2026 (Axiom classification statement / Tau Ceti
   definitions). https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
6. WS-I sources (Sernau grh-lean cross-reference check, §3.5).

### 3.2 Exact formal statements (verbatim)

**Axiom's four declarations** (Reservoir page): rationality
`AlgebraicGeometry.exists_mul_zetaSeries_eq`; functional equation
`Weil.prod_aeval_inv_rationalFrobeniusCharpolyReverse_zpow_eq` (via Poincaré
duality); Riemann-hypothesis part (Deligne) `Weil.satisfiesWeilEstimate`, with
original form `Weil.exists_zetaSeries_mul_prod_even_eq_prod_odd` (f₀=1−t,
f₂d=1−q^d t, |roots|=q^{j/2}); Betti numbers
`Weil.natDegree_rationalFrobeniusCharpolyReverse_eq_bettiNumber` (via Artin
comparison). Deligne's theorem is reached via Stacks `LAdicSheaf.weightBound`
(Tag 03VH), Laumon Fourier route (in StacksFrontier). Axiom also proves the
LeanEval statement verbatim as
`LeanEval.AlgebraicGeometry.WeilConjectures.weil_conjectures` (Mathlib-only
definitions). ~980 modules "written by AI agents… code has not yet been
reviewed by humans"; standard axioms only (per Axiom); `#print axioms` example
shown on the page. Where Freitag–Kiehl is defective, the standard meaning is
used and docstrings flag the differences.

**LeanEval statement:** `weil_conjectures`, written by Junyan Xu (an outsider
to both formalisation teams), source Deligne, "La conjecture de Weil. I",
Publ. Math. IHÉS 43 (1974) 273–307. **An accepted solution exists:** "Claude
Opus 5.5 and earlier Claude Opus models (human-orchestrated)", submitter
@littlebin530, **accepted 10 Nov 2026, Verification Passed — original CI run**,
first accepted solution, public when submitted. Production: most proof code
by Claude Code agents (Opus 5.5 and earlier); humans supplied statements,
definitions, blueprint, architecture, and review of definitions. Repo:
`formal-arithmetic-geometry/weil-conjectures` (ten authors incl. Ruochuan Liu,
Christian Merten, per VibeMathLab).

**Mathlib at the pin:** no Weil-conjectures statement declaration exists at
fc4f59e (grep empty, 6 Dec 2026). There is no vetted Mathlib statement home —
central to the gate below.

### 3.3 Verification evidence — and a correction to the parent lead

The parent lead said "self-reviewed, not human-reviewed; admit only with
independent verification". Re-verification splits this in two:

- **Axiom's own formalisation: self-reviewed.** LeanEval has **not** accepted
  Axiom's submissions (Carina Hong, 24 Nov 2026: "technical challenges for
  LeanEval to accept them"). The repo ships Comparator settings but reports no
  Comparator run and no automated build. The Honesty.tools audit (AxiomMath/Weil
  @27cdb2049be62ee2911429b47f54774078450e32) statically scanned 980 files —
  PASS (0 sorry/admit/sorryAx/native_decide/ofReduce/axiom/opaque/unsafe/
  skipKernelTC), I–IV declarations present, pins Stacks 012108f61d7f, Mathlib
  16edf57de7, toolchain v4.34.0-rc2 — but **the lake build was BLOCKED
  (toolchain absent) and `#print axioms` was not run**, so kernel/three-axiom
  claims stay open from that audit. VibeMathLab's author likewise searched
  files (no sorry/axioms/native_decide outside challenge files) but did not
  build.
- **Independent verification EXISTS — via a different formalisation.**
  LeanEval accepted the independent `formal-arithmetic-geometry/weil-conjectures`
  solution on 10 Nov 2026 (Comparator CI passed) against Junyan Xu's
  outsider-written, Mathlib-only statement. Two independent formal proofs of
  the same statement now exist. The parent lead's "admit only with independent
  verification" condition is therefore **met on the verification axis** — what
  blocks admission this cycle is the statement-home shape (§3.4), not
  verification.

### 3.4 L1–L6 judgements

- **L1: PRESENT, peer-reviewed.** Deligne 1974 (Weil I); Weil II; Freitag–Kiehl
  1988 textbook route. Parties: Axiom, formal-arithmetic-geometry team,
  LeanEval, literature record.
- **L2: PRESENT.** Freitag–Kiehl route with Laumon simplification is a
  human-readable architecture.
- **L3: PRESENT via separate reproducible process** for the accepted
  formalisation (LeanEval Comparator CI, 10 Nov 2026). Axiom's L3 is
  self-reported only (build blocked in the independent audit).
- **L4: PRESENT.** Independent authorship (two teams) + LeanEval CI acceptance
  against an outsider-written statement.
- **L5: future exact spec available** — exact point counts for curves over
  finite fields (e.g. #E(𝔽_q) against Frobenius eigenvalue bounds |α|=√q
  instances). Not computed this cycle (no record proposed).
- **L6: open, 0 human reviews.**

**Gate (exact):** statement-home / T20 remedy. MATHNET's FML shape requires a
Mathlib statement home (`mathlib_declaration` + file + line at the pin, T20).
No Mathlib Weil definition exists at fc4f59e. The LeanEval statement is a
comparator-checked **external** statement — the same blocker shape as WS-I's
GRH-Dirichlet §1.3. Remedies, in order of preference: (1) an upstream Mathlib
Weil-conjectures definition (then comparator against it, as for FLT);
(2) a T20 guard extension admitting comparator-checked external statements
with the same criteria RH's certification used. Until one lands, Weil is
**admit-ready but queued**.

**Recommendation: QUEUE — `verification_status: community-verified`, gate =
statement-home/T20 remedy.** No records proposed this cycle (parent task
requested records only for FLT/Poincaré in any case). Projected strength if
admitted with L5 spec: 95, depth 6/6 (L1 20 + L2 15 + L3 25 + L4 20 + L5 10 +
L6 5).

### 3.5 Credit lines + Sernau cross-reference

- **Proposer:** André Weil (1949 conjectures). **Proof:** Pierre Deligne
  (1974, RH part; rationality/functional equation/Betti via Grothendieck's
  programme and Deligne). **Formalisation:** Axiom (AI agents, announced
  6 Nov 2026; 11,352 new lines on the Stacks library) and, independently,
  formal-arithmetic-geometry team (Claude Code agents, Opus 5.5 and earlier,
  human-orchestrated; accepted 10 Nov 2026). **Verification:** LeanEval
  Comparator CI (accepted solution); Honesty.tools static audit (Axiom,
  partial). **AI role: formalisation evidenced; discovery none.**
- **Sernau grh-lean cross-reference (parent asked):** WS-I sources show only
  Stepanov Weil-bound ancestry ("a descendant of Stepanov's"; an Alpöge
  timeline item "qN = M^k + R sign-only Weil/Deligne prototype") and
  Siegel–Weil formulas in the library list. **No Weil-conjectures /
  Frobenius-eigenvalue-bound formalisation exists in the Sernau/Alpöge RH
  work.** The "Maynard 'a historic milestone'" line in WS-I sources is RH
  reception, not Weil. No cross-reference edge is warranted.

---

## 4. Navier–Stokes Existence and Smoothness

Presented as (a) forced blow-up, (b) unforced blow-up, (c) smoothness —
distinctly, because they have different evidence and different gates.

### 4.1 Primary sources opened (accessed 6 Dec 2026)

1. Wikipedia, "Navier–Stokes existence and smoothness" (read in full;
   Fefferman A/B/C/D; spinning-top construction; 6 Oct 2026 fidelity paper).
   https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_existence_and_smoothness
2. OpenAI, "Navier–Stokes solution" (8 Sept 2026).
   https://openai.com/index/navier-stokes-solution/
3. Bastounis–Circelli–Hansen, arXiv:2610.08144 (6 Oct 2026).
   https://doi.org/10.48550/arXiv.2610.08144
4. Buzzard, Xena 12 Nov 2026 (NS compile + kernel arena + divergence warning).
   https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
5. Qourat review (through 2 Dec 2026).
   https://qourat.com/research/navier-stokes-existence-and-smoothness/
6. Clay update page ("apparently settled", 11 Sept 2026; process "deliberately
   unhurried", no prize). https://www.claymath.org/news/millennium-prize-problems-update/
7. Alpöge–Buckmaster unforced claim: QED.bot record
   https://qed.bot/s/millennium-navierstokes and VibeMathLab
   https://www.vibemathlab.com/news/navier-stokes-euler-blowup-claims-2026-11

### 4.2 The Fefferman statements

Fefferman (Clay problem statement, 2000): **A** = smoothness on ℝ³ (f=0);
**B** = smoothness on 𝕋³ (f=0); **C** = breakdown on ℝ³ (smooth force f
allowed); **D** = breakdown on 𝕋³. ¬A⇒C, ¬C⇒A, ¬B⇒D, ¬D⇒B; solving any one
solves the Millennium problem. The real-analytic-force variant is separate
(not Clay). **Mathlib at the pin:** no Navier–Stokes statement declaration
exists at fc4f59e (grep empty, 6 Dec 2026) — no vetted statement home.

### 4.3 (a) Forced blow-up — OpenAI, 8 Sept 2026 (Clay C/D)

OpenAI's primary post: internal model "significantly more capable than GPT-6
Astra", ~10,000 agents, 88h to result (5 Sept), Lean formalisation +17h via
GPT-6 Astra; initially smooth fluid at rest + smooth force, finite energy,
finite-time singularity; "establishing statement 'C' (and also 'D')"; will not
claim the prize. 166-page paper + Lean formalisation. Construction:
spinning-top, ℓr~τ^{1/2}, ℓz~τ^{1/2−h}, ‖v‖∞→∞ as t→1⁻, energy→0; force
defined as residual f=ℛ(u,p) extended smoothly (Lemmas 10.2/10.3).

**Machine verification of the encoded statements is substantial** (parent lead
"establish independent verification status" — answered: rebuilds exist):
Buzzard compiled the 640K-line formalisation ("compiles fine on my laptop");
the kernel-arena page demonstrates acceptance by multiple kernels + Lean's
official kernel; Santibañez-Leal's September audit replays NS + Euler with the
Lean kernel; an independent checker reports reproducing the encoded statements
with Lean + nanoda; comparator tests were run ("whilst all the tests above
have been run for the Navier-Stokes work" — Buzzard). Wikipedia (as of
18 Sept 2026): "the proof of statement (C) has not yet been independently
verified" refers to the mathematical claim, not the encoded build.

**The blocker is statement fidelity + L1/L2:**
- No Mathlib vetted NS statement exists; the encoding of Fefferman's
  conditions (1)–(11) (decay, energy, periodicity errata) lives in project
  definitions, with **no published named-expert fidelity audit** mapping the
  Lean C/D to Fefferman that survives scrutiny.
- Bastounis–Circelli–Hansen (arXiv:2610.08144) prove the formalised Lean proof
  **does not correspond** to the natural-language proof of blow-up (e.g. an
  estimate compared with Lemma 8.6 requires one more input derivative in
  Lean). They distinguish (i) proving a formal statement from (ii) a
  semantically faithful translation; compilation addresses only (i). Their
  paper does **not** establish the NL proof false — it establishes Lean≠NL
  translation in examined examples. Consequence: the NL paper cannot serve as
  L1 literature proof for the Lean claim, and the Lean proof's intermediate
  semantics diverge from the paper. Buzzard: "there are instances where the
  pdf proof and the Lean proof diverge… who knows if the pdf proof is OK";
  experts are informalising the Lean back to English rather than reading the
  PDF.
- Constantin–Ignatova–Vicol (17 Sept 2026, arXiv:2609.20803): analytic forcing
  yields regularity at the proposed singular point under symmetry/growth
  assumptions → OpenAI's method does not extend to analytic force, hence not
  to A/B (zero force is analytic).
- Clay (11 Sept 2026): problem "has apparently been settled", process
  "deliberately unhurried", no prize announced; problem register: **Active**.
  "Apparently settled" is explicitly not verification.

**L1–L6:** L1 absent (no peer-reviewed literature proof; NL↔Lean divergence);
L2 absent (no reconciled human-readable account); L3 present **for the encoded
statements only** (rebuilds/kernels exist) but the encoded statements are not
established as Fefferman C/D; L4 present for the encoding, not for the Clay
claim; L5/L6 moot. **Gate (exact):** independent statement-fidelity audit by
named PDE experts (Lean definitions of solution / smooth / decay / energy vs
Fefferman (1)–(11) including errata) + comparator against an independently
written Fefferman-faithful challenge + a human-readable account reconciled
with the Lean (informalisation) or journal peer review. **Verdict: HOLD.**
Queue `verification_status: claimed-unverified` (formalized claim; fidelity
unestablished), with the NL↔Lean correspondence recorded as contested in the
gate text.

### 4.4 (b) Unforced blow-up — Alpöge–Buckmaster, 20 Nov 2026

79pp paper: Theorem 1.1 (blowup on ℝ³+𝕋³ from a backward discretely
self-similar profile, rate (T−t)^{−1/4} in Ḣ¹), Theorem 7.1 (profile near an
approximate one satisfying certificate inequalities). **The certificate is not
public** — only its hash
`3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5`; the
128-bit Arb/FLINT interval check is neither in the repo nor in the
formalisation. Lean v4.33.1, ~2,270 files, ~600k lines @ad53419, proves
**conditional** statements only (profile ⇒ BreakdownOnSpace/Torus;
certificate-in-formal-sense ⇒ weak profile), Comparator configs standard
axioms; contains no certificate data → does not prove unconditional blowup.
README: 20 Nov patch to cell-layer statements, **not rebuilt after patch at
assembly**; Qourat (2 Dec): an outside checker reported all six Lean statement
comparisons passed on the patched revision — still conditional. Tao (20 Nov):
strategy broadly clear / expected path, paper technically human-readable, more
work needed for a professional proof; heavy AI (Claude) usage; authors used
Anthropic models throughout (paper §1.6). Correctness **not confirmed**
(Wikipedia). Euler companion: Alpöge–Buckmaster–Coiculescu, 55pp.

**Gate (exact):** publish the certificate matching hash 3f7a… + independent
interval-arithmetic verification + rebuilt patched package + comparator
against a Fefferman-faithful A/B-negation challenge + expert review.
**Verdict: HOLD — claimed, do not admit.** Queue `claimed-unverified`.

### 4.5 (c) Smoothness A/B

**Open** unless (b) verifies. (a)'s method provably does not extend
(Constantin–Ignatova–Vicol); the analytic-force variant is open. The
Buckmaster/Alpöge vs OpenAI priority dispute is recorded as attribution
context, not evidence.

**Recommendation: HOLD (admit nothing).** Two queue entries (forced C/D,
unforced) with the gates above; A/B recorded open inside both entries' notes.

---

## 5. Yang–Mills Existence and Mass Gap

### 5.1 Primary sources opened (accessed 6 Dec 2026)

1. Papex, "Yang–Mills assessment" (Gross group assessment of 10 Nov 2026,
   35pp; sources checked 11 Nov 2026; read in full).
   https://papex.org/blog/yang-mills-assessment-openai-lean-proof
2. Jenny Lorraine Nielsen, "The OpenAI Yang–Mills Formalization Does Not
   Establish Existence" (Nov 2026; read in full).
   https://philarchive.org/archive/NIETOA-3
3. CASRAI report (Woit, "The Yang-Mills Publicity Stunt", 11 Nov 2026).
   https://casrai.org/news/ai-rivals-physics-mathematical-challenge-2026
4. Qourat review (Clay status Unsolved, 2 Dec 2026).
   https://qourat.com/research/yang-mills-existence-and-mass-gap/
5. Wikipedia, "Yang–Mills existence and mass gap" (Jaffe–Witten statement).
   https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_existence_and_mass_gap

### 5.2 Exact statements

**Clay / Jaffe–Witten (2000), verbatim:** "Yang–Mills Existence and Mass Gap.
Prove that for any compact simple gauge group G, a non-trivial quantum
Yang–Mills theory exists on ℝ⁴ and has a mass gap Δ > 0. Existence includes
establishing axiomatic properties at least as strong as those cited in
Streater & Wightman (1964), Osterwalder & Schrader (1973) and Osterwalder &
Schrader (1975)." Jaffe–Witten requirements (Nielsen's E1–E5): (E1) Wightman
axioms W0–W3 incl. spectrum condition and vacuum uniqueness; (E2)
non-triviality (not free/generalized free; OPE with asymptotic-freedom
singularities, stress-energy tensor, perturbative agreement); (E3) Yang–Mills
identity (quantisation of the classical Yang–Mills Lagrangian); (E4) on ℝ⁴
(infinite-volume limit taken, unique theory); (E5) for any compact simple G.

**OpenAI formal claim** (`ChallengeSpec.lean:186–188`, repo
yang-mills-group/OpenAI-YM-20261028, submitted 28 Oct 2026):

```lean
def JointExistence : Prop := ∀ g : GaugeGroup, g.IsSimple →
  ∃ C : WilsonFamily g, WilsonRegularity C ∧ ∀ p : ℕ → ℕ, StrictMono p →
  ∃ q : ℕ → ℕ, StrictMono q ∧ ∃ T : Hierarchy C, T.Properties (p ∘ q)
```

i.e. for every volume sequence p there is a **subsequence** q and a hierarchy
with the stated properties along p∘q. Mass gap explicitly out of scope.
Informal manuscript (1,147pp) **not released**. **Mathlib at the pin:** no
Yang–Mills statement declaration at fc4f59e (grep empty, 6 Dec 2026).

### 5.3 Verification evidence (Gross group, 10 Nov 2026)

Gross (chair), Douglas, Jaffe, Klebanov, Nekrasov (Nissim + Rajasekaran joined
2 Nov). Verdict: "a relativistic quantum field theory satisfying the Wightman
axioms can be constructed as a scaling limit of four-dimensional Wilson
lattice gauge theory for any simple compact gauge group"; "It does not prove
that the infinite-volume limit is unique or that there is a mass gap."
Construction: (1) continuum limit at fixed volume (whole sequence),
(2) infinite volume **subsequentially only** (compactness), (3) decompose into
pure phases → Osterwalder–Schrader → Wightman reconstruction. Jaffe–Witten
table: nontrivial QFT ✓ (submission's Wightman version), local fields ✓ (some
short-distance checks), short-distance behaviour partial (OPE with error
bounds, "does not show that it matches perturbative predictions";
asymptotic-freedom scaling ✓), mass gap ✗ ("no evidence for or against").
Checks: clean rebuild Lean 4.32.0, 9,470 modules, ~184min, zero errors; 9,477
files match manifest; 250,319 declarations, no added axioms/sorry; principal
proofs standard axioms only. Comparator passed 30 Oct (OpenAI public target
`YangMills.jointExistence`), 3 Nov (group combined target — the public target
"omitted some connections to lattice construction"; assessment rests on the
stronger target), 5 Nov (OPE check); 4 controls behaved. Group adapters A1–A8
incl. bridges to independently-formulated OS axioms + separate lattice repo
(scope-limited). Human review "extensive (but not exhaustive)" of definitions.
Limits stated by the group itself: "We do not claim to fully understand the
proof yet" (Astra-assisted digestion); Lean sources only; Comparator on macOS
dev launcher (no hostile-code isolation test); "**An additional external
kernel implementation was not used**"; code-quality concerns (100,168/250,319
declarations used; names like `Cake`, `Kitchen.lean`); independence: only
OpenAI connection is Astra use, no Clay connection; "does not certify the
full Jaffe–Witten problem". Gaps (§8): uniqueness/convergence, continuum
probability measure, uniform mass gap, Wilson loops/area law, single-particle
spectrum; perturbative agreement to all orders unproved; free-field exclusion
"does not rule out every description in terms of composites of Gaussian
fields". Second OpenAI submission 4 Nov (perturbative matching) listed
work-in-progress; 25 Nov summary reports finite-order matching, reference
agreement under human review (Qourat); still no Δ.

### 5.4 The fidelity dispute (why "existence" cannot be recorded as Clay-proved)

- **The Gross group adopts a weaker criterion than Jaffe–Witten.** The group
  acknowledges Jaffe–Witten "regards a subsequential limit obtained via
  compactness as insufficient, unless additional arguments establish the
  requisite properties"; group standard: "Under the existence criterion
  adopted here, we are not requiring a precise characterization of the vacuum
  state."
- **Woit (11 Nov 2026):** Clay framing "extremely misleading"; Jaffe–Witten
  excludes weak-existence (compactness) unless additional properties (mass
  gap, axioms) are established; OpenAI produced exactly that sort of
  existence without separately establishing mass gap/comparable properties;
  criticises withholding the 1,147pp manuscript.
- **Nielsen (Nov 2026) — seven independent structural reasons** (read in full;
  deficiencies "structural, requiring fundamental redesign"): (1) subsequential
  convergence does not establish a unique theory (E4 fail — compactness step
  (1) done, steps (2)(3) omitted; README: "The volume limit allows
  refinement"); (2) the non-triviality TraceTest excludes only finite Wick
  profiles, not generalized free fields with continuous spectral density
  (E2 fail; README concedes "general exclusion of continuous-mass generalized
  free fields… outside its scope"); (3) no uniqueness of contact prescription
  (E3 fail; README: "Uniqueness over other contact prescriptions… outside the
  claim"); (4) definitional adequacy (gauge-group bridge relies on a
  `generates` axiom and drops connectedness; Wilson measure unguarded against
  zero partition function; plaquette structure concerns); (5) human
  understanding absent (150,151 of 250,319 declarations off the dependency
  path; no human has publicly reported reading the 9,457 YM/ files; Clay
  standard is "general acceptance in the mathematics community"); (6) universe
  polymorphism (construction instantiated at Type 0; exclusion strength at
  level 0 unverified); (7) no verification that the construction is Yang–Mills
  (multi-layer bridge from Wilson action unverified by any human; E3 fail).
  Nielsen's correct-proof checklist: full-sequence convergence; OS/Wightman
  incl. reflection positivity for the full theory; exclusion of all
  generalized free fields; uniqueness of limit and contact prescription;
  identification as quantised Yang–Mills (all-orders perturbative matching);
  human-readable exposition. The formalisation establishes (1) only
  subsequentially, (2) partially, fails (3), disclaims (4), does not attempt
  (5), fails (6) entirely.
- **Cohen note (aixiv 2611.03404):** phase uniqueness open (one phase ⟺
  clustering ⟺ UniqueHeat ⟺ character space ≤1 point, proved in Lean inside
  OpenAI objects; no hypothesis distinguishes one phase from a mixture).
- **Clay status: Unsolved** (Qourat, 2 Dec 2026).

### 5.5 L1–L6 judgements and gate

L1 absent (no literature proof of Clay-standard existence; informal manuscript
withheld); L2 absent (no human-readable account; group does not claim to
understand the proof); L3 present **for the encoded `JointExistence` only**
(rebuild/comparator/adapters are real) but the encoding's fidelity to the Clay
standard is actively contested by named experts; L4 partial (independent
rebuild by Gross group, but no external kernel, and the group verifies a
weaker criterion); L5/L6 moot. **Gate (exact):** resolution of the fidelity
dispute — community/Clay acceptance that the adopted criterion plus additional
properties meet Jaffe–Witten, **or** a strengthened construction (uniqueness of
the infinite-volume limit; nontriviality excluding generalized free fields;
contact-term control; all-orders perturbative agreement) — plus external-kernel
replay and a released informal proof / human understanding. The full problem
additionally requires a mass gap Δ>0, which no current claim attempts.

**Recommendation: QUEUE — `claimed-contested`, do not admit.** Two queue
entries: Yang–Mills existence (claimed-contested, gate above); mass gap
recorded open with no claim.

**Credit lines:** Proposers Jaffe–Witten (Clay, 2000). Claim: OpenAI
(internal model; NL 9 Sept 2026, Lean completed 16 Oct 2026, announced
26 Oct 2026). Verification (of the encoding, weaker criterion): Gross group,
10 Nov 2026. Contest: Woit (11 Nov 2026), Nielsen (Nov 2026), Cohen. AI role:
claimed proof generation + formalisation; discovery **claimed, not
established** — MATHNET records no discovery.

---

## 6. What each admission would change in MATHNET

**Current status bar (computed 6 Dec 2026 from `model/evidence_layers.py` on
the staged 32-theorem model):** 32 Established; strength sum 2416 → mean
strength 75.5 (displayed 76); depth sum 159 → mean depth 4.96875; L4 present
1/32 (RH only). "Human checked" withheld (0 independent human reviews).

| Admission | Field | Level | Strength / depth | Status-bar effect |
|---|---|---|---|---|
| FLT (MN-THM-000033) | Number theory | 4 (advanced) | 95, 6/6 | Established 32→33; mean strength 76.09; mean depth 5.0; L4 2/33 |
| + Poincaré 3D (MN-THM-000034), L4 present | Geometry | 4 (advanced) | 94, 5/6 | Established 34; mean strength 2605/34 = 76.62 → 77; mean depth 170/34 = 5.0; L4 3/34 |
| + Poincaré, L4 downgraded (fallback) | Geometry | 4 | 72, 4/6 | Established 34; mean strength 2583/34 = 75.97 → 76; mean depth 169/34 = 4.97; L4 2/34 |
| Weil (future, after gate) | Number theory (arithmetic geometry) | 4 | projected 95, 6/6 | +1 Established; L4 +1 |
| Navier–Stokes / Yang–Mills | — | — | — | no change (held/queued; no records) |

"Human checked" remains withheld in every branch (L6 human reviews stay 0;
L4 machine re-verification is not human comprehension).

**Field/level notes.** FLT: Number theory, level 4, difficulty advanced,
legacy_id `fermat-last-theorem`; TECHNIQUE_BUCKET proposed **Contradiction**
(the Frey-curve contradiction is the proof's spine; Modular/Algebraic is a
defensible alternative — coordinator to confirm). Poincaré: **Geometry**
(existing field; a new "Topology" field would break field-scoped tests — flag
for coordinator if topology is ever split out), level 4, advanced,
legacy_id `poincare-conjecture-3d` (avoids collision with the 4D claim);
TECHNIQUE_BUCKET **Geometric**.

**Learn glossary needs.** FLT: Frey curve, modularity, Galois representation,
cusp form, level lowering — Levels 0–1 define via plain language + worked
n=2/n=3 instances (3-4-5 triangle; 6³+8³=728 vs 9³=729). Poincaré: manifold,
simply connected, homeomorphic/diffeomorphic, Ricci flow, surgery, 3-sphere —
loop-shrinking intuition first (every loop shrinks to a point ⇒ sphere).
Weil (future): finite field, zeta function, Frobenius eigenvalues, Betti
numbers. Navier–Stokes / Yang–Mills: no glossary until admitted.

**Staging fixes required (coordinator-owned, analogous to RH F1–F5):**
1. Comp-run entries: FLT exact spec (§1.4) into `comp-checks-run.json` +
   T16 re-pin; Poincaré `not_applicable` entry + L5 allowlist entry for
   `MN-THM-000034` in `evidence_layers.py`.
2. TECHNIQUE_BUCKET entries: `fermat-last-theorem` → Contradiction (or
   Modular/Algebraic if coordinator prefers); `poincare-conjecture-3d` →
   Geometric.
3. Stage counts/scope: 32 → 34 theorems; scope note updated; `fta`
   (MN-THM-000005) `dependents` gains MN-THM-000033 (prerequisite symmetry).
4. Poincaré Wanted-home: T20 must accept `Wanted/Geometry/Manifold/PoincareConjecture.lean:32`
   as the statement home (`proof_wanted` declaration), or the FML home moves
   to the smooth Prop at `Mathlib/Geometry/Manifold/PoincareConjecture.lean:41`
   with a note — WS-J recommends the Wanted home (it is the exact statement
   both formalisations prove).
5. Cross-version statement caveats recorded in both FMLs (FLT v4.33.0 →
   fc4f59e; Poincaré v4.33.1 → fc4f59e), mirroring RH.
6. L2 note override for community_certification (as RH F5) so the structured
   proof is labelled as the literature route, not a local replay.

---

## 7. Axiom's other formalisations (for the queue)

From VibeMathLab (1 Dec 2026) + Axiom Reservoir pages. All eleven results were
proved by mathematicians 1974–2022; Axiom claims no sorry, standard axioms
only. **Status: self-reviewed ("self-assessed"); LeanEval has NOT accepted
Axiom's submissions; no independent build on record as of 1 Dec 2026** (Weil
excepted — community-verified via the independent accepted solution, §3).
Six rest on Axiom's Stacks library; five group results rest on Axiom's
classification formalisation (announced 26 Oct 2026 as "first complete
computer-checked proof", README "sorry-free"; each also in hypothesis form).
Buzzard (12 Nov 2026) on the classification statement: it rests on ~5,600
crucial definition lines in Tau Ceti (900+ files, 250K+ lines imported); "I
have not yet met any human who claims to have carefully checked that the
definitions of the sporadic groups in Tau Ceti are correct"; the strongest
evidence the statement is correct is that Axiom's code proves it. The 29 Nov
Ramanujan release also included conditional ERH (assumed three published
theorems) — none of the eleven takes a published theorem on trust.

| # | Result | Original proof | Size (lines) | Status |
|---|---|---|---|---|
| 1 | Weil conjectures | Deligne 1974 | 11,352 new (on Stacks lib) | **community-verified** (independent accepted solution) |
| 2 | Faltings's theorem (Mordell) | Faltings 1983; Vojta/Bombieri route | ~89k | self-reviewed |
| 3 | Ramanujan τ conjecture | Deligne 1974 via Weil; Eichler–Selberg + Weil II | ~111k | self-reviewed |
| 4 | Weyl bound for Dirichlet L-functions | Petrow–Young, Annals 2020 | ~338k | self-reviewed |
| 5 | Topological reconstruction of varieties | Kollár–Lieblich–Olsson–Sawin 2020, Thm 1.4.3 | ~304k | self-reviewed |
| 6 | Chowla + twin primes over 𝔽_q[T] | Sawin–Shusterman, Annals 2022 | ~74k | self-reviewed (integer twin primes still open) |
| 7 | Absolute profinite rigidity of PSL(2,ℤ[ω]) | Bridson–McReynolds–Reid–Spitler, Annals 2020 | ~531k | self-reviewed |
| 8 | 5-transitive groups | classification consequence | ~33k | self-reviewed |
| 9 | Nikolov–Segal | Annals 2007 | ~145k | self-reviewed |
| 10 | Ore conjecture | Liebeck–O'Brien–Shalev–Tiep 2010 | ~1.5M (largest) | self-reviewed |
| 11 | Schreier conjecture | classification consequence | 45 new | self-reviewed |
| — | Classification of finite simple groups (underlying library claim) | 1955–2004 (many authors) | Tau Ceti 250K+ imported | self-reviewed |

**Gate for each self-reviewed item (exact):** LeanEval Comparator acceptance
against an outsider-written statement, **or** an independent rebuild +
statement-definition audit by a named party. For the five classification-based
results and the classification itself, the gate explicitly includes a **named
human audit of the Tau Ceti sporadic-group definitions** (per Buzzard).

---

## 8. Honest limits of this dossier

- WS-J did not compile, kernel-check, or download any external proof artifact
  (13M-line FLT repo, 2.8M-line Poincaré repos, Axiom libraries, NS/YM repos).
  Verification evidence is published, hash/commit-pinned logs and primary
  statements read in full — that is the community-certification basis, stated
  as such in every record.
- FLT: the nanoda run was Anthropic's (patched nanoda, patches disclosed);
  Buzzard's independence covers compile + comparator + statement read, not a
  nanoda rerun. The November 30-hour run is excluded (unreleased, unchecked).
- Poincaré L4 rests on one named independent rebuilder (Bhattacharjee) + dual
  independent formalisations — weaker than RH's Sutherland + Lean FRO
  evidence; fallback arithmetic recorded (§2.4).
- Weil: LeanEval acceptance details beyond the problem page (CI logs, accepted
  repo README) were not opened directly; the dossier cites the LeanEval page
  + VibeMathLab precisely.
- Navier–Stokes: the Lean statement text itself (Fefferman encoding
  declarations) was not opened line-by-line; the fidelity judgement rests on
  the published Buzzard/Qourat/Bastounis audits + the absence of a Mathlib
  home.
- Yang–Mills: Nielsen's seven reasons were read in full from the PhilArchive
  PDF; the Gross assessment was read via Papex's full report (sources checked
  11 Nov 2026), not the 35pp PDF itself.

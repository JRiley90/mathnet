# Cycle 21 WS-B — Wave 3 admissions notes

Date: 6 Dec 2026. Base: Cycle 20b (chain 178; 16 theorems / 28 proofs /
17 formal / 18 verification runs / 25 dependencies / 46 sources /
16 contributors / 6 concepts / 4 pathways / 1 guided path).
Mathlib pinned at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`
(toolchain 4.36.0). Disk-only staging: the canonical
`model/mathnet-model-v1.json` and `model/chain-anchor.json` were
never written by WS-B (validator checks byte-identity against the
Cycle 20b base copies).

## Results at a glance

- **Direct Lean type-check**: exit 0 (after one honest fix, below).
  All 23 declarations report only standard axioms; the six Wave 3
  declarations each use the full set
  `[propext, Classical.choice, Quot.sound]`.
  Output: `direct-lean-run.txt`.
- **Pipeline**: PASS — 40 checks, 0 failures, 23 declarations,
  VerifyClassics exit 0 in 38.1s.
  Run file: `lean-test/runs/run-20261206T192103696706Z.json`
  (SHA-256 `fd30ab422c78a7c90d7dcdcb47c42987a4c40cf0f6d68cb6cb5c268d16062a43`;
  `latest.json` byte-identical). Stdout: `pipeline-run-stdout.txt`.
  VerifyClassics pin: `805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292`.
- **Pipeline unit tests**: 77 tests OK (incl. new Cycle 21
  tight-bound + creep tests).
- **Comp checks (L5)**: 20 pass, 1 not_applicable (Cantor), 0 fail.
  Self-test: all 5 new wrong variants caught (Wilson n!, CRT mod m+n,
  Euler φ(n)−1, Rational Root swapped divisibility, Cauchy–Schwarz
  reversed). Stdout: `comp-check-stdout.txt`. Script SHA pin in
  `model/test_model.py` updated:
  `3a79ee5b…` → `39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581`
  (reported per task). Run SHA-256:
  `e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02`.
- **Bundle validation**: PASS — 782 checks, 0 failures
  (`validate-output.txt`), including T13f symmetry, acyclicity,
  pathway prerequisite-earlier, and six-layer derivation on the
  scratch-staged model.
- **Coordinator simulation** (`regen-sim/`): `regenerate_chain.py`
  from the Cycle 20b base → chain 178 → 237, verify OK;
  `test_model.py` → ALL TESTS PASS (703 checks) once the
  coordinator steps below are applied. Output:
  `test-model-sim-output.txt`.

## IDs minted

| Kind | IDs |
|---|---|
| Theorems | MN-THM-000017 Wilson, 000018 CRT, 000019 Euler, 000020 Rational Root, 000021 Cauchy–Schwarz |
| Proofs | MN-PRF-000029..38 (main + independent_route per theorem) |
| Formal | MN-FML-000018..23 (**6** — Rational Root two-part, see deviation) |
| Verification runs | MN-VRF-000019..24 (**6**, minted from the run file) |
| Dependencies | MN-DEP-000026..38 (13) |
| Sources | MN-SRC-000047..58 (12) |
| Contributors | MN-CON-000017..22 (Ibn al-Haytham, Lagrange, Sunzi, Qin Jiushao, Bunyakovsky, Schwarz; Euler MN-CON-000003 and Cauchy MN-CON-000015 reused) |
| Concept | c-inner (new) |

Staged counts: 21 / 38 / 23 / 24 / 38 / 58 / 22 / 7 / 4 / 1.

## Per-theorem evidence

### #17 Wilson's Theorem — MN-THM-000017

- **Declaration**: `Nat.prime_iff_fac_equiv_neg_one`,
  `Mathlib/NumberTheory/Wilson.lean:127`:
  `theorem prime_iff_fac_equiv_neg_one (h : n ≠ 1) : Prime n ↔ ((n - 1)! : ZMod n) = -1`
  (inside `namespace Nat`, so `Prime n` is `Nat.Prime n`; doc:
  "**Wilson's Theorem**"). Full biconditional chosen over
  `ZMod.wilsons_lemma` (same file:62, forward only, `[Fact p.Prime]`).
- **Example fix (honest)**: the first version wrote root-namespace
  `Prime n` and failed to type-check (exit 1, "has type
  `Nat.Prime n ↔ …` but is expected to have type `Prime n ↔ …`").
  Corrected to `Nat.Prime n`; re-run exit 0. The failure and fix are
  recorded in the VerifyClassics comment and FML line note.
- **Sources** (opened 6 Dec 2026):
  - Wikipedia https://en.wikipedia.org/wiki/Wilson%27s_Theorem —
    "a natural number n > 1 is a prime number if and only if …
    (n−1)! ≡ −1 (mod n) exactly when n is a prime number"; "The
    theorem was first stated by Ibn al-Haytham c. 1000 AD. Edward
    Waring announced the theorem in 1770 … crediting his student
    John Wilson … Lagrange gave the first proof in 1771"; pairing
    proof with "by Euclid's lemma" for self-inverse residues;
    Lagrange, Nouveaux Mémoires Berlin vol. 2, pp. 125–137 (1771).
  - Poritz (LibreTexts) §3.2
    https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem
    — "p is prime iff (p−1)! ≡ −1 (mod p)"; "first stated by Ibn
    al-Haytham nearly 800 years earlier"; self-inverse lemma; proof
    via Corollary 2.2.1 (inverses), whose §2.2 proof rests on Bézout.
    (Brief preferred Gauss/ProofWiki/Fermi; a university textbook
    was used as the second party instead — deviation noted.)
- **Credit**: author [Ibn al-Haytham MN-CON-000017, Lagrange
  MN-CON-000018]; date "c. 1000 (first stated); first proof 1771".
  John Wilson: author_note only (neither first statement nor proof).
- **Proofs**: main = inverse-pairing (author "unknown" — standard
  modern form); independent = Lagrange polynomial/Fermat route
  (author Lagrange; note records Lagrange's coefficient form vs the
  recorded Fermat-polynomial form).
- **Edges**: DEP-000026 c-prime depends_on; DEP-000027 c-div
  uses_definition; DEP-000028 → Bézout proves_using
  (brief-conditional, satisfied via Poritz §2.2 chain);
  DEP-000029 → Euclid's lemma proves_using (**brief-plus**,
  route-essential, Wikipedia "by Euclid's lemma").
  Prerequisites [Bézout, Euclid's lemma].
- **Field/level**: Number theory, Level 3 (PTH-000003 append).
- **Comp check**: (n−1)! mod n for n = 2..80 equals n−1 iff prime
  (independent trial division); composites ≠ 4 give 0, n = 4 gives 2.

### #18 Chinese Remainder Theorem — MN-THM-000018

- **Declaration**: `ZMod.chineseRemainder`,
  `Mathlib/Data/ZMod/Basic.lean:888`:
  `def chineseRemainder {m n : ℕ} (h : m.Coprime n) : ZMod (m * n) ≃+* ZMod m × ZMod n`
  (doc: "The **Chinese remainder theorem**"). Crisp coprime-pair
  ring iso chosen over `Nat.chineseRemainderOfList` (list form) and
  `Nat.chineseRemainder` (pair-existence subtype). Recorded
  statement: pair form primary; k-moduli by induction.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Chinese_remainder_theorem
    — pairwise-coprime statement + ℤ/Nℤ ≅ product; Sunzi Suanjing
    3rd–5th c. problem; Qin Jiushao 1247 Da-yan-shu complete
    solution; Bézout construction x = a₁m₂n₂ + a₂m₁n₁; counting
    (injective-map) proof.
  - Brilliant https://brilliant.org/wiki/chinese-remainder-theorem/
    — statement, extended-Euclid construction, uniqueness.
- **Credit**: [Sunzi MN-CON-000019, Qin Jiushao MN-CON-000020];
  date "3rd–5th century CE (problem); complete solution 1247".
- **Proofs**: main = Bézout construction + induction (author Qin,
  modern Bézout presentation noted); independent = injective-map
  counting (author "unknown").
- **Edges**: DEP-000030 → Bézout proves_using; DEP-000031 →
  Euclid's lemma proves_using (**brief-plus**, uniqueness step);
  DEP-000032 c-div uses_definition. Prerequisites [Bézout, Euclid].
- **Field/level**: Number theory, Level 3.
- **Comp check**: Bézout construction + exhaustive uniqueness scan
  for all coprime pairs m, n ≤ 20 and all remainders; Sunzi system
  → 23 (mod 105); non-coprime control x≡1 (mod 4), x≡2 (mod 6) has
  no solution.

### #19 Euler's Totient Theorem — MN-THM-000019

- **Declaration**: `Nat.ModEq.pow_totient`,
  `Mathlib/FieldTheory/Finite/Basic.lean:531`:
  `theorem Nat.ModEq.pow_totient {x n : ℕ} (h : Nat.Coprime x n) : x ^ φ n ≡ 1 [MOD n]`
  (doc: "The **Fermat-Euler totient theorem**").
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Euler%27s_theorem —
    "if n and a are coprime positive integers, then a^φ(n) ≡ 1
    (mod n)"; 1736 Fermat proof, 1763 generalisation (Theorema 11,
    Novi Commentarii 8, p. 102); group + permutation proofs.
  - Conrad (UConn) https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf
    — Theorem 1.2, φ definition, permutation proof; footnote 4:
    Euler's own proof differs from the modern presentation
    (recorded honestly on the proof record).
- **Credit**: [MN-CON-000003 Euler — **reused**, no duplicate];
  date 1763.
- **Proofs**: main = permutation of reduced residues (author Euler,
  presentation caveat noted); independent = group/Lagrange
  (author "unknown").
- **Edges**: DEP-000033 → Fermat generalises; DEP-000034 → Bézout
  proves_using (**brief-plus**, cancellation/invertibility);
  DEP-000035 c-div uses_definition. Prerequisites [Fermat, Bézout].
- **Field/level**: Number theory, Level 3.
- **Comp check**: a^φ(n) ≡ 1 for all coprime a, n ≤ 80 (φ by gcd
  counting); non-coprime control 2^φ(4) ≡ 0 ≢ 1; φ(p) = p−1 checked.

### #20 Rational Root Theorem — MN-THM-000020

- **Declarations**: `num_dvd_of_is_root`
  (`Mathlib/RingTheory/Polynomial/RationalRoot.lean:68`:
  `num A r ∣ p.coeff 0`) + `den_dvd_of_is_root` (same file:88:
  `(den A r : A) ∣ p.leadingCoeff`), UFD/fraction-field generality
  instantiated at A = ℤ, K = ℚ. One conjunction example per brief:
  `⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩`.
- **Deviation (flagged)**: TWO FML records (MN-FML-000021/22) and
  TWO VRF mints (MN-VRF-000022/23) instead of the brief's expected
  one each (FML 18–22 / VRF 19–23 → actual 18–23 / 19–24). Reason:
  the pipeline derives expected declarations from FML records and
  requires unique declarations; both Mathlib parts need
  `#print axioms` coverage. The main proof's formalisation points
  at MN-FML-000021, which carries the conjunction example, so the
  generator-derived Level 4 shows the full conjunction.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Rational_root_theorem —
    statement; elementary proof ("by Euclid's lemma p must divide
    a₀"); Gauss's-lemma proof; example 3x³−5x²+5x−2 root 2/3.
  - OpenStax §5.5 https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions
    — Rational Zero Theorem stated/used (no proof — recorded as
    statement-and-use evidence).
  - Britannica https://www.britannica.com/topic/rational-root-theorem
    — statement + "René Descartes is usually credited with
    devising the test".
- **Credit**: author **"unknown"** plainly; Descartes credit in
  author_note. Girard 1629 searched, not sourced for this theorem
  specifically — not claimed.
- **Proofs**: main = clearing denominators + Euclid's lemma
  (author "unknown"); independent = Gauss's-lemma factor route
  (author [Gauss MN-CON-000005] for the lemma).
- **Edges**: DEP-000036 → Euclid's lemma proves_using; DEP-000037
  c-div uses_definition. Prerequisites [Euclid's lemma].
- **Field/level**: Algebra & series (discipline algebra), Level 3,
  difficulty elementary (elementary proof; L3 placement follows
  the Euclid's-lemma prerequisite).
- **Comp check**: all degree ≤3 polynomials, coefficients −3..3:
  every rational root found by exhaustive Fraction search satisfies
  p | a₀, q | aₙ and lies in the candidate list; non-root
  candidates exist (x²−2 discrimination).

### #21 Cauchy–Schwarz Inequality — MN-THM-000021

- **Declaration**: `abs_real_inner_le_norm`,
  `Mathlib/Analysis/InnerProductSpace/Basic.lean:474`:
  `theorem abs_real_inner_le_norm (x y : F) : |⟪x, y⟫_ℝ| ≤ ‖x‖ * ‖y‖`
  with `[SeminormedAddCommGroup F] [InnerProductSpace ℝ F]` (doc:
  "Cauchy–Schwarz inequality with norm"). **Decision**: recorded
  statement is the general inner-product form, so this is primary.
  The finite-sum form `Finset.sum_mul_sq_le_sq_mul_sq` is the ℝⁿ
  special case — independent-route + L5 form, cited as NOT primary
  in MN-FML-000023.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality
    — |⟨u,v⟩| ≤ ‖u‖‖v‖, equality iff linearly dependent; Cauchy
    1821, Bunyakovsky 1859, Schwarz **1888** (brief said 1885;
    sourced date used, discrepancy recorded); quadratic proof;
    ℝⁿ Lagrange identity.
  - Baraniuk et al. (Rice) §15.6
    https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality
    — general inner-product statement + equality condition +
    proof (page intro has a "cos θ = 0" typo; statement/proof
    sections cited, typo noted on the source record).
  - MIT OCW 18.065 Lecture 8
    https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/
    — finite-sum form in use (statement-and-use only, honest).
- **Credit**: [Cauchy MN-CON-000015 reused, Bunyakovsky
  MN-CON-000021, Schwarz MN-CON-000022]; date "1821 (sums);
  1859 / 1888 (integrals)".
- **Proofs**: main = quadratic/discriminant (author Cauchy);
  independent = Lagrange identity finite-sum (author "unknown" —
  opened source does not attribute the identity there).
- **Edges**: brief lists none. New concept **c-inner** +
  DEP-000038 depends_on (mirrors Cycle 20 c-cont precedent;
  avoids a degree-0 node). Future candidate, NOT minted: AM–GM
  from Cauchy–Schwarz via (√a,√b)·(√b,√a).
- **Field/level**: Analysis, Level 4 (PTH-000004 append) — honest
  placement for the general inner-product statement.
- **Comp check**: exact integer grids (lengths 2–4, entries −3..3):
  (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²); gap equals ½Σᵢⱼ(uᵢvⱼ−uⱼvᵢ)² exactly
  (Lagrange identity); equality exactly on dependent pairs
  (incl. zero/negative-multiple); rational instances with
  Fractions. Squared form tested (equivalent since both sides
  non-negative; general statement rests on L1–L3 — noted).

## Six-layer day-1 derivation (all five)

L1 present (≥3 source parties) · L2 present · L3 present ·
**L4 absent** (MN-BL-11; no independent re-verification claimed) ·
L5 present (real comp checks; no not_applicable) · L6 present
(challenge log open, 0/0). Peer-reviewed publication **absent**
for all five — no peer-reviewed source was used. Human review:
unreviewed. Validator derives these from the staged model with
`evidence_layers.derive_layers` and checks the Established gate.

## Coordinator steps (in order)

1. `python3 cycle21-work/ws-b/stage_model21.py` (writes
   `model/mathnet-model-v1.json`; WS-B validated with a scratch
   `--out`).
2. `python3 model/regenerate_chain.py --previous-model
   cycle21-work/base-model-cycle20b.json --reason "Cycle 21: …"`
   (ONE regeneration; sim gave chain 178 → 237, verify OK).
3. `model/evidence_layers.py`: add TECHNIQUE_BUCKET entries —
   wilson "Modular / Algebraic", crt "Direct / Constructive",
   euler "Modular / Algebraic", rational-root "Modular /
   Algebraic", cauchy-schwarz "Direct / Constructive"
   (R19 requires every theorem mapped; WS-B does not own the file).
4. `model/target-queue.json`: remove the five admitted entries,
   re-rank remaining 7 as 1..7 (T19).
5. Optional: `_PILOT_L3` entries in `build_prototype.py`
   (generator-owned; derived L3 is truthful without them —
   candidates in `bundle_notes.pilot_l3_flag`).
6. Graph layout: verify/replace provisional `graph_positions`
   (NT cluster x≈140–280; Cauchy–Schwarz x=850, y=660) and the
   c-inner concept coordinates (760, 640).
7. Run `model/test_model.py` + prototype tests, build, deploy per
   Jake's gates (outside WS-B scope).

## Honest limits

- Lean verification type-checks against the Mathlib v4.36.0
  pre-built .olean cache; upstream proofs are not recompiled from
  source (recorded boundary, unchanged).
- L5 checks are finite instance tests, never proofs (each check
  record says so). Cauchy–Schwarz L5 tests the squared finite-sum
  form; the general inner-product statement rests on L1–L3.
- No human has reviewed these admissions (`human_review_status:
  unreviewed`); "human checked" remains held back. L4 is absent
  for all five (MN-BL-11).
- Three DEP edges go beyond the brief (DEP-000029/31/34), each
  route-essential and sourced — flagged for Gemini audit in
  `bundle_notes.brief_plus_edges`. Removing one requires removing
  the matching prerequisites entry (T13f).
- Wilson's second source is a university textbook (Poritz), not
  the brief's preferred Gauss/ProofWiki/Fermi; Schwarz's date is
  the sourced 1888, not the brief's 1885. Both deviations are
  recorded on the records themselves.
- Graph positions and c-inner coordinates are provisional staging
  values; final geometry belongs to the graph layout step.

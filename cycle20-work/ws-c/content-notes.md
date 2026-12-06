# WS-C content notes — pilot verification log + provenance (Cycle 20)

## L3/L4 derivation spec (for the generator; WS-C does not author L3/L4)

- **Level 3** = derived from the theorem's formal record: `formal_statement` (theorem record) + `mathlib_declaration` + `mathlib_file:mathlib_line` + `axioms_used` (MN-FML record), plus the corrected formal-details text below for the two pilots.
- **Level 4** = derived: `lean_source` (MN-FML record) + the `#print axioms` result recorded for that declaration (standard set [propext, Classical.choice, Quot.sound], or [] for Cantor MN-FML-000014; Bézout MN-FML-000008 is [propext, Quot.sound]).

## Pilot verification log (Gemini Part 2(c), checked claim by claim against disk)

### Pilot 1 — FTA (MN-THM-000005)

| Claim | Verdict |
|---|---|
| L0: 12 = 3×4 → 2×2×3; 12 = 2×6 → same bag; splitting stops at primes | **Confirmed** (arithmetic + strict decrease) |
| L0: excluding 1 preserves uniqueness (12 = 1×2×2×3 …) | **Confirmed** |
| L1 step 1: existence by strong induction (n = ab, 1 < a,b < n) | **Confirmed** |
| L1 step 2: minimal-counterexample setup | **Confirmed** |
| L1 step 3: Euclid's Lemma forces p₁ ∣ qⱼ | **Confirmed with clarifier added**: the lemma is applied repeatedly across the factors q₁···qₛ (the two-factor lemma iterated). Final text says so explicitly. |
| L1 step 3 why: ℤ[√−5], 6 = 2·3 = (1+√−5)(1−√−5), uniqueness fails because Euclid's Lemma fails | **Confirmed**: (1+√−5)(1−√−5) = 1+5 = 6. Irreducibility: norms N(2)=4, N(3)=9, N(1±√−5)=6; a proper factorisation would need an element of norm 2 or 3, impossible since a²+5b² ∈ {2,3} has no integer solutions. And 2 ∣ (1+√−5)(1−√−5) but 2 divides neither factor. Final text adds the irreducibility justification in the "why". |
| L1 step 4: cancel p₁, minimality finishes | **Confirmed** (n/p₁ < n since p₁ ≥ 2) |
| L2 step 1: least-element (well-ordering) existence argument | **Confirmed** |
| L2 step 2: gcd(p,a)=1, Bézout px+ay=1, p(bx)+(ab)y = b ⟹ p ∣ b | **Confirmed** (algebra re-derived) |
| L2 step 3: multiset uniqueness by induction on length; ℤ is a UFD | **Confirmed** |
| L2 objective: bijection ℕ>0 ↔ finitely supported prime multisets | **Confirmed** (1 ↔ empty multiset) |
| L2 misconception: irreducible ≠ prime in general domains | **Confirmed** (ℤ[√−5] example above: 2 is irreducible, not prime) |
| L3: declaration `Nat.primeFactorsList_unique`, Mathlib/Data/Nat/Factors.lean:168 | **Confirmed on disk**: theorem at Factors.lean:168 (`l ~ primeFactorsList n`, i.e. List.Perm), doc comment "**Fundamental theorem of arithmetic**"; matches MN-FML-000006 exactly |
| L3: "for any n ≠ 0 …" | **Corrected**: the Mathlib statement has NO n ≠ 0 hypothesis — (h₁ : prod l = n) (h₂ : ∀ p ∈ l, Prime p) ⟹ l ~ primeFactorsList n. n ≠ 0 is implied (a list of primes has positive product; the empty list has product 1). Final L3 derivation must state it as Mathlib does. |
| L3: canonical factorisation is a sorted List (`Nat.primeFactorsList`), uniqueness as List.Perm | **Confirmed**: `primeFactorsList_sorted` at Factors.lean:110 |
| L3/L4: axioms [propext, Classical.choice, Quot.sound], 0 sorryAx | **Confirmed**: MN-FML-000006 axioms_used; `#print axioms` present in VerifyClassics.lean |
| L4 code vs MN-FML-000006 lean_source | **Equivalent**: Gemini's `l.prod`/`h`/`h'` vs record's `List.prod l`/`h₁`/`h₂` — same statement and proof term. Generator derives L4 from the record, so no action. |
| L3 misconception: expecting literal `l = n.primeFactorsList` | **Confirmed** (unsorted l refutes literal equality; Perm is correct) |

### Pilot 2 — √2 (MN-THM-000002)

| Claim | Verdict |
|---|---|
| L0: diagonal of unit square, 1²+1² = 2 (Pythagoras MN-THM-000004) | **Confirmed** |
| L0: lowest terms ⟹ not both even; a²=2b² ⟹ a even ⟹ 4k²=2b² ⟹ b²=2k² ⟹ b even | **Confirmed** (algebra re-derived) |
| L0 why: infinite halving impossible for positive integers | **Confirmed** (well-ordering/descent) |
| L0 misconception: 99/70, 1.41421356 are approximations; √2 never terminates/repeats | **Confirmed** (99/70 = 1.4142857…; irrational decimals are non-terminating, non-repeating) |
| L1: parity lemma (2m+1)² = 4m²+4m+1 odd ⟹ a² even ⟹ a even | **Confirmed** |
| L1 step 4: 2 ∣ gcd(a,b) = 1 contradiction | **Confirmed** |
| L1 misconception (√4): a²=4b² ⟹ a=2k ⟹ k²=b², does NOT force 2 ∣ b | **Confirmed**: e.g. a=2, b=1 satisfies a²=4b² with b odd — the parity trap springs open exactly there, as it must since √4 = 2 is rational |
| L2: v₂(n²) = 2v₂(n); 2v₂(a) = 1 + 2v₂(b) impossible; generalises to √p / any non-square | **Confirmed** (FTA makes v₂ well-defined and additive; a non-square has some prime with odd exponent) |
| L2 misconception: gcd(a,b)=1 not needed for the valuation route | **Confirmed** |
| L3: `Irrational x` defined as x ∉ Set.range ((↑) : ℚ → ℝ) | **Confirmed on disk**: Irrational.lean:34 |
| L3: `irrational_sqrt_two` proved as an instance of `irrational_sqrt_of_multiplicity_odd` | **FALSE at fc4f59e — CORRECTED** (coordinator-flagged, disk-verified): Irrational.lean:139 proves it by `simpa using Nat.prime_two.irrational_sqrt`, where `Nat.Prime.irrational_sqrt` (:137) goes through `irrational_sqrt_natCast_iff` (:131): Irrational √n ↔ ¬IsSquare n, applied via `hp.not_isSquare`. The true route is "2 is not a square", NOT multiplicity. `irrational_sqrt_of_multiplicity_odd` exists separately at :91 as a generalisation (the L2 valuation idea) and may be mentioned as such, but it is not how `irrational_sqrt_two` is proved. **Corrected L3 text for the generator:** "`irrational_sqrt_two` (Mathlib/NumberTheory/Real/Irrational.lean:139) is proved via `Nat.prime_two.irrational_sqrt` → `irrational_sqrt_natCast_iff`: a natural number's square root is irrational iff the number is not a square, and 2 is not a square. (Mathlib also has the more general `irrational_sqrt_of_multiplicity_odd` at :91 — the valuation route of Level 2 — but that is not the proof of `irrational_sqrt_two` itself.)" |
| L3/L4: axioms [propext, Classical.choice, Quot.sound] | **Confirmed**: MN-FML-000002 axioms_used |
| L4 code vs MN-FML-000002 lean_source | **Identical**: `example : Irrational (Real.sqrt 2) := irrational_sqrt_two` |
| L3 misconception: Irrational is a Prop on ℝ, not a separate type | **Confirmed** (def at Irrational.lean:34) |

### Corrections summary (2 pilot corrections, 2 clarifiers)
1. **√2 L3 route corrected** (multiplicity_odd → not-is-square route) — the substantive correction.
2. **FTA L3**: dropped the spurious "n ≠ 0" hypothesis (implied by the actual Mathlib statement).
3. Clarifier: FTA L1 step 3 now says Euclid's Lemma is applied repeatedly across factors.
4. Clarifier: FTA L1 ℤ[√−5] "why" now states why the four factors are irreducible (norm argument).

## Per-theorem provenance

- MN-THM-000005 (FTA), MN-THM-000002 (√2): L0–L2 = "gemini-pilot (verified, corrections logged)" — Gemini Part 2(c) text retained with the corrections above.
- MN-THM-000001, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13: L0 = "authored from plain + main proof (Cycle 20 WS-C)"; L1 = "authored from main proof (Cycle 20 WS-C)" (main proof retold accessibly, mathematically complete in outline); L2 = "main-proof" (objectives + ancestry framing + main-proof steps reproduced from the model record, HTML stripped; misconceptions = the record's `mistakes` text).
- MN-THM-000014 (harmonic), 000015 (AM–GM), 000016 (IVT): no prior model record (Cycle 20 Batch 2 admissions). L0/L1 authored from the admission briefs; L2 authored rigorously from the same briefs (Oresme grouping; (√a−√b)² ≥ 0; sup proof). Misconceptions are the brief-specified ones. Provenance strings say so explicitly.
- Misconception additions beyond model `mistakes`: only standard, verifiable ones, each traceable: L0 misconceptions restate the main proof's `mistakes` in plain terms (no new mathematical claims); IVT adds the ℚ-failure (x²−2 on ℚ∩[1,2] — verifiable, and it is the standard completeness witness); AM–GM adds the mean-chain order HM ≤ GM ≤ AM ≤ RMS (brief-specified); harmonic adds "terms → 0 ⟹ converges" (brief-specified). No invented history: no dates/names appear in levels.json beyond theorem ids already in the model (Euclid proposition numbers I.13/I.29/I.31/I.47, VII.19–21/29/30 come from the main-proof records themselves).

## Path A verification

All ids checked against the model: concepts c-right, c-div, c-contra exist; MN-THM-000004 (Pythagoras), MN-THM-000002 with MN-PRF-000005 (parity, main) and MN-PRF-000006 (unique factorisation); branch MN-THM-000007 → MN-THM-000006 → MN-THM-000005 → MN-PRF-000006. MN-PRF-000006's ancestry indeed cites MN-THM-000005, and MN-PRF-000013's ancestry cites MN-THM-000006/MN-THM-000007's chain (Bézout → Euclid's Lemma is MN-PRF-000016's ancestry too). Route matches Gemini Part 2(d) Path A verbatim in order.

## Target queue verification (all greps at pinned Mathlib fc4f59e)

Verified declarations: Nat.find_spec/find_min' (Find.lean:70,78); Nat.div_add_mod (core, used ModEq.lean:53) + EuclideanDomain.div_add_mod (Defs.lean:127); Real.exists_isLUB (Archimedean/Real/Basic.lean:54); exists_nat_gt (Archimedean/Defs.lean:76); Nat.Prime.irrational_sqrt (Irrational.lean:137) + irrational_sqrt_of_multiplicity_odd (:91); tendsto_subseq_of_bounded (MetricSpace/Sequences.lean:39); Nat.chineseRemainderOfList (ChineseRemainder.lean:67); Nat.ModEq.pow_totient (FieldTheory/Finite/Basic.lean:531); ZMod.wilsons_lemma (Wilson.lean:62) + prime_of_fac_equiv_neg_one (:116); real_inner_le_norm (InnerProductSpace/Basic.lean:478); num_dvd_of_is_root/den_dvd_of_is_root (RationalRoot.lean:68,88).
**Not verified**: Euclid VI.31 — no similar-triangles Pythagoras declaration found by grep at fc4f59e; marked "candidate unverified" in the queue (honest limit: absence from grep patterns used is not proof of absence from Mathlib, but no declaration was verified, so none is claimed).
Queue is disjoint from admitted theorems: the 13 model theorems + Cycle 20's harmonic/AM–GM/IVT are all excluded; "Irrationality of √p" is distinct from admitted MN-THM-000002 (√2 only).

## Honest limits

- L2 for the 11 non-pilot model theorems reuses main-proof step text verbatim (HTML stripped) per the brief — rigour is exactly the main proofs' rigour, no more. The ancestry framing step is new text but only restates `ancestry_logical` titles.
- Batch 2 L2 texts (harmonic/AM–GM/IVT) are newly authored rigorous proofs, re-derived step by step, but they have no model record to trace to yet — WS-A's admissions will create the records they should be checked against at integration.
- Level 4 `visit` uses legacy id "ivt" (assumed minting for MN-THM-000016); coordinator to confirm. Harmonic's scaffold appearance in Level 4 vs its Level 3 pathway placement is flagged in level4-copy.json notes.
- VI.31 declaration unverified (above). All other queue declarations grepped at fc4f59e with file:line.
- Pilot L3/L4 blocks are NOT in levels.json (per brief: derived by the generator); the corrected √2 L3 text and FTA L3 correction are recorded above for the generator to embed.

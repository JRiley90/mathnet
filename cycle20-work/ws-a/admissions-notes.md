# MATHNET Cycle 20 — WS-A Admissions Notes (Wave 2 Batch 2 + Book VI + pipeline hardening)

**Date:** 6 Dec 2026. **Scope:** DISK-ONLY. No GitHub push, no artifact
build/share, no deploy, no shared-Doc writes. `model/mathnet-model-v1.json`
(SHA `d2bb4695a5e3…`, unchanged) and `model/chain-anchor.json` were NOT
edited — the coordinator merges `admissions-bundle.json` and regenerates
the chain once. Jake's blanket approval incl. the Lean toolchain run
(6 Dec 2026 ~3:47pm) covers this work.

**Deliverables in `cycle20-work/ws-a/`:**
- `admissions-bundle.json` (SHA-256 `b320dd404d6b8854bdd468f4546d8c2386f3919e1dc23f3c8c52c7ab05aee37e`)
- `admissions-notes.md` (this file)
- `build_bundle.py`, `mint_vrf20.py`, `validate_bundle.py` (+ `validate-output.txt`: 204 PASS, 0 FAIL)
- `direct-lean-run.txt` (direct type-check, exit 0), `pipeline-run-stdout.txt`
- `stage/` — the staged-model mirror the pipeline ran against (see §4)

**Counts staged:** 3 theorems (MN-THM-000014/15/16), 6 proofs
(MN-PRF-000023–28: main + independent_route per theorem), 3 formal proofs
(MN-FML-000015/16/17), 9 sources (MN-SRC-000038–46), 3 contributors
(MN-CON-000014/15/16), 2 dependencies (MN-DEP-000023/24), 1 concept
(c-cont), 3 pathways (PTH-000002/3 updated, PTH-000004 new), 3 VRF mints
(MN-VRF-000016/17/18), 1 staged record update (MN-PRF-000012).
Post-merge simulation: **16 theorems / 28 proofs / 17 formal / 18 runs /
24 deps / 46 sources / 16 contributors / 6 concepts / 4 pathways**, zero
unresolved references.

---

## 1. Declaration grep evidence (pinned Mathlib fc4f59e, re-verified by WS-A)

Grep in `lean-test/leantest/.lake/packages/mathlib` (disk wins; all three
coordinator claims confirmed exactly):

| Declaration | File:line | Statement (grepped) |
|---|---|---|
| `Real.not_summable_one_div_natCast` | Mathlib/Analysis/PSeries.lean:**355** | `theorem not_summable_one_div_natCast : ¬Summable (fun n => 1 / n : ℕ → ℝ)` (doc: "Harmonic series is not unconditionally summable.") |
| `Real.tendsto_sum_range_one_div_nat_succ_atTop` (companion) | same file:**359** | `Tendsto (fun n => ∑ i ∈ Finset.range n, (1 / (i + 1) : ℝ)) atTop atTop` (doc: "**Divergence of the Harmonic Series**") — cited in MN-FML-000015's line note; Mathlib derives it FROM `not_summable_one_div_natCast`, so the latter is the primary declaration |
| `Real.geom_mean_le_arith_mean2_weighted` | Mathlib/Analysis/MeanInequalities.lean:**389** | `p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂` given 0 ≤ w₁,w₂,p₁,p₂, w₁+w₂=1. (NNReal version line 364, ENNReal line 461 — not used.) |
| `Real.sqrt_eq_rpow` | Mathlib/Analysis/SpecialFunctions/Pow/Real.lean:**990** | `√x = x ^ (1 / (2 : ℝ))` |
| `Real.mul_rpow` | same file:**476** | `(x * y) ^ z = x ^ z * y ^ z` for 0 ≤ x, 0 ≤ y |
| `intermediate_value_Icc` | Mathlib/Topology/Order/IntermediateValue.lean:**586** | `Icc (f a) (f b) ⊆ f '' Icc a b` (doc: "**Intermediate Value Theorem** … case `f a ≤ t ≤ f b`"). `intermediate_value_Icc'` line 592 is the reverse case — not used. |

## 2. Formal examples + compile evidence

Appended to `lean-test/leantest/Leantest/VerifyClassics.lean`
(header "thirteen" → "sixteen"; imports `Mathlib.Analysis.PSeries`,
`Mathlib.Analysis.MeanInequalities`,
`Mathlib.Analysis.SpecialFunctions.Pow.Real`,
`Mathlib.Topology.Order.IntermediateValue`; three examples + three
`#print axioms` lines). **New SHA-256:
`938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1`**
(was `c01fccbb9933…`). Pre-edit copies kept in `cycle20-work/ws-a/`.

- **Harmonic:** `example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) := Real.not_summable_one_div_natCast`
- **AM–GM (CLASSICAL form proved — fallback NOT needed):**
  `example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : Real.sqrt (a * b) ≤ (a + b) / 2`
  proved from `Real.geom_mean_le_arith_mean2_weighted` at w₁=w₂=1/2 via
  `Real.sqrt_eq_rpow` + `Real.mul_rpow ha hb` + `ring` (full calc in
  MN-FML-000016 `lean_source`, byte-identical to the VerifyClassics block).
- **IVT:** `example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc a b)) : Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b := intermediate_value_Icc hab hf`

**Direct type-check** (`lake env lean Leantest/VerifyClassics.lean`,
`~/.elan/bin` on PATH): **exit 0** (3m53s wall incl. olean loading;
`direct-lean-run.txt`). Axiom output — all 17 declarations:

- 15 declarations: `[propext, Classical.choice, Quot.sound]` (incl. all 3 new)
- `Int.gcd_eq_gcd_ab`: `[propext, Quot.sound]`
- `Function.cantor_surjective`: **no axioms**

## 3. Pipeline hardening (Task 3)

`lean-test/verify_pipeline.py` (new SHA `115ad8ca3823…`):
- `EXPECTED_DECLS` += the 3 Batch 2 declarations (17 total).
- `VERIFY_MAX_AXIOMS` tightened from the derived
  `{decl: sorted(ALLOWED_AXIOMS)}` to an **explicit 17-entry table**,
  each bound = the axiom set observed in §2's run output. Tight-bounds
  table (bound = observed; gate remains `set(got) <= set(bound)`):

| Declaration | Tight bound |
|---|---|
| Nat.infinite_setOfPred_prime, irrational_sqrt_two, Finset.sum_range_id, EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two, norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero, Nat.primeFactorsList_unique, Nat.Prime.dvd_mul, ZMod.pow_card_sub_one_eq_one, EuclideanGeometry.angle_add_angle_add_angle_eq_pi, geom_sum_eq, Fintype.exists_ne_map_eq_of_card_lt, add_pow, **Real.not_summable_one_div_natCast**, **Real.geom_mean_le_arith_mean2_weighted**, **intermediate_value_Icc** | [propext, Classical.choice, Quot.sound] |
| Int.gcd_eq_gcd_ab (Bézout) | **[propext, Quot.sound]** |
| Function.cantor_surjective (Cantor) | **[]** |

**Pipeline run:** because WS-A must not edit the canonical model, the
pipeline ran against a staged mirror (`stage/model/mathnet-model-v1.json`
= canonical + 3 new formal_proofs + new verify pin; `stage/lean-test/`
with the updated `verify_pipeline.py` and a symlink to the real
`leantest/`). Result: **PASS, 34 checks, 0 failures**
(`lean-test/runs/run-20261206T165059156430Z.json`, SHA-256
`893a47faef8fb2cf749dff6339cf0e3a1b081bf27fc40b40be616c8a46741048`;
VerifyClassics exit 0 in 7.8s — warm olean cache, recorded honestly;
finished 2026-12-06T16:50:59Z). The run file + byte-identical
`latest.json` were copied into the real `lean-test/runs/`; the run file
pins the new VerifyClassics SHA and the 17 declarations, so it stays
truthful once the coordinator merges the bundle and updates the model
pin. (An earlier identical PASS run at 16:50:39Z was superseded after a
cosmetic header-print fix, Cycle 17 → Cycle 20; the shipped run is the
16:50:59Z one.)

**Mints:** `mint_vrf20.py` (mirrors `cycle19-work/mint_vrf.py` /
cycle-06-log §3; refuses non-PASS / pin mismatch; every number read from
the run file) minted **MN-VRF-000016** (harmonic), **MN-VRF-000017**
(AM–GM), **MN-VRF-000018** (IVT) into `admissions-bundle.json`
`vrf_mints`; staged `axioms_used` matched the run file exactly (no
correction needed).

**Unit tests:** `lean-test/test_verify_pipeline.py` (new SHA
`ff80d4248a8d…`) — wrapped-output fixture gains the 3 new declarations
(at their observed axiom sets); `VERIFY_MAX_AXIOMS` imported; the one
assertion that assumed the old derived bound list now compares as a set;
**4 new tests**: tight bounds match observed axioms (17 decls, Cantor
[], Bézout [propext, Quot.sound]); Classical.choice injected into
`Function.cantor_surjective` FAILS; Bézout gaining Classical.choice
FAILS; dropping an axiom still passes (≤ gate). **75 tests, OK.**

## 4. Source verification log (all fetched live 6 Dec 2026)

### MN-THM-000014 Divergence of the Harmonic Series
- **MN-SRC-000038 Wikipedia** (party: Wikipedia community) —
  https://en.wikipedia.org/wiki/Zeta(1) — opened: "It is a divergent
  series: as more terms of the series are included in partial sums of
  the series, the values of these partial sums grow arbitrarily large,
  beyond any finite limit." / "The divergence of the harmonic series was
  first proven in 1350 by Nicole Oresme." / comparison proof: "for every
  positive integer k, ∑_{n=1}^{2^k} 1/n ≥ 1 + k/2. This is the original
  proof given by Nicole Oresme in around 1350."
- **MN-SRC-000039 OpenStax Calculus §9.3** (party: OpenStax) —
  https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests
  — opened: "the harmonic series ∑_{n=1}^∞ 1/n diverges"; "we proved
  that the harmonic series diverges by looking at the sequence of
  partial sums {S_k} and showing that S_{2^k} > 1 + k/2 for all positive
  integers k"; integral route S_k > ln(k+1), partial sums unbounded.
- **MN-SRC-000040 Wolfram MathWorld** (party: Wolfram MathWorld /
  Eric W. Weisstein) — https://mathworld.wolfram.com/HarmonicSeries.html
  — opened: "Divergence of the harmonic series was first demonstrated by
  Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries
  … proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687,
  and by Jakob Bernoulli shortly thereafter"; "Oresme's proof groups the
  harmonic terms by taking 2, 4, 8, 16, … terms … each such block has a
  sum larger than 1/2 … since an infinite sum of 1/2's diverges, so does
  the harmonic series."
- **MN-SRC-000008 Mathlib** (party: Mathlib community) — declaration
  grepped at fc4f59e (§1).

### MN-THM-000015 AM–GM Inequality
- **MN-SRC-000041 Wikipedia** (party: Wikipedia community) —
  https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means
  — opened: "the AM–GM inequality, states that the arithmetic mean of a
  list of non-negative real numbers is greater than or equal to the
  geometric mean of the same list"; "The simplest non-trivial case is
  for two non-negative numbers x and y, that is, (x+y)/2 ≥ √(xy) with
  equality if and only if x = y. This follows from the fact that the
  square of a real number is always non-negative"; "The simplest case is
  implicit in Euclid's Elements, Book V, Proposition 25."; Cauchy
  section: "It is essentially from Augustin Louis Cauchy and can be
  found in his Cours d'analyse" (ref: Cauchy (1821), Note II Thm 17,
  pp. 457–459).
- **MN-SRC-000042 Brilliant** (party: Brilliant) —
  https://brilliant.org/wiki/arithmetic-mean-geometric-mean/ — opened:
  "The geometric mean cannot exceed the arithmetic mean, and they will
  be equal if and only if all the chosen numbers are equal"; two-variable:
  "x − 2√(xy) + y ≥ 0 or (√x − √y)² ≥ 0"; "We state the proof by Cauchy
  below" (P(2), P(n)⇒P(2n), P(n)⇒P(n−1) — forward–backward induction).
- **MN-SRC-000008 Mathlib** — §1.

### MN-THM-000016 Intermediate Value Theorem
- **MN-SRC-000045 Bolzano 1817** (party: Bernard Bolzano / DML-CZ) —
  https://dml.cz/handle/10338.dmlcz/400016 — opened: "Bolzano, Bernard:
  Rein analytischer Beweis des Lehrsatzes daß zwischen je zwey Werthen,
  die ein entgegengesetzetes Resultat gewähren, wenigstens eine reelle
  Wurzel der Gleichung liege. (German). Prag: Gottlieb Haase, 1817."
  Cross-checked on nLab (opened): "Early rigorous proof of the
  intermediate value theorem … Bernard Bolzano: Rein analytischer Beweis
  …, Gottlieb Haase, Prague (1817)".
- **MN-SRC-000044 UCLA MATH 131BH Ch. 26** (party: UCLA) —
  https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf — opened:
  "the classical result dating back to B. Bolzano in 1817"; Theorem 26.1:
  "a continuous function on a bounded closed interval achieves all
  values between the values at the endpoints", supremum proof
  x := sup{z : f(z) ≤ y}; Remark 26.2 bisection proof. Honest caveat
  recorded: the notes are marked "Preliminary version (subject to
  change anytime!) Typeset: April 6, 2026".
- **MN-SRC-000043 Wikipedia** (party: Wikipedia community) —
  https://en.wikipedia.org/wiki/Intermediate_value_theorem — opened:
  "if f is a continuous function whose domain contains the interval
  [a, b] and s is a number such that f(a) < s < f(b), then there exists
  some x between a and b such that f(x) = s"; "The theorem depends on,
  and is equivalent to, the completeness of the real numbers"; supremum
  Proof version A; "The theorem was first proved by Bernard Bolzano in
  1817."
- **MN-SRC-000008 Mathlib** — §1.

### MN-SRC-000046 Euclid Book VI (Task 2 — verified live, staged)
- VI.31 (https://math.clarku.edu/~djoyce/java/elements/bookVI/propVI31.html,
  opened): "In right-angled triangles the figure on the side opposite
  the right angle equals the sum of the similar and similarly described
  figures on the sides containing the right angle." Proof: "Draw the
  perpendicular AD. Then … the triangles DBA and DAC adjoining the
  perpendicular are similar both to the whole ABC and to one another …
  BC is to BA as BA is to BD … therefore the figure on BC equals the sum
  of the similar and similarly described figures on BA and AC." Guide:
  "This proposition is a generalization of I.47 where the squares in
  I.47 are replaced by any similar rectilinear figures."
- VI.8 Guide (Joyce mirror, opened): "This proposition may be used to
  give an alternate proof of proposition I.47 … This proposition and its
  corollary are used in propositions VI.13, VI.31, X.33".
- VI.4 Guide (Joyce mirror, opened): "This proposition implies that
  equiangular triangles are similar, a fact proved in detail in the
  proof of proposition VI.8."
- Honest limit: the VI.4/VI.8 mirror fetches returned the Guides (the
  proposition texts are image-rendered there); VI.31's full text —
  which itself performs the altitude-similarity step and the proportion
  addition — was read in full. That is sufficient to source
  MN-PRF-000012's Book VI dependence.

## 5. Admission decisions & justifications

- **Evidence dimensions (all 3 main proofs):** literature present;
  **peer review ABSENT for all three** — no verified source is a
  peer-reviewed journal publication (Oresme c.1350, Cauchy's 1821 book,
  Bolzano's 1817 book all predate the modern peer-review system; the
  other sources are encyclopedia/textbook/lecture-notes). Each note says
  so plainly, following the Cycle 19 Pascal precedent. Lean present
  (MN-VRF-000016/17/18). Independent reproduction present via the
  genuinely different alt route from a different party/source
  (integral vs grouping; Cauchy induction vs square; bisection vs
  supremum), each note carrying the MN-BL-11 caveat (no independent
  re-run of MATHNET's own Lean check). AI contribution absent.
- **Alt proofs** use `route_class: "independent_route"` (mirrors
  MN-PRF-000022 / MN-PRF-000012), author "unknown" plainly where no
  single author is traceable (integral route, bisection); Cauchy's route
  is authored (MN-CON-000015, 1821).
- **AM–GM theorem statement:** the record states the classical
  two-variable form (matching the formalisation exactly) and notes the
  general n-variable inequality; the main square proof proves the stated
  form completely, Cauchy's alt route proves the stronger general form.
  Main-proof author is "unknown" (Euclid V.25 implicit; no single
  inventor claimed); theorem author is Cauchy for the general proof,
  with the Euclid note in `author_note`.
- **Dependencies:** MN-DEP-000023 harmonic → c-induct (`proves_using`,
  source MN-SRC-000038, confidence **inferred_from_source** — sources
  state the all-k bound S_{2^k} ≥ 1+k/2 and the block argument; the
  induction-on-blocks reading is MATHNET's and is flagged as inferred,
  not traced). MN-DEP-000024 IVT → c-cont (`depends_on`, source
  MN-SRC-000043, confidence traced — "depends on, and is equivalent to,
  the completeness"). **AM–GM: no DEP edge** — the main square proof
  uses no modelled concept; induction appears only in MN-PRF-000026's
  ancestry (concept c-induct, sourced), so a theorem-level graph edge
  would misstate the main route. Standing alone is honest.
- **Concept c-cont:** "Continuity & completeness" (sub: definitions),
  x=450/y=60 provisional — WS-D's graph v2 owns final placement.
- **Pathways:** PTH-000002 += MN-THM-000015 (level 2, appended);
  PTH-000003 += MN-THM-000014 (level 3, appended); new PTH-000004
  "Level 4 — Real Analysis", steps [MN-THM-000016], prerequisites
  [MN-PTH-000003] (mirrors the PTH-000003→000002→000001 chain). New
  theorems have no theorem prerequisites, so the
  prerequisite-earlier rule holds trivially. (Validator notes a
  pre-existing model quirk: MN-THM-000002's prerequisites MN-THM-000004/5
  are satisfied via the pathway chain, not same-pathway order — not
  introduced by WS-A, flagged for the coordinator/Gemini.)
- **SHORT_LABELs:** harmonic → "Divergence of the Harmonic Series",
  am-gm → "AM–GM Inequality", ivt → "Intermediate Value Theorem". The
  generator derives SHORT_LABEL from the title (override only for
  ", by " titles); all three titles are graph-short, so no override is
  needed.
- **Contributors:** MN-CON-000014 Nicole Oresme (c. 1350 proof),
  MN-CON-000015 Augustin-Louis Cauchy (1821), MN-CON-000016 Bernard
  Bolzano (1817) — each credited only as the opened sources support;
  affiliations kept to sourced century-level facts.

## 6. Coordinator integration checklist (from bundle_notes)

1. Merge bundle records; apply `prf000012_update.fields_to_replace`.
2. MN-SRC-000008 `supports_theorems` += MN-THM-000014/15/16.
3. `environment.verify_file_sha256` := `938123ee6839…` (new VerifyClassics).
4. Regenerate chain once (revision entries appended to changed records
   by the regenerator; new records carry staged v1 entries).
5. Graph positions for the 3 theorems + c-cont placement are WS-D's;
   c-cont x/y in the bundle are provisional.
6. `lean-test/runs/latest.json` already points at the Cycle 20 PASS run
   (34 checks) whose pin matches the new VerifyClassics SHA.

## 7. Honest limits

- The pipeline PASS was produced against a staged model copy (canonical
  model untouched per WS-A constraints). The run file pins the
  VerifyClassics SHA + 17 declarations it verified, so it remains valid
  evidence after integration; the coordinator may re-run the pipeline
  post-merge to confirm (expected identical PASS).
- `human_review_status` stays "unreviewed" for all 16 theorems;
  MN-BL-11 (independent-party Lean re-run) remains open — every dim-4
  note says so.
- Joyce VI.4/VI.8 proposition texts were read via their Guides on the
  mirror (image-rendered text did not extract); VI.31 was read in full.
- UCLA MATH 131BH notes are a preliminary version (typeset 6 Apr 2026);
  recorded in MN-SRC-000044's `verified_live`.
- No peer-reviewed journal source is claimed for any Batch 2 theorem —
  deliberately: none of the verified sources is one.

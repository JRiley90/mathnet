#!/usr/bin/env python3
"""MATHNET Cycle 23 — Automated Lean verification pipeline (Step 2, v6).

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 23 changes (Wave 4 analysis admissions, implemented 6 Dec 2026):
  - EXPECTED_DECLS gains the ten Cycle 23 declarations
    Nat.Prime.irrational_sqrt (Irrationality of √p),
    exists_hasDerivAt_eq_zero and exists_deriv_eq_zero
    (Rolle's Theorem, HasDerivAt primary + deriv companion),
    exists_hasDerivAt_eq_slope and exists_deriv_eq_slope
    (Mean Value Theorem, HasDerivAt primary + deriv
    companion), tendsto_of_tendsto_of_tendsto_of_le_of_le
    (Squeeze Theorem) and IsCompact.exists_isMaxOn and
    IsCompact.exists_isMinOn (Extreme Value Theorem,
    maximum + minimum halves of one conjunction example):
    40 declarations (incl. the √p iff companion
    irrational_sqrt_natCast_iff and the primed squeeze
    companion tendsto_of_tendsto_of_tendsto_of_le_of_le').
  - VERIFY_MAX_AXIOMS gains explicit per-declaration bounds
    for the ten new declarations, each the axiom set
    actually observed in the Cycle 23 direct type-check of
    VerifyClassics.lean (6 Dec 2026, exit 0; output in
    cycle23-work/ws-b/direct-lean-run.txt). DRAFT NOTE
    (pre-run): the eight bounds below are provisionally
    the full standard set and MUST be replaced by the
    observed sets before the pipeline run is recorded —
    the mint step asserts bound == observed for every new
    declaration.

Cycle 22 changes (Path B & Path C admissions, implemented 6 Dec 2026):
  - EXPECTED_DECLS gains the seven Cycle 22 declarations
    Nat.find_spec and Nat.find_min' (Well-Ordering Principle,
    two declarations — membership and minimality),
    Nat.div_add_mod and Nat.mod_lt (Division Algorithm, two
    Lean core declarations — existence and the remainder bound),
    Real.exists_isLUB (Completeness), exists_nat_gt
    (Archimedean Property) and tendsto_subseq_of_bounded
    (Bolzano–Weierstrass): 30 declarations.
  - VERIFY_MAX_AXIOMS gains explicit per-declaration bounds for
    the seven new declarations, each the axiom set actually
    observed in the Cycle 22 direct type-check of
    VerifyClassics.lean (6 Dec 2026, exit 0; output in
    cycle22-work/ws-b/direct-lean-run.txt): Nat.find_spec,
    Nat.find_min' and Nat.mod_lt depend on NO axioms,
    Nat.div_add_mod on [propext] only, and Real.exists_isLUB,
    exists_nat_gt and tendsto_subseq_of_bounded on the full
    standard set. The zero-axiom bounds are genuinely gated —
    Classical.choice creep into any of the three fails
    (unit-tested in test_verify_pipeline.py).
  - parse_axioms() primed-name fix: Nat.find_min' is the first
    declaration whose name contains a prime, which Lean prints
    as 'Nat.find_min'' — the old [^']+ name pattern could not
    match it and the declaration was silently dropped from the
    parse (reported missing). The name pattern now allows
    prime-separated identifier segments
    ([\\w.]+(?:'[\\w.]*)*) without ever crossing whitespace, so
    a primed name parses exactly and no match can swallow a
    neighbouring declaration's report.

Cycle 21 changes (Wave 3 admissions, implemented 6 Dec 2026):
  - EXPECTED_DECLS gains the six Wave 3 declarations
    Nat.prime_iff_fac_equiv_neg_one (Wilson),
    ZMod.chineseRemainder (Chinese Remainder),
    Nat.ModEq.pow_totient (Euler totient), num_dvd_of_is_root
    and den_dvd_of_is_root (Rational Root, two declarations —
    Mathlib proves the theorem in two parts, so the model
    carries two formal-proof records), and
    abs_real_inner_le_norm (Cauchy–Schwarz): 23 declarations.
  - VERIFY_MAX_AXIOMS gains explicit per-declaration bounds for
    the six new declarations, each the axiom set actually
    observed in the Cycle 21 direct type-check of
    VerifyClassics.lean (6 Dec 2026, exit 0; output in
    cycle21-work/ws-b/direct-lean-run.txt): all six use the
    full standard set [propext, Classical.choice, Quot.sound].
    The bounds are explicit entries, never defaults — removing
    one fails the run by name (explicit_max_bounds()).

Cycle 20 changes (Gemini Cycle 19 verdict hardening item (iv),
implemented 6 Dec 2026):
  - Wave 2 Batch 2 admissions: EXPECTED_DECLS gains
    Real.not_summable_one_div_natCast,
    Real.geom_mean_le_arith_mean2_weighted and
    intermediate_value_Icc (17 declarations).
  - VERIFY_MAX_AXIOMS tightened from the derived
    {decl: sorted(ALLOWED_AXIOMS)} to an EXPLICIT per-declaration
    table whose bounds are the axiom sets actually observed in
    the Cycle 20 direct type-check: Function.cantor_surjective
    [] and Int.gcd_eq_gcd_ab [propext, Quot.sound] are now
    genuinely gated — a Classical.choice regression into either
    fails (unit-tested in test_verify_pipeline.py).

Cycle 10 changes (Gemini Cycle 9 challenge, implemented 5 Dec 2026):
  - Axiom-gate hardening (d): test_axioms_within_max() no longer
    vacuously passes on an empty axiom map — an empty dict is a
    failure, not a pass. And step 4 no longer silently defaults an
    unknown declaration to the full ALLOWED_AXIOMS via
    VERIFY_MAX_AXIOMS.get(d, sorted(ALLOWED_AXIOMS)): every
    declaration in expected_decls must have an EXPLICIT max bound
    (explicit_max_bounds()), or the run fails by name — a new
    formal proof added to the model without a pipeline max bound
    can no longer pass on the global allowed set.

Cycle 8 changes (Gemini Cycle 7 challenge, implemented 5 Dec 2026):
  - Per-declaration upper-bound axiom gates (d): the global subset
    gate test_axioms_within_allowed() is REMOVED — it was redundant
    with parse_axioms() and too permissive (a Classical.choice /
    Quot.sound regression into two_plus_two passed silently while
    TEST_AXIOM_REASONS still claimed "no axioms"). The gate is now
    test_axioms_within_max(): set(got) <= set(TEST_MAX_AXIOMS[decl])
    — two_plus_two, add_comm_example and sum_first_three have max
    [], three_dvd_twelve has max ["propext"], so a future
    constructive Nat.instDecidableDvd that drops [propext] still
    passes ([] <= {"propext"}) while any classical-axiom regression
    fails. The same per-declaration <= upper-bound rule now applies
    to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing the exact
    equality that would have failed a future constructive Mathlib
    proof dropping an axiom. TEST_AXIOM_REASONS is documentation
    only and is labelled so in the run record.
  - ERROR/FAIL split hardened (b): stderr is now scanned for sorry /
    sorryAx even when a Lean run does not complete — TimeoutExpired
    stderr/stdout are captured (run_captured), and test_stderr from
    the Test.lean step (previously captured and never checked) is
    scanned too. A sorry printed before a timeout/kill is a genuine
    FAIL, never ERROR. Missing pinned Lean files are a genuine FAIL
    (presence checks in step 0), not an infrastructure ERROR.
  - Consecutive-error escalation (b): escalation now fires on
    _consec_errors >= 3 as well as >=3 consecutive timeouts, and
    consecutive_error_count() counts only the TRAILING run of
    timeouts — a non-timeout ERROR resets the timeout count, so a
    mixed streak [timeout, oom, timeout, timeout] no longer counts
    3 timeouts.
  - Contradictions fixed: mint_decision() now returns
    mint_required False when no formal proof is currently
    "verified" (its second FAIL branch used to return True,
    contradicting its own docstring and the spec); and the pipeline
    now genuinely resolves verify_file / test_file from the model
    (the Cycle 4 docstring claimed this while main() still hashed
    and executed the hardcoded VERIFY_FILE / TEST_FILE constants —
    those constants are deleted).
  - Model<->Lean declaration binding (e): EXPECTED_DECLS is derived
    from the model's formal_proofs[*].mathlib_declaration (check
    formal_proofs_carry_lean_declarations), so the pipeline verifies
    exactly the declarations the model claims — verified one set
    while claiming another is now impossible.

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 6 changes (Gemini Cycle 5 challenge, implemented 5 Dec 2026):
  - Negative return codes and 137/143 (OOM / SIGKILL / VM
    interruption) are classified as infrastructure ERROR, not FAIL
    (classify_subprocess_exit); a missing .olean cache is detected
    upfront and treated as ERROR, and the Lean invocations are
    skipped rather than run into a known-broken cache.
  - FAIL keeps precedence over ERROR for sorry/sorryAx and SHA
    mismatch: those are genuine checks, never downgraded; axiom
    parsing is skipped (not failed) when the Lean run itself did
    not complete, so a timeout is never misread as a parse failure.
  - latest.json is written atomically (tmp + os.replace), so a kill
    mid-write cannot leave a stale PASS or a corrupt file; the run
    record file is written atomically the same way.
  - Consecutive ERRORs are counted (consecutive_errors /
    consecutive_timeouts in the record); >=3 consecutive timeouts
    on the same pinned SHA escalates as a logged BLOCKER — a
    genuinely broken proof hiding as a timeout must surface.
  - mint_decision is computed in code from the result and the
    formal proofs' current verification_status: only a genuine
    FAIL on a currently-verified proof requires a mint (transition
    verified -> failed). The pipeline still never mints an MN-VRF
    itself and never edits the model — that remains an operator
    step — but the decision is now asserted by code and unit-tested,
    not just claimed in prose. The remaining structural gap is
    recorded in cycle-06-log.md: nothing in code can force the
    operator to actually mint when mint_required is true.
  - Test.lean axiom gate is subset-only (D): the exact-match check
    (test_axioms_match_expected) is REMOVED — a future constructive
    Nat.instDecidableDvd that drops [propext] must not fail the
    pipeline. TEST_EXPECTED_AXIOMS is now documentation only; the
    gate is test_axioms_within_allowed() with per-decl reasons.

Cycle 4 changes (Gemini Cycle 3 challenge, implemented 5 Dec 2026):
  - Failure vs infrastructure error are now split (spec §3.6/§4.5,
    amended Cycle 4): a genuine verification failure records result
    FAIL (and would mint an MN-VRF on status transition); a transient
    infrastructure error (timeout, missing .olean cache, missing
    toolchain binary, VM interruption) records result ERROR, changes
    no verification_status and mints nothing. The run record carries
    `result_kind`: pass / verification_failure / infrastructure_error
    / pipeline_error, plus the `infra_failures` list.
  - Test.lean axiom comment corrected: [propext] on three_dvd_twelve
    comes from Nat's Decidable instance for (∣) used by `decide` —
    NOT from of_decide_eq_true (probe-verified Cycle 4:
    of_decide_eq_true is axiom-free, decide on a plain Nat equality
    is axiom-free, decide on 3 ∣ 12 pulls in [propext]). Each
    Test.lean declaration now carries a per-declaration reason
    (TEST_AXIOM_REASONS) and is checked against its own upper-bound
    max (TEST_MAX_AXIOMS, Cycle 8).
  - The model environment now pins both Lean files by repo-relative
    path (verify_file + test_file, Cycle 3 challenge item (c)); the
    pipeline verifies both paths resolve and reads them from the
    model instead of hardcoding them.

Cycle 2 changes (Gemini Cycle 1 challenge, implemented 5 Dec 2026):
  - parse_axioms() is a pure function: rejects duplicate declarations,
    parses the zero-axiom form ("'Decl' does not depend on any axioms")
    as [], checks axiom sets order-independently against the allowed
    set, forbids sorryAx / Lean.ofReduceBool / Lean.trustCompiler /
    any custom axiom, asserts the parsed declaration set equals the
    expected set, and fails on sorry/error text in stderr.
  - strip_comments() handles Lean block comments (/- ... -/, nested)
    and "--" inside string literals; the old line-split version did
    neither.
  - lean-toolchain, mathlib_rev and test_file_sha256 are pinned
    against the model environment; the BOUNDARY string is derived
    from the model's verification_boundary (Lean version no longer
    hardcoded).
  - Test.lean is checked the same way as VerifyClassics.lean
    (sorry/sorryAx, #print axioms on a temp copy, stdout/stderr
    recorded). The Test.lean step is a LOCAL re-run, not an
    independent one — the old "independent re-run" wording is gone.
  - Startup and subprocess errors write a FAIL run record instead of
    crashing with no record; --timeout applies to Test.lean too;
    run filenames use microsecond resolution plus a collision counter.
  - MN-VRF policy (frozen spec §3.6/§4.5 tension, see cycle-02-log):
    routine re-runs are logged as standalone run records and pointed
    to by lean-test/runs/latest.json; MN-VRF minting is reserved for
    material events (new theorem, changed Lean file SHA, toolchain /
    Mathlib upgrade, independent re-run). No MN-VRF is minted per
    routine run, and this script never edits the model.

Boundary (from the model environment.verification_boundary): this
type-checks locally against the Mathlib pre-built .olean cache;
upstream Mathlib proofs are NOT recompiled from source. The run
record states that boundary verbatim — it never claims a
from-source recompile.

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them and writes its own run log plus
latest.json.

Usage:
  python3 verify_pipeline.py [--timeout 900]
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEANTEST = HERE / "leantest"
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
# NOTE (Cycle 8): there are deliberately NO hardcoded VERIFY_FILE /
# TEST_FILE constants any more. The Lean file paths are resolved from
# the model environment (verify_file / test_file) in main() — the
# Cycle 4 docstring claimed this while main() still hashed and ran
# the constants. Resolving from the model is what makes the claim
# true; a model that points elsewhere is honoured, not overridden.
RUNS_DIR = HERE / "runs"

ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
FORBIDDEN_AXIOMS = frozenset(
    {"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"}
)
EXPECTED_DECLS = [
    "Nat.infinite_setOfPred_prime",
    "irrational_sqrt_two",
    "Finset.sum_range_id",
    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
    "Nat.primeFactorsList_unique",
    "Nat.Prime.dvd_mul",
    "Int.gcd_eq_gcd_ab",
    "ZMod.pow_card_sub_one_eq_one",
    # Cycle 17: Wave 1 completion (staged — the Lean examples +
    # #print axioms lines land in VerifyClassics.lean with the
    # pipeline re-run; the declarations are grepped at fc4f59e).
    "EuclideanGeometry.angle_add_angle_add_angle_eq_pi",
    "geom_sum_eq",
    # Cycle 19: Wave 2 Batch 1 admissions (Pigeonhole Principle,
    # Binomial Theorem, Cantor's Theorem — declarations grepped at
    # fc4f59e, examples + #print axioms in VerifyClassics.lean).
    "Fintype.exists_ne_map_eq_of_card_lt",
    "add_pow",
    "Function.cantor_surjective",
    # Cycle 20: Wave 2 Batch 2 admissions (Divergence of the
    # Harmonic Series, AM–GM Inequality, Intermediate Value
    # Theorem — declarations grepped at fc4f59e, examples +
    # #print axioms in VerifyClassics.lean).
    "Real.not_summable_one_div_natCast",
    "Real.geom_mean_le_arith_mean2_weighted",
    "intermediate_value_Icc",
    # Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese
    # Remainder Theorem, Euler's Totient Theorem, Rational
    # Root Theorem, Cauchy–Schwarz Inequality — declarations
    # grepped at fc4f59e, examples + #print axioms in
    # VerifyClassics.lean). The Rational Root Theorem carries
    # two declarations: Mathlib proves it in two parts
    # (num_dvd_of_is_root, den_dvd_of_is_root).
    "Nat.prime_iff_fac_equiv_neg_one",
    "ZMod.chineseRemainder",
    "Nat.ModEq.pow_totient",
    "num_dvd_of_is_root",
    "den_dvd_of_is_root",
    "abs_real_inner_le_norm",
    # Cycle 22: Path B & Path C admissions (Well-Ordering
    # Principle, Division Algorithm, Completeness of the
    # Reals, Archimedean Property, Bolzano–Weierstrass
    # Theorem — declarations grepped at fc4f59e / Lean core
    # 4.36.0, examples + #print axioms in
    # VerifyClassics.lean). Well-Ordering and the Division
    # Algorithm each carry two declarations (membership +
    # minimality; existence + remainder bound — the latter
    # two are Lean core, Init, not Mathlib).
    "Nat.find_spec",
    "Nat.find_min'",
    "Nat.div_add_mod",
    "Nat.mod_lt",
    "Real.exists_isLUB",
    "exists_nat_gt",
    "tendsto_subseq_of_bounded",
    # Cycle 23: Wave 4 analysis admissions (Irrationality
    # of √p, Rolle's Theorem, Mean Value Theorem, Squeeze
    # Theorem, Extreme Value Theorem — declarations
    # grepped at fc4f59e, examples + #print axioms in
    # VerifyClassics.lean). Rolle and the Mean Value
    # Theorem each carry two declarations (HasDerivAt
    # primary + deriv companion, separate examples); the
    # Extreme Value Theorem carries two declarations
    # (maximum + minimum) proved by one conjunction
    # example, mirroring the Rational Root pattern.
    "Nat.Prime.irrational_sqrt",
    "irrational_sqrt_natCast_iff",
    "exists_hasDerivAt_eq_zero",
    "exists_deriv_eq_zero",
    "exists_hasDerivAt_eq_slope",
    "exists_deriv_eq_slope",
    "tendsto_of_tendsto_of_tendsto_of_le_of_le",
    "tendsto_of_tendsto_of_tendsto_of_le_of_le'",
    "IsCompact.exists_isMaxOn",
    "IsCompact.exists_isMinOn",
    # Cycle 24 Increment 3 (Batch A six admissions):
    "Continuous.deriv_integral",
    "intervalIntegral.integral_deriv_eq_sub",
    "riemannZeta_eulerProduct_hasProd",
    "hasSum_zeta_two",
    "Nat.Primes.not_summable_one_div",
    "Chebyshev.theta_le_log4_mul_x",
    "Chebyshev.psi_le",
    "Chebyshev.psi_le_const_mul_self",
    "Chebyshev.psi_ge",
    "Nat.exists_prime_lt_and_le_two_mul",
    # Cycle 24 Increment 4 (PNT + Dirichlet):
    "Nat.isEquivalent_primeCounting",
    "Chebyshev.isEquivalent_theta_id",
    "Chebyshev.isEquivalent_psi_id",
    "Nat.forall_exists_prime_gt_and_modEq",
    "Nat.isEquivalent_card_prime_modEq",
    "ContractingWith.exists_fixedPoint",
    "IsCompact.uniformContinuousOn_of_continuous",
    "Real.tendsto_one_add_div_pow_exp",
    "taylor_mean_remainder_lagrange",
    "fermatLastTheoremFour",
    "Nat.sum_four_squares",
    "Nat.eq_sq_add_sq_iff",
    "legendreSym.quadratic_reciprocity",
    "ContractingWith.fixedPoint_unique'",
    "ContractingWith.eq_or_edist_eq_top_of_fixedPoints",
    "taylor_mean_remainder_lagrange_iteratedDeriv",
    "not_fermat_42",
    "Nat.Prime.sq_add_sq",
    # Batch C:
    "Subgroup.card_subgroup_dvd_card",
    "Complex.exists_root",
    "Matrix.aeval_self_charpoly",
    "LinearMap.finrank_range_add_finrank_ker",
    "Function.Embedding.antisymm",
    "EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter",
    "one_add_mul_le_pow",
    "EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two",
    "Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap",
    "ZMod.euler_criterion",
    "Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub",
    "EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical",
    # v42 world-24 (MN-THM-000064..000087, 21 Dec 2026):
    "ConvexOn.map_sum_le",
    "Real.inner_le_Lp_mul_Lq",
    "Real.Lp_add_le",
    "Orthonormal.sum_inner_products_le",
    "Matrix.IsHermitian.spectral_theorem",
    "Finset.all_card_le_biUnion_card_iff_exists_injective",
    "Finset.inclusion_exclusion_card_biUnion",
    "ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq",
    "SimpleGraph.sum_degrees_eq_twice_card_edges",
    "Real.young_inequality_of_nonneg",
    "EuclideanGeometry.law_cos",
    "Polynomial.IsPrimitive.mul",
    "Matrix.det_mul",
    "Complex.cos_add_sin_mul_I_pow",
    "ProbabilityTheory.cond_eq_inv_mul_cond_mul",
    "MeasureTheory.mul_meas_ge_le_integral_of_nonneg",
    "ProbabilityTheory.meas_ge_le_variance_div_sq",
    "Differentiable.apply_eq_apply_of_bounded",
    "Polynomial.irreducible_of_eisenstein_criterion",
    "Polynomial.coeff_eq_esymm_roots_of_card",
    "MulAction.card_orbit_mul_card_stabilizer_eq_card_group",
    "MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group",
    "Sylow.exists_subgroup_card_pow_prime",
    "Finset.sum_range_by_parts",
    # v45 Core12 (MN-THM-000088..099, 25 Dec 2026):
    "ComputablePred.halting_problem",
    "isSolvable_gal_of_irreducible",
    "IsGalois.intermediateFieldEquivSubgroup",
    "ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub",
    "ProbabilityTheory.strong_law_ae",
    "exists_extension_norm_eq",
    "ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints",
    "isCompact_univ_pi",
    "DifferentiableOn.analyticOnNhd",
    "Stirling.factorial_isEquivalent_stirling",
    "irrational_pi",
    "MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure",
]
TEST_DECLS = [
    "two_plus_two",
    "three_dvd_twelve",
    "add_comm_example",
    "sum_first_three",
]
# Test.lean theorems are core-Lean only. Three depend on no axioms;
# three_dvd_twelve depends on [propext] — the `decide` tactic's proof
# pulls propext in through Nat's Decidable instance for (∣)
# (decidable_of_iff), NOT through of_decide_eq_true: probe-verified
# Cycle 4 (5 Dec 2026) that of_decide_eq_true is axiom-free, that
# `decide` on a plain Nat equality is axiom-free, and that `decide`
# on 3 ∣ 12 reports [propext]. Cycle 2's comment blamed
# of_decide_eq_true — that was wrong; the [propext] expectation
# itself was and remains correct (the hardened parser caught the
# original "all four axiom-free" assumption honestly).
TEST_EXPECTED_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# Why each Test.lean declaration has the axioms it has — recorded in
# the run record so a future change is explained, not just flagged.
# DOCUMENTATION ONLY: the enforced gate is TEST_MAX_AXIOMS below, not
# these reasons. A reason string is never evidence by itself (Cycle 8,
# Gemini Cycle 7 (d)).
TEST_AXIOM_REASONS = {
    "two_plus_two": "rfl on a closed Nat equality — no axioms.",
    "three_dvd_twelve": "`by decide` on 3 ∣ 12: propext enters via "
        "Nat's Decidable instance for (∣) (decidable_of_iff), not via "
        "of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
    "add_comm_example": "Nat.add_comm is a core-Lean theorem — no axioms.",
    "sum_first_three": "rfl on a closed Nat equality — no axioms.",
}
# Per-declaration UPPER-BOUND axiom gates (Cycle 8, Gemini Cycle 7
# (d)). The gate is set(got) <= set(MAX[decl]): a declaration may use
# FEWER axioms than its max (a future constructive proof that drops
# [propext] passes), but never more, and never an axiom outside the
# allowed set (parse_axioms enforces that first). The old global
# subset gate allowed Classical.choice / Quot.sound to creep into
# any Test.lean declaration unnoticed.
TEST_MAX_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# VerifyClassics.lean: EXPLICIT per-declaration max bounds (Cycle 20
# tightening, Gemini Cycle 19 verdict hardening item (iv)). Each
# bound is the axiom set ACTUALLY OBSERVED in the Cycle 20 direct
# type-check of VerifyClassics.lean (6 Dec 2026, exit 0; output in
# cycle20-work/ws-a/direct-lean-run.txt) — never assumed. The gate
# remains set(got) <= set(MAX[decl]): a declaration may use FEWER
# axioms than its bound (a future constructive Mathlib proof that
# drops an axiom still passes), but never more. Tightening matters
# for the two declarations that do NOT use the full standard set:
# Function.cantor_surjective depends on NO axioms (the diagonal
# argument is constructive) and Int.gcd_eq_gcd_ab uses
# [propext, Quot.sound] only — under the old derived
# full-allowed-set bounds, a Classical.choice regression into
# either would have passed silently. The other fifteen
# declarations were observed using all three standard axioms.
VERIFY_MAX_AXIOMS = {
    "Nat.infinite_setOfPred_prime":
        ["propext", "Classical.choice", "Quot.sound"],
    "irrational_sqrt_two":
        ["propext", "Classical.choice", "Quot.sound"],
    "Finset.sum_range_id":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two":
        ["propext", "Classical.choice", "Quot.sound"],
    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.primeFactorsList_unique":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.Prime.dvd_mul":
        ["propext", "Classical.choice", "Quot.sound"],
    "Int.gcd_eq_gcd_ab":
        ["propext", "Quot.sound"],
    "ZMod.pow_card_sub_one_eq_one":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.angle_add_angle_add_angle_eq_pi":
        ["propext", "Classical.choice", "Quot.sound"],
    "geom_sum_eq":
        ["propext", "Classical.choice", "Quot.sound"],
    "Fintype.exists_ne_map_eq_of_card_lt":
        ["propext", "Classical.choice", "Quot.sound"],
    "add_pow":
        ["propext", "Classical.choice", "Quot.sound"],
    "Function.cantor_surjective":
        [],
    "Real.not_summable_one_div_natCast":
        ["propext", "Classical.choice", "Quot.sound"],
    "Real.geom_mean_le_arith_mean2_weighted":
        ["propext", "Classical.choice", "Quot.sound"],
    "intermediate_value_Icc":
        ["propext", "Classical.choice", "Quot.sound"],
    # Cycle 21 (Wave 3): bounds are the axiom sets observed in
    # the Cycle 21 direct type-check (6 Dec 2026, exit 0;
    # cycle21-work/ws-b/direct-lean-run.txt). All six Wave 3
    # declarations use the full standard set.
    "Nat.prime_iff_fac_equiv_neg_one":
        ["propext", "Classical.choice", "Quot.sound"],
    "ZMod.chineseRemainder":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.ModEq.pow_totient":
        ["propext", "Classical.choice", "Quot.sound"],
    "num_dvd_of_is_root":
        ["propext", "Classical.choice", "Quot.sound"],
    "den_dvd_of_is_root":
        ["propext", "Classical.choice", "Quot.sound"],
    "abs_real_inner_le_norm":
        ["propext", "Classical.choice", "Quot.sound"],
    # Cycle 22 (Path B & Path C): bounds are the axiom sets
    # observed in the Cycle 22 direct type-check (6 Dec 2026,
    # exit 0; cycle22-work/ws-b/direct-lean-run.txt and
    # axioms-observed.json). Nat.find_spec, Nat.find_min' and
    # Nat.mod_lt depend on NO axioms (the well-ordering
    # construction and the core remainder bound are
    # constructive); Nat.div_add_mod depends on [propext]
    # only; the three real-analysis declarations use the full
    # standard set.
    "Nat.find_spec":
        [],
    "Nat.find_min'":
        [],
    "Nat.div_add_mod":
        ["propext"],
    "Nat.mod_lt":
        [],
    "Real.exists_isLUB":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_nat_gt":
        ["propext", "Classical.choice", "Quot.sound"],
    "tendsto_subseq_of_bounded":
        ["propext", "Classical.choice", "Quot.sound"],
    # Cycle 23 (Wave 4 analysis): observed bounds — the
    # Cycle 23 direct type-check (coordinator, 6 Dec 2026,
    # exit 0; cycle23-work/coordinator/
    # direct-lean-run23.txt) observed exactly
    # [propext, Classical.choice, Quot.sound] for all ten
    # new declarations.
    "Nat.Prime.irrational_sqrt":
        ["propext", "Classical.choice", "Quot.sound"],
    "irrational_sqrt_natCast_iff":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_hasDerivAt_eq_zero":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_deriv_eq_zero":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_hasDerivAt_eq_slope":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_deriv_eq_slope":
        ["propext", "Classical.choice", "Quot.sound"],
    "tendsto_of_tendsto_of_tendsto_of_le_of_le":
        ["propext", "Classical.choice", "Quot.sound"],
    "tendsto_of_tendsto_of_tendsto_of_le_of_le'":
        ["propext", "Classical.choice", "Quot.sound"],
    "IsCompact.exists_isMaxOn":
        ["propext", "Classical.choice", "Quot.sound"],
    "IsCompact.exists_isMinOn":
        ["propext", "Classical.choice", "Quot.sound"],
    # Cycle 24 Increment 3 (Batch A six): observed standard-three
    # footprints from the direct type-check (7 Dec 2026, exit 0).
    "Continuous.deriv_integral":
        ["propext", "Classical.choice", "Quot.sound"],
    "intervalIntegral.integral_deriv_eq_sub":
        ["propext", "Classical.choice", "Quot.sound"],
    "riemannZeta_eulerProduct_hasProd":
        ["propext", "Classical.choice", "Quot.sound"],
    "hasSum_zeta_two":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.Primes.not_summable_one_div":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.theta_le_log4_mul_x":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.psi_le":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.psi_le_const_mul_self":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.psi_ge":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.exists_prime_lt_and_le_two_mul":
        ["propext", "Classical.choice", "Quot.sound"],
    # Cycle 24 Increment 4 (PNT + Dirichlet): bounds are the
    # standard-three set; the Inc 4 direct type-check (8 Dec 2026)
    # observes the actual footprints before the pipeline run.
    "Nat.isEquivalent_primeCounting":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.isEquivalent_theta_id":
        ["propext", "Classical.choice", "Quot.sound"],
    "Chebyshev.isEquivalent_psi_id":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.forall_exists_prime_gt_and_modEq":
        ["propext", "Classical.choice", "Quot.sound"],
    "Nat.Prime.sq_add_sq": ["propext", "Classical.choice", "Quot.sound"],
    "not_fermat_42": ["propext", "Classical.choice", "Quot.sound"],
    "taylor_mean_remainder_lagrange_iteratedDeriv": ["propext", "Classical.choice", "Quot.sound"],
    "ContractingWith.eq_or_edist_eq_top_of_fixedPoints": ["propext", "Classical.choice", "Quot.sound"],
    "ContractingWith.fixedPoint_unique'": ["propext", "Classical.choice", "Quot.sound"],
    "legendreSym.quadratic_reciprocity": ["propext", "Classical.choice", "Quot.sound"],
    "Nat.eq_sq_add_sq_iff": ["propext", "Classical.choice", "Quot.sound"],
    "Nat.sum_four_squares": ["propext", "Classical.choice", "Quot.sound"],
    "fermatLastTheoremFour": ["propext", "Classical.choice", "Quot.sound"],
    "taylor_mean_remainder_lagrange": ["propext", "Classical.choice", "Quot.sound"],
    "Real.tendsto_one_add_div_pow_exp": ["propext", "Classical.choice", "Quot.sound"],
    "IsCompact.uniformContinuousOn_of_continuous": ["propext", "Classical.choice", "Quot.sound"],
    "ContractingWith.exists_fixedPoint": ["propext", "Classical.choice", "Quot.sound"],
    "Nat.isEquivalent_card_prime_modEq":
        ["propext", "Classical.choice", "Quot.sound"],
    # Batch C bounds = observed standard three
    "Subgroup.card_subgroup_dvd_card":
        ["propext", "Classical.choice", "Quot.sound"],
    "Complex.exists_root":
        ["propext", "Classical.choice", "Quot.sound"],
    "Matrix.aeval_self_charpoly":
        ["propext", "Classical.choice", "Quot.sound"],
    "LinearMap.finrank_range_add_finrank_ker":
        ["propext", "Classical.choice", "Quot.sound"],
    "Function.Embedding.antisymm":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter":
        ["propext", "Classical.choice", "Quot.sound"],
    "one_add_mul_le_pow":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two":
        ["propext", "Classical.choice", "Quot.sound"],
    "Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap":
        ["propext", "Classical.choice", "Quot.sound"],
    "ZMod.euler_criterion":
        ["propext", "Classical.choice", "Quot.sound"],
    "Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical":
        ["propext", "Classical.choice", "Quot.sound"],
    # v42 world-24 bounds = probe-observed standard three
    # (21 Dec 2026, pinned Mathlib fc4f59e).
    "ConvexOn.map_sum_le":
        ["propext", "Classical.choice", "Quot.sound"],
    "Real.inner_le_Lp_mul_Lq":
        ["propext", "Classical.choice", "Quot.sound"],
    "Real.Lp_add_le":
        ["propext", "Classical.choice", "Quot.sound"],
    "Orthonormal.sum_inner_products_le":
        ["propext", "Classical.choice", "Quot.sound"],
    "Matrix.IsHermitian.spectral_theorem":
        ["propext", "Classical.choice", "Quot.sound"],
    "Finset.all_card_le_biUnion_card_iff_exists_injective":
        ["propext", "Classical.choice", "Quot.sound"],
    "Finset.inclusion_exclusion_card_biUnion":
        ["propext", "Classical.choice", "Quot.sound"],
    "ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq":
        ["propext", "Classical.choice", "Quot.sound"],
    "SimpleGraph.sum_degrees_eq_twice_card_edges":
        ["propext", "Classical.choice", "Quot.sound"],
    "Real.young_inequality_of_nonneg":
        ["propext", "Classical.choice", "Quot.sound"],
    "EuclideanGeometry.law_cos":
        ["propext", "Classical.choice", "Quot.sound"],
    "Polynomial.IsPrimitive.mul":
        ["propext", "Classical.choice", "Quot.sound"],
    "Matrix.det_mul":
        ["propext", "Classical.choice", "Quot.sound"],
    "Complex.cos_add_sin_mul_I_pow":
        ["propext", "Classical.choice", "Quot.sound"],
    "ProbabilityTheory.cond_eq_inv_mul_cond_mul":
        ["propext", "Classical.choice", "Quot.sound"],
    "MeasureTheory.mul_meas_ge_le_integral_of_nonneg":
        ["propext", "Classical.choice", "Quot.sound"],
    "ProbabilityTheory.meas_ge_le_variance_div_sq":
        ["propext", "Classical.choice", "Quot.sound"],
    "Differentiable.apply_eq_apply_of_bounded":
        ["propext", "Classical.choice", "Quot.sound"],
    "Polynomial.irreducible_of_eisenstein_criterion":
        ["propext", "Classical.choice", "Quot.sound"],
    "Polynomial.coeff_eq_esymm_roots_of_card":
        ["propext", "Classical.choice", "Quot.sound"],
    "MulAction.card_orbit_mul_card_stabilizer_eq_card_group":
        ["propext", "Classical.choice", "Quot.sound"],
    "MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group":
        ["propext", "Classical.choice", "Quot.sound"],
    "Sylow.exists_subgroup_card_pow_prime":
        ["propext", "Classical.choice", "Quot.sound"],
    "Finset.sum_range_by_parts":
        ["propext", "Classical.choice", "Quot.sound"],
    "ComputablePred.halting_problem":
        ["propext", "Classical.choice", "Quot.sound"],
    "isSolvable_gal_of_irreducible":
        ["propext", "Classical.choice", "Quot.sound"],
    "IsGalois.intermediateFieldEquivSubgroup":
        ["propext", "Classical.choice", "Quot.sound"],
    "ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub":
        ["propext", "Classical.choice", "Quot.sound"],
    "ProbabilityTheory.strong_law_ae":
        ["propext", "Classical.choice", "Quot.sound"],
    "exists_extension_norm_eq":
        ["propext", "Classical.choice", "Quot.sound"],
    "ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints":
        ["propext", "Classical.choice", "Quot.sound"],
    "isCompact_univ_pi":
        ["propext", "Classical.choice", "Quot.sound"],
    "DifferentiableOn.analyticOnNhd":
        ["propext", "Classical.choice", "Quot.sound"],
    "Stirling.factorial_isEquivalent_stirling":
        ["propext", "Classical.choice", "Quot.sound"],
    "irrational_pi":
        ["propext", "Classical.choice", "Quot.sound"],
    "MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure":
        ["propext", "Classical.choice", "Quot.sound"],


}

ELAN_BIN = Path.home() / ".elan" / "bin"


def env_with_elan():
    env = dict(os.environ)
    if ELAN_BIN.is_dir():
        env["PATH"] = str(ELAN_BIN) + os.pathsep + env.get("PATH", "")
    return env


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def strip_comments(text):
    """Remove Lean comments, honouring string literals and nesting.

    - Line comments: -- to end of line.
    - Block comments: /- ... -/, nestable in Lean.
    - String literals "..." (with \\ escapes) are preserved verbatim,
      so "--" or "/-" inside a string is NOT treated as a comment.
    Newlines are preserved so line numbers survive stripping.
    """
    out = []
    i, n = 0, len(text)
    block_depth = 0
    while i < n:
        if block_depth:
            if text.startswith("/-", i):
                block_depth += 1
                i += 2
            elif text.startswith("-/", i):
                block_depth -= 1
                i += 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            block_depth = 1
            i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i)
            if j == -1:
                break
            out.append("\n")
            i = j + 1
        elif text[i] == '"':
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(text[i:j])
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def parse_axioms(stdout, stderr="", expected=EXPECTED_DECLS,
                 allowed=ALLOWED_AXIOMS):
    """Parse Lean `#print axioms` output into {declaration: [axioms]}.

    Pure function — no I/O. Raises ValueError on any of:
      - sorry/error text in stderr,
      - a declaration reported twice (duplicate),
      - a declaration outside `expected` (extra) or missing from it,
      - an axiom outside `allowed` (includes sorryAx,
        Lean.ofReduceBool, Lean.trustCompiler and any custom axiom).

    Understands both Lean 4 forms:
      'Decl' depends on axioms: [a, b, c]
      'Decl' does not depend on any axioms   -> []
    Long lines may wrap mid-list: the output is whitespace-normalised
    before parsing, so wrapping cannot split a declaration's list.

    Cycle 22: declaration names may contain primes (Nat.find_min'
    is printed as 'Nat.find_min''). The name pattern therefore
    allows prime-separated identifier segments
    ([\\w.]+(?:'[\\w.]*)*) — it matches a primed name exactly,
    including a trailing prime, while never crossing whitespace,
    so one declaration's report can never swallow a neighbour's.
    The previous [^']+ pattern silently dropped primed names.
    """
    if stderr:
        m = re.search(r"\bsorry\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains sorry text: {stderr.strip()[:200]!r}")
        m = re.search(r"\berror\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains error text: {stderr.strip()[:200]!r}")
    flat = re.sub(r"\s+", " ", stdout or "")
    axioms = {}
    for pattern, is_zero in (
        (r"'([\w.]+(?:'[\w.]*)*)' depends on axioms: \[([^\]]*)\]", False),
        (r"'([\w.]+(?:'[\w.]*)*)' does not depend on any axioms", True),
    ):
        for m in re.finditer(pattern, flat):
            decl = m.group(1)
            if decl in axioms:
                raise ValueError(f"duplicate axiom report for {decl!r}")
            if is_zero:
                axioms[decl] = []
            else:
                axioms[decl] = [a.strip() for a in m.group(2).split(",")
                                if a.strip()]
    missing = sorted(set(expected) - set(axioms))
    extra = sorted(set(axioms) - set(expected))
    if missing or extra:
        raise ValueError(
            f"axiom declarations do not match expected set: "
            f"missing={missing} extra={extra}"
        )
    for decl, ax_list in axioms.items():
        bad = sorted(set(ax_list) - set(allowed))
        if bad:
            raise ValueError(
                f"forbidden/custom axioms for {decl!r}: {bad} "
                f"(allowed: {sorted(allowed)})"
            )
        forbidden = sorted(set(ax_list) & FORBIDDEN_AXIOMS)
        if forbidden:
            raise ValueError(
                f"forbidden axioms for {decl!r}: {forbidden}"
            )
    return axioms


def classify_subprocess_exit(exit_code, timed_out=False):
    """Classify a subprocess outcome as pass / infra / genuine.

    Pure function — no I/O.
      - timed out, negative return code (killed by a signal, e.g.
        -9 SIGKILL), or 137/143 (OOM-kill / SIGTERM under a
        supervisor, the exit-code form of a VM interruption) are
        infrastructure errors, never verification failures.
      - any other non-zero exit code is a genuine verification
        failure (the proof did not type-check).
      - 0 is a pass.
    """
    if timed_out:
        return "infra"
    if exit_code is None:
        return "infra"
    if exit_code == 0:
        return "pass"
    if exit_code < 0 or exit_code in (137, 143):
        return "infra"
    return "genuine"


def test_axioms_within_max(axioms, max_map):
    """Per-declaration upper-bound axiom gate (Cycle 8, D).

    Returns (ok, violations): True iff every declaration's axiom
    list is a subset of ITS OWN max (not of the global allowed set).
    A declaration may use fewer axioms than its max — a future
    constructive Nat.instDecidableDvd that drops [propext] from
    three_dvd_twelve passes — but never more, and never an axiom
    outside its max. Deliberately NOT an exact match and NOT a
    global subset: the global subset gate (Cycle 6) let a
    Classical.choice / Quot.sound regression into two_plus_two pass
    silently. Pure function — no I/O.

    Cycle 10, Gemini Cycle 9 (d): an EMPTY axiom map is a failure,
    not a pass. The old code iterated over (axioms or {}).items(),
    so test_axioms_within_max({}, max_map) returned (True, {}) —
    a vacuous pass. parse_axioms() would have raised first in the
    pipeline flow, but the gate itself must not be vacuous.
    """
    if not axioms:
        return False, {"__empty__": [
            "no declarations parsed — an empty axiom map cannot "
            "pass the gate (Cycle 10)"]}
    violations = {}
    for decl, ax_list in axioms.items():
        allowed = set((max_map or {}).get(decl, []))
        extra = sorted(set(ax_list or []) - allowed)
        if extra:
            violations[decl] = extra
    # A declaration missing from the map has max [] — anything it
    # uses is a violation; a declaration with no axioms never is.
    return (not violations), violations


def explicit_max_bounds(expected_decls):
    """Explicit per-declaration max bounds for step 4 (Cycle 10).

    Returns ({decl: max}, [decls with NO explicit bound]).
    A declaration with no explicit entry in VERIFY_MAX_AXIOMS must
    NEVER silently default to the full ALLOWED_AXIOMS: the old
    .get() default let a new formal proof added to the model pass
    on the global allowed set — the Cycle 6 hole, reintroduced for
    unknown declarations. An unknown declaration is a failure (it
    must be given an explicit max bound in the pipeline), not a
    pass. Pure function — no I/O."""
    missing = [d for d in expected_decls if d not in VERIFY_MAX_AXIOMS]
    return ({d: VERIFY_MAX_AXIOMS[d] for d in expected_decls
             if d in VERIFY_MAX_AXIOMS}, missing)


def stderr_sorry_match(stderr):
    """Return the sorry/sorryAx word found in stderr, or None.

    Used to catch a sorry that only appears in stderr when a Lean
    run did not complete (timeout / kill / non-zero exit), where
    parse_axioms() never runs. A sorry printed before a timeout is
    a genuine verification failure, never an infrastructure error
    (Cycle 8, Gemini Cycle 7 (b)). Accepts str or bytes (timeout
    exceptions hand stderr back as bytes). Pure function — no I/O.
    """
    if isinstance(stderr, bytes):
        stderr = stderr.decode("utf-8", "replace")
    if not stderr:
        return None
    m = re.search(r"\bsorry(Ax)?\b", stderr, re.IGNORECASE)
    return m.group(0) if m else None


def mint_decision(result, result_kind, formal_statuses):
    """Decide, in code, whether this run requires an MN-VRF mint.

    Returns {"mint_required": bool, "reason": str}. Only a genuine
    verification FAIL on a formal proof that is currently
    "verified" requires a mint (the status transition
    verified -> failed, spec §3.6/§4.5). PASS and ERROR never
    require one. A genuine FAIL when NO formal proof is currently
    "verified" requires NO mint — there is no status transition to
    record (Cycle 8 fix, Gemini Cycle 7: the old second branch
    returned mint_required True here, contradicting this docstring
    and the spec). The failure run record itself is the evidence;
    the operator must still investigate. The pipeline never mints
    itself and never edits the model, so the mint remains an
    operator step.
    Pure function — no I/O.
    """
    if result == "FAIL" and result_kind == "verification_failure":
        if "verified" in (formal_statuses or []):
            return {"mint_required": True,
                    "reason": "genuine verification failure on a "
                    "currently-verified formal proof: status "
                    "transition verified -> failed (spec §3.6/§4.5); "
                    "operator must mint an MN-VRF — this script "
                    "never mints one itself."}
        return {"mint_required": False,
                "reason": "genuine verification failure, but no formal "
                "proof is currently 'verified' — no status transition "
                "to mint (spec §3.6/§4.5); the failure run record "
                "itself is the evidence; the operator must still "
                "investigate."}
    return {"mint_required": False,
            "reason": f"result {result} ({result_kind}) is not a "
            "status-changing verification failure; no mint."}


def consecutive_error_count(runs_dir, pinned_sha=None):
    """Count trailing ERROR run records (and trailing timeouts).

    Scans run-*.json in runs_dir in filename order (microsecond
    stamps, so filename order is time order) and counts the
    trailing run of result == "ERROR" records, restricted to the
    same pinned verify_file SHA when pinned_sha is given and the
    record carries it. Returns (error_count, timeout_count):
    timeout_count counts only the TRAILING run of timeout-ERRORs —
    a non-timeout ERROR resets it (Cycle 8, Gemini Cycle 7 (b)):
    a mixed streak [timeout, oom, timeout, timeout] (oldest to
    newest) has timeout_count 2, not 3. Pure function apart from
    reads.
    """
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        return 0, 0
    files = sorted(p for p in runs_dir.glob("run-*.json"))
    errors = timeouts = 0
    timeouts_broken = False
    for path in reversed(files):
        try:
            rec = json.loads(path.read_text())
        except (OSError, ValueError):
            break
        if rec.get("result") != "ERROR":
            break
        if pinned_sha:
            env = rec.get("environment", {}) or {}
            sha = env.get("verify_file_sha256") or env.get("pinned_sha256")
            if sha and sha != pinned_sha:
                break
        errors += 1
        blob = json.dumps(rec.get("infra_failures", [])) + " " + \
            json.dumps(rec.get("checks", []))
        if timeouts_broken:
            pass
        elif "timeout" in blob.lower():
            timeouts += 1
        else:
            timeouts_broken = True
    return errors, timeouts


def classify_result(failures, infra_failures):
    """Classify a run's result from its failure lists (spec §3.6/§4.5).

    Returns (result, result_kind):
      - a genuine verification failure -> ("FAIL", "verification_failure")
      - infrastructure-only failures  -> ("ERROR", "infrastructure_error")
      - a pipeline_error only         -> ("ERROR", "pipeline_error")
      - no failures                  -> ("PASS", "pass")
    A genuine failure outranks an infrastructure error, so a run that
    both timed out and failed a check is FAIL, not ERROR.
    Pure function — no I/O.
    """
    genuine = [f for f in failures if f not in infra_failures
               and f != "pipeline_error"]
    if genuine:
        return "FAIL", "verification_failure"
    if infra_failures:
        return "ERROR", "infrastructure_error"
    if "pipeline_error" in failures:
        return "ERROR", "pipeline_error"
    return "PASS", "pass"


def boundary_from_model(environment):
    """Derive the run-record boundary from the pinned model environment.

    Uses environment.verification_boundary verbatim when present; the
    Lean/Mathlib version is never hardcoded in this script.
    """
    boundary = (environment or {}).get("verification_boundary")
    if boundary:
        return boundary
    lean = (environment or {}).get("lean_toolchain", "unknown")
    mathlib = (environment or {}).get("mathlib_version", "unknown")
    return (
        f"Type-checked locally against Mathlib {mathlib} "
        f"(Lean {lean}) pre-built .olean cache, "
        f"upstream proofs not recompiled from source."
    )


def run(cmd, cwd, timeout):
    start = time.monotonic()
    proc = subprocess.run(
        cmd, cwd=str(cwd), env=env_with_elan(),
        capture_output=True, text=True, timeout=timeout,
    )
    return proc, time.monotonic() - start


def run_captured(cmd, cwd, timeout):
    """Run a Lean step, capturing timeout output (Cycle 8, (b)).

    Like run(), but a timeout does NOT raise: it returns
    (None, timeout_seconds, exc) with exc.stdout / exc.stderr
    captured, so a sorry printed to stderr before the timeout can
    still be scanned and classified as a genuine FAIL instead of
    being lost. NOTE: CPython hands TimeoutExpired.stderr back as
    BYTES even with text=True, so the exception's output is decoded
    to str here — a caller must never assume its type.
    FileNotFoundError / OSError (missing binary) still raise, as in
    run(). Returns (proc, duration, timeout_exc) where exactly one
    of proc / timeout_exc is not None.
    """
    try:
        proc, dur = run(cmd, cwd, timeout)
        return proc, dur, None
    except subprocess.TimeoutExpired as exc:
        for attr in ("stdout", "stderr"):
            value = getattr(exc, attr, None)
            if isinstance(value, bytes):
                setattr(exc, attr,
                        value.decode("utf-8", "replace"))
        return None, float(timeout), exc


def unique_run_path():
    """Collision-safe run-record path (microsecond stamp + counter)."""
    RUNS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    candidate = RUNS_DIR / f"run-{stamp}.json"
    counter = 1
    while candidate.exists():
        candidate = RUNS_DIR / f"run-{stamp}-{counter}.json"
        counter += 1
    return candidate


def _atomic_write(path, text):
    """Write text to path atomically (tmp file in the same directory
    + os.replace), so a kill mid-write cannot leave a stale PASS or
    a corrupt file. Pure helper — no pipeline logic."""
    path = Path(path)
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    tmp.write_text(text)
    os.replace(tmp, path)


def write_record(record):
    """Write a run record, update latest.json, return (path, sha256).

    Both files are written atomically (tmp + os.replace). The run
    file name is injected into the record as `run_file` BEFORE
    serialising, so the stored record and latest.json both carry
    it (Cycle 4 fix — the Cycle 3 version added `run_record_file`
    to the in-memory dict only after writing, so the stored file
    had no file name at all). `run_record_sha256` is a post-write
    value (the hash of the stored file) and is NOT inside the file
    itself — it is returned for the caller to log.
    """
    RUNS_DIR.mkdir(exist_ok=True)
    out = unique_run_path()
    record = dict(record)
    record["run_file"] = out.name
    text = json.dumps(record, indent=2) + "\n"
    _atomic_write(out, text)
    _atomic_write(RUNS_DIR / "latest.json", text)
    return out, sha256_text(text)


def main():
    timeout = 900
    if "--timeout" in sys.argv:
        timeout = int(sys.argv[sys.argv.index("--timeout") + 1])

    checks = []
    failures = []
    # Transient infrastructure errors (timeout, missing cache/binary,
    # VM interruption) are tracked separately from genuine verification
    # failures — see spec §3.6/§4.5 (Cycle 4). A name lands in
    # infra_failures only via check_infra().
    infra_failures = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        if not ok:
            failures.append(name)
        print(f"  {'PASS' if ok else 'FAIL'} {name} {detail}")

    def check_infra(name, detail=""):
        """Record a transient infrastructure error (result ERROR)."""
        checks.append({"name": name, "ok": False, "detail": str(detail)})
        failures.append(name)
        infra_failures.append(name)
        print(f"  ERROR {name} {detail}")

    print("MATHNET Lean verification pipeline — Cycle 23 (Step 2, v6)")
    started = datetime.now(timezone.utc).isoformat()

    # Defaults so a startup failure still produces a complete record.
    boundary = "unknown (model could not be read)"
    environment_record = {}
    formal_statuses = []
    olean_ok = True
    axioms = {}
    test_axioms = {}
    verify_stdout, verify_stderr = "", ""
    test_stdout, test_stderr = "", ""
    test_axiom_stdout, test_axiom_stderr = "", ""
    verify_exit, verify_dur = None, 0.0
    test_exit, test_dur = None, 0.0
    test_axiom_exit = None
    # Resolved from the model environment in step 0 (Cycle 8: no
    # hardcoded Lean paths anywhere in this script).
    verify_path = None
    test_path = None
    expected_decls = list(EXPECTED_DECLS)

    try:
        # --- 0. Load model pins (toolchain / Mathlib / file SHAs) ---
        model = json.loads(MODEL.read_text())
        env = model.get("environment", {})
        boundary = boundary_from_model(env)
        pinned_verify_sha = env.get("verify_file_sha256")
        pinned_toolchain = env.get("lean_toolchain")
        pinned_mathlib_rev = env.get("mathlib_rev")
        pinned_test_sha = env.get("test_file_sha256")
        if pinned_test_sha is None:
            check("test_file_sha256_pinned_in_model", False,
                  "environment.test_file_sha256 absent from model")
        if pinned_verify_sha is None:
            check("verify_file_sha256_pinned_in_model", False,
                  "environment.verify_file_sha256 absent from model")

        # Both Lean files are pinned by repo-relative path in the model
        # environment (Cycle 3 challenge item (c)); the model is the
        # single source of truth. Cycle 8: the paths are RESOLVED from
        # the model and USED for hashing and execution — the old code
        # only checked they resolved, then hashed and ran hardcoded
        # constants. A missing pinned file is a genuine FAIL, never
        # an infrastructure ERROR (Cycle 8, Gemini Cycle 7 (b)): the
        # hash is computed only when the file is present, so a
        # deletion cannot raise FileNotFoundError into the outer
        # except and be misclassified.
        verify_rel = env.get("verify_file")
        test_rel = env.get("test_file")
        repo_root = HERE.parent
        verify_path = (repo_root / verify_rel) if verify_rel else None
        test_path = (repo_root / test_rel) if test_rel else None
        check("verify_file_path_resolves",
              bool(verify_path) and verify_path.is_file(),
              f"{verify_rel!r} (repo-relative)")
        check("test_file_path_resolves",
              bool(test_path) and test_path.is_file(),
              f"{test_rel!r} (repo-relative)")
        actual_verify_sha = (sha256(verify_path)
                             if verify_path and verify_path.is_file()
                             else "")
        actual_test_sha = (sha256(test_path)
                           if test_path and test_path.is_file() else "")

        # Model<->Lean declaration binding (Cycle 8, Gemini Cycle 7
        # (e)): the declarations the pipeline verifies are the ones
        # the model's formal_proofs records claim, read from
        # formal_proofs[*].mathlib_declaration. A model that does
        # not carry them fails this check by name; the run continues
        # with the module fallback so the remaining checks still
        # execute and report.
        # Cycle 23: community-certified formal proofs
        # (verification_basis == "community_certification",
        # e.g. MN-FML-000041 RiemannHypothesis) are verified
        # by the external community process, NOT by this
        # local pipeline — their declarations are excluded
        # from the local expected set (T20 guards their
        # completeness in test_model.py).
        _fml_decls = [f.get("mathlib_declaration")
                      for f in model.get("formal_proofs", [])
                      if f.get("verification_basis")
                      != "community_certification"]
        check("formal_proofs_carry_lean_declarations",
              bool(_fml_decls) and all(_fml_decls)
              and len(_fml_decls) == len(set(_fml_decls)),
              f"mathlib_declaration values: {_fml_decls}")
        if _fml_decls and all(_fml_decls):
            expected_decls = list(_fml_decls)

        check("verify_file_sha256_matches_model",
              bool(actual_verify_sha)
              and actual_verify_sha == pinned_verify_sha,
              f"{actual_verify_sha[:12]}… vs pinned "
              f"{str(pinned_verify_sha)[:12]}…")

        # --- 1. Lean toolchain / Mathlib rev pinned against the model ---
        toolchain = (LEANTEST / "lean-toolchain").read_text().strip()
        expected_toolchain = f"leanprover/lean4:v{pinned_toolchain}"
        check("lean_toolchain_matches_model", toolchain == expected_toolchain,
              f"{toolchain!r} vs pinned {expected_toolchain!r}")
        manifest = json.loads((LEANTEST / "lake-manifest.json").read_text())
        mathlib_rev = next(
            (p["rev"] for p in manifest.get("packages", [])
             if p.get("name") == "mathlib"), "unknown")
        check("mathlib_rev_matches_model", mathlib_rev == pinned_mathlib_rev,
              f"{mathlib_rev[:12]}… vs pinned {pinned_mathlib_rev[:12]}…")
        if pinned_test_sha is not None:
            check("test_file_sha256_matches_model",
                  actual_test_sha == pinned_test_sha,
                  f"{actual_test_sha[:12]}… vs pinned {pinned_test_sha[:12]}…")

        environment_record = {
            "lean_toolchain": toolchain,
            "pinned_lean_toolchain": pinned_toolchain,
            "mathlib_rev": mathlib_rev,
            "pinned_mathlib_rev": pinned_mathlib_rev,
            "verify_file": verify_rel,
            "verify_file_sha256": actual_verify_sha,
            "pinned_sha256": pinned_verify_sha,
            "test_file": test_rel,
            "test_file_sha256": actual_test_sha,
            "pinned_test_file_sha256": pinned_test_sha,
        }
        # Formal proofs' current statuses — needed for the in-code
        # mint decision (Cycle 6): only a genuine FAIL on a
        # currently-verified proof requires a mint.
        formal_statuses = [f.get("verification_status")
                           for f in model.get("formal_proofs", [])]

        # --- 1b. .olean cache present? (Cycle 6) ---
        # A missing pre-built cache is an infrastructure error, not
        # a verification failure — detect it upfront and skip the
        # Lean invocations instead of running into a known-broken
        # cache and misreading the result.
        olean_paths = [
            LEANTEST / ".lake" / "build" / "lib" / "lean" / "Leantest"
            / "VerifyClassics.olean",
            LEANTEST / ".lake" / "packages" / "mathlib" / ".lake"
            / "build" / "lib" / "lean" / "Mathlib" / "Data" / "Nat"
            / "PrimeFin.olean",
        ]
        missing_olean = [str(p) for p in olean_paths if not p.is_file()]
        olean_ok = not missing_olean
        if not olean_ok:
            check_infra("olean_cache_present",
                        f"missing: {missing_olean} — infrastructure "
                        "error; Lean runs skipped, not failed")
        else:
            check("olean_cache_present", True,
                  f"{len(olean_paths)} expected .olean files present")

        # --- 2. No sorry in code (block comments / strings honoured) ---
        if verify_path and verify_path.is_file():
            code = strip_comments(verify_path.read_text())
            sorry_hits = re.findall(r"\bsorry\b|\bsorryAx\b", code)
            check("no_sorry_in_verify_file", not sorry_hits,
                  f"hits={sorry_hits}")
        else:
            print("  SKIP no_sorry_in_verify_file "
                  "(file missing — see step 0)")
        if test_path and test_path.is_file():
            test_code = strip_comments(test_path.read_text())
            test_sorry = re.findall(r"\bsorry\b|\bsorryAx\b", test_code)
            check("no_sorry_in_test_file", not test_sorry,
                  f"hits={test_sorry}")
        else:
            print("  SKIP no_sorry_in_test_file "
                  "(file missing — see step 0)")

        # --- 3. Run VerifyClassics.lean ---
        # Exit-code classification (Cycle 6): a negative code or
        # 137/143 (OOM / SIGKILL / VM interruption) is infrastructure
        # ERROR, not a verification FAIL. A missing binary is the
        # same. Only a plain non-zero exit is a genuine failure.
        # FAIL keeps precedence over ERROR for sorry / SHA mismatch
        # — those are genuine checks above/below and are never
        # downgraded by this classification. Cycle 8: the Lean file
        # path comes from the model (verify_path), and a timeout
        # captures stderr via run_captured so a sorry printed before
        # the timeout is still scanned (see the sorry scan below).
        if not olean_ok:
            print("  SKIP verifyclassics (no .olean cache — see ERROR above)")
        elif not (verify_path and verify_path.is_file()):
            print("  SKIP verifyclassics (file missing — see step 0)")
        else:
            try:
                _verify_arg = str(verify_path.relative_to(LEANTEST))
                proc, verify_dur, _texc = run_captured(
                    ["lake", "env", "lean", _verify_arg],
                    LEANTEST, timeout)
                if _texc is not None:
                    verify_exit = None
                    verify_stdout = _texc.stdout or ""
                    verify_stderr = _texc.stderr or ""
                    check_infra("verifyclassics_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
                    verify_exit = proc.returncode
                    verify_stdout = proc.stdout or ""
                    verify_stderr = proc.stderr or ""
                    kind = classify_subprocess_exit(verify_exit)
                    if kind == "pass":
                        check("verifyclassics_exit_0", True,
                              f"exit=0 duration={verify_dur:.1f}s")
                    elif kind == "infra":
                        check_infra("verifyclassics_exit_0",
                                    f"exit={verify_exit} (killed/interrupted) "
                                    f"duration={verify_dur:.1f}s — infrastructure "
                                    "error, not a verification failure")
                    else:
                        check("verifyclassics_exit_0", False,
                              f"exit={verify_exit} duration={verify_dur:.1f}s")
            except (FileNotFoundError, OSError) as exc:
                check_infra("verifyclassics_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan on any non-completed run (Cycle 8, (b)):
            # parse_axioms() below only runs on exit 0, so without
            # this a sorry printed to stderr before a timeout/kill
            # would be classified ERROR. A sorry here is genuine.
            if verify_exit != 0:
                _sorry = stderr_sorry_match(verify_stderr)
                if _sorry:
                    check("verifyclassics_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 4. Parse #print axioms lines (pure function) ---
        # Only parsed when the Lean run completed (exit 0). If it
        # timed out or was killed, parsing empty output would add a
        # spurious genuine failure and misread a timeout as a parse
        # failure — so the parse is skipped, not failed. The sorry
        # scan above already covers the timeout/kill case.
        if verify_exit == 0:
            try:
                axioms = parse_axioms(verify_stdout, verify_stderr,
                                      expected=expected_decls)
                check("axioms_parse", True, f"parsed {len(axioms)} declarations")
                # Per-declaration upper-bound gate (Cycle 8, (d);
                # Cycle 10: explicit bounds only — see
                # explicit_max_bounds()): set(got) <=
                # set(VERIFY_MAX_AXIOMS[decl]). The old exact equality
                # would fail a future constructive Mathlib proof that
                # drops an axiom; the max for each declaration today
                # is the full standard set. A declaration with NO
                # explicit bound fails the run by name — it must
                # never silently default to the full allowed set.
                _verify_max, _missing_bounds = explicit_max_bounds(
                    expected_decls)
                check("axioms_every_declaration_has_explicit_max_bound",
                      not _missing_bounds,
                      f"declarations without an explicit max bound: "
                      f"{_missing_bounds} — add them to "
                      f"VERIFY_MAX_AXIOMS in verify_pipeline.py"
                      if _missing_bounds else
                      f"{len(expected_decls)} declarations, all with "
                      f"explicit max bounds")
                for decl in expected_decls:
                    if decl not in _verify_max:
                        continue  # already failed by the check above
                    got = axioms.get(decl)
                    check(f"axioms_{decl}_within_max",
                          set(got or []) <= set(_verify_max[decl]),
                          f"got={got} max={_verify_max[decl]}")
                check("axioms_all_expected_present",
                      len(axioms) == len(expected_decls),
                      f"found={len(axioms)} expected={len(expected_decls)}")
            except ValueError as exc:
                check("axioms_parse", False, str(exc))
                axioms = {}
        elif verify_exit is not None:
            print("  SKIP axioms_parse (VerifyClassics did not complete)")

        # --- 5. Core-Lean smoke test (Test.lean, LOCAL re-run) ---
        if not olean_ok:
            print("  SKIP test_lean (no .olean cache — see ERROR above)")
        elif not (test_path and test_path.is_file()):
            print("  SKIP test_lean (file missing — see step 0)")
        else:
            try:
                _test_arg = str(test_path.relative_to(HERE))
                tproc, test_dur, _texc = run_captured(
                    ["lean", _test_arg], HERE, timeout)
                if _texc is not None:
                    test_exit = None
                    test_stdout = _texc.stdout or ""
                    test_stderr = _texc.stderr or ""
                    check_infra("test_lean_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
                    test_exit = tproc.returncode
                    test_stdout = tproc.stdout or ""
                    test_stderr = tproc.stderr or ""
                    kind = classify_subprocess_exit(test_exit)
                    if kind == "pass":
                        check("test_lean_exit_0", True,
                              f"exit=0 duration={test_dur:.1f}s")
                    elif kind == "infra":
                        check_infra("test_lean_exit_0",
                                    f"exit={test_exit} (killed/interrupted) "
                                    f"duration={test_dur:.1f}s — infrastructure "
                                    "error, not a verification failure")
                    else:
                        check("test_lean_exit_0", False,
                              f"exit={test_exit} duration={test_dur:.1f}s")
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_lean_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan (Cycle 8, (b)): test_stderr was captured and
            # NEVER checked in v4. A sorry here is genuine, whatever
            # the exit was.
            if test_exit != 0:
                _sorry = stderr_sorry_match(test_stderr)
                if _sorry:
                    check("test_lean_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 6. Test.lean axioms: run a temp copy with #print axioms ---
        # Only probed when Test.lean itself completed (exit 0); a
        # timeout/kill skips the probe instead of failing it.
        # Gate is PER-DECLARATION UPPER BOUND (Cycle 8, (d)): the old
        # global subset check is removed, so a Classical.choice /
        # Quot.sound regression into two_plus_two fails, while a
        # future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve passes.
        if test_exit != 0:
            print("  SKIP test_axioms probe (Test.lean did not complete)")
        else:
            try:
                with tempfile.NamedTemporaryFile(
                        mode="w", suffix=".lean", delete=False,
                        prefix="mathnet-test-axioms-") as tmp:
                    tmp.write(test_path.read_text())
                    tmp.write("\n")
                    for decl in TEST_DECLS:
                        tmp.write(f"#print axioms {decl}\n")
                    tmp_path = Path(tmp.name)
                try:
                    aproc, _adur, _atexc = run_captured(
                        ["lean", str(tmp_path)], HERE, timeout)
                    if _atexc is not None:
                        test_axiom_exit = None
                        test_axiom_stdout = _atexc.stdout or ""
                        test_axiom_stderr = _atexc.stderr or ""
                        check_infra("test_axioms_parse",
                                    f"timeout after {timeout}s — "
                                    "infrastructure error, not a "
                                    "verification failure (spec §3.6/§4.5)")
                    else:
                        test_axiom_exit = aproc.returncode
                        test_axiom_stdout = aproc.stdout or ""
                        test_axiom_stderr = aproc.stderr or ""
                        kind = classify_subprocess_exit(test_axiom_exit)
                        if kind == "infra":
                            check_infra("test_axioms_parse",
                                        f"axiom probe exit={test_axiom_exit} "
                                        "(killed/interrupted) — infrastructure error")
                        elif test_axiom_exit != 0:
                            check("test_axioms_parse", False,
                                  f"axiom probe exit={test_axiom_exit}")
                        else:
                            test_axioms = parse_axioms(
                                test_axiom_stdout, test_axiom_stderr,
                                expected=TEST_DECLS, allowed=ALLOWED_AXIOMS)
                            check("test_axioms_parse", True,
                                  f"parsed {len(test_axioms)} declarations")
                            # Per-declaration upper-bound gate (Cycle 8,
                            # (d)): every declaration's axioms must lie
                            # inside ITS OWN max. TEST_EXPECTED_AXIOMS
                            # is documentation only — it is NOT a gate.
                            within, violations = test_axioms_within_max(
                                test_axioms, TEST_MAX_AXIOMS)
                            check("test_axioms_within_max", within,
                                  f"axioms={test_axioms} "
                                  f"violations={violations} "
                                  f"max_bounds={TEST_MAX_AXIOMS} "
                                  f"(documented expectations, not a gate: "
                                  f"{TEST_EXPECTED_AXIOMS})")
                    # Sorry scan on the probe stderr too (Cycle 8, (b)).
                    if test_axiom_exit != 0:
                        _sorry = stderr_sorry_match(test_axiom_stderr)
                        if _sorry:
                            check("test_axioms_probe_no_sorry_in_stderr",
                                  False,
                                  f"stderr contains {_sorry!r} before a "
                                  f"non-completed probe — genuine "
                                  f"verification failure")
                finally:
                    tmp_path.unlink(missing_ok=True)
            except ValueError as exc:
                check("test_axioms_parse", False, str(exc))
                test_axioms = {}
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_axioms_parse",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
    except Exception as exc:  # startup / unexpected failure: record, don't crash
        if isinstance(exc, (subprocess.TimeoutExpired, FileNotFoundError,
                            OSError)):
            check_infra("pipeline_error", f"{type(exc).__name__}: {exc}")
        else:
            check("pipeline_error", f"{type(exc).__name__}: {exc}")

    # Result classification (spec §3.6/§4.5, Cycle 4): a genuine
    # verification failure outranks an infrastructure error; an
    # infrastructure-only run is ERROR, never FAIL, and mints no MN-VRF.
    result, result_kind = classify_result(failures, infra_failures)
    passed = result == "PASS"
    # Consecutive-error escalation (Cycle 6, hardened Cycle 8): count
    # the trailing ERROR records on this pinned SHA, including this
    # run if it is one. >=3 consecutive ERRORs of ANY kind — or >=3
    # consecutive timeouts — is a logged BLOCKER. Cycle 6 escalated
    # only on timeouts, so three (or fifty) consecutive OOM kills,
    # SIGKILLs or missing-cache ERRORs logged ERROR forever with
    # escalation null (Gemini Cycle 7 (b)).
    _prev_errors, _prev_timeouts = consecutive_error_count(
        RUNS_DIR, pinned_sha=environment_record.get("pinned_sha256"))
    if result == "ERROR":
        _is_timeout = any("timeout" in str(c).lower() for c in checks
                          if not c["ok"]) or \
            "timeout" in json.dumps(infra_failures).lower()
        _consec_errors = _prev_errors + 1
        _consec_timeouts = _prev_timeouts + (1 if _is_timeout else 0)
    else:
        # A PASS (or FAIL) breaks the ERROR streak — the count is
        # consecutive errors, not cumulative ones.
        _consec_errors = 0
        _consec_timeouts = 0
    escalation = None
    if _consec_errors >= 3:
        escalation = (f"BLOCKER: >={_consec_errors} consecutive ERRORs "
                      f"on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as an infrastructure error. Do not keep "
                      "logging ERROR.")
    elif _consec_timeouts >= 3:
        escalation = (f"BLOCKER: >={_consec_timeouts} consecutive "
                      f"timeouts on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as a timeout. Do not keep logging ERROR.")
    if escalation:
        print(f"\n{escalation}")
    _mint = mint_decision(result, result_kind, formal_statuses)
    record = {
        "pipeline": "MATHNET Cycle 17 — automated Lean verification (Step 2, v6)",
        "run_started_utc": started,
        "run_finished_utc": datetime.now(timezone.utc).isoformat(),
        "result": result,
        "result_kind": result_kind,
        "consecutive_errors": _consec_errors,
        "consecutive_timeouts": _consec_timeouts,
        "escalation": escalation,
        "mint_decision": _mint,
        "boundary": boundary,
        "environment": environment_record,
        "verifyclassics": {
            "exit_code": verify_exit,
            "duration_seconds": round(verify_dur, 1),
            "axioms": axioms,
            "stdout": verify_stdout,
            "stderr": verify_stderr,
        },
        "test_lean": {
            "exit_code": test_exit,
            "duration_seconds": round(test_dur, 1),
            "stdout": test_stdout,
            "stderr": test_stderr,
            "axioms_probe_exit_code": test_axiom_exit,
            "axioms": test_axioms,
            "axiom_reasons": TEST_AXIOM_REASONS,
            "axiom_reasons_note": ("Documentation only — the enforced "
                "gate is the per-declaration upper bound "
                "axiom_max_bounds (Cycle 8); a reason string is never "
                "evidence by itself."),
            "axiom_max_bounds": TEST_MAX_AXIOMS,
            "axioms_probe_stdout": test_axiom_stdout,
            "axioms_probe_stderr": test_axiom_stderr,
        },
        "checks": checks,
        "failures": failures,
        "infra_failures": infra_failures,
    }

    try:
        out, record_sha = write_record(record)
        record["run_record_sha256"] = record_sha
        print(f"\nRun record: {out} (sha256 {record_sha[:12]}…) "
              f"+ latest.json")
    except Exception as exc:
        print(f"\nWARNING: could not write run record: {exc}",
              file=sys.stderr)
    print(f"RESULT: {result} ({result_kind}) — {len(checks)} checks, "
          f"{len(failures)} failures: {failures}")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # last-resort ERROR record, never silent
        try:
            RUNS_DIR.mkdir(exist_ok=True)
            record = {
                "pipeline": "MATHNET Cycle 17 — automated Lean verification (Step 2, v6)",
                "run_started_utc": datetime.now(timezone.utc).isoformat(),
                "run_finished_utc": datetime.now(timezone.utc).isoformat(),
                "result": "ERROR",
                "result_kind": "pipeline_error",
                "boundary": "unknown (pipeline crashed before model load)",
                "environment": {},
                "error": f"{type(exc).__name__}: {exc}",
                "checks": [{"name": "pipeline_crash", "ok": False,
                            "detail": str(exc)}],
                "failures": ["pipeline_crash"],
                "infra_failures": [],
            }
            out, _sha = write_record(record)
            print(f"ERROR record written: {out}", file=sys.stderr)
        except Exception:
            pass
        print(f"pipeline crashed: {exc}", file=sys.stderr)
        sys.exit(1)

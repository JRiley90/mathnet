#!/usr/bin/env python3
"""Unit tests for MATHNET verify_pipeline.py (Cycles 4–10, Gemini challenges).

Pure-function tests only — no Lean invocation, no file writes outside
the pipeline's own helpers. Run: python3 test_verify_pipeline.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_pipeline as vp  # noqa: E402
from verify_pipeline import (  # noqa: E402
    ALLOWED_AXIOMS,
    EXPECTED_DECLS,
    TEST_AXIOM_REASONS,
    TEST_DECLS,
    TEST_EXPECTED_AXIOMS,
    TEST_MAX_AXIOMS,
    VERIFY_MAX_AXIOMS,
    boundary_from_model,
    classify_result,
    classify_subprocess_exit,
    consecutive_error_count,
    explicit_max_bounds,
    mint_decision,
    parse_axioms,
    run_captured,
    stderr_sorry_match,
    strip_comments,
    test_axioms_within_max,
    unique_run_path,
    write_record,
)


def full_output(axiom_map):
    """Build a #print axioms stdout from {decl: [axioms] or None}.

    None means the zero-axiom form ('does not depend on any axioms').
    """
    lines = []
    for decl in EXPECTED_DECLS:
        ax = axiom_map.get(decl, ["propext", "Classical.choice", "Quot.sound"])
        if ax is None:
            lines.append(f"'{decl}' does not depend on any axioms")
        else:
            lines.append(f"'{decl}' depends on axioms: [{', '.join(ax)}]")
    return "\n".join(lines) + "\n"


class TestParseAxioms(unittest.TestCase):
    def test_wrapped_output(self):
        # Long lines wrap mid-list in Lean 4.36.0 output.
        out = (
            "'Nat.infinite_setOfPred_prime' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'irrational_sqrt_two' depends on axioms: [propext, Classical.choice,\n"
            "Quot.sound]\n"
            "'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' "
            "depends on axioms: [propext,\nClassical.choice, Quot.sound]\n"
            "'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Nat.primeFactorsList_unique' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice,\n"
            "Quot.sound]\n"
            "'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n"
            "'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            # Cycle 17: fixture values for the two Wave 1 completion
            # declarations (full standard set — parser-fixture values
            # only; the ACTUAL axioms are whatever the live type-check
            # reports, and the production gate is the <= rule, so any
            # subset passes).
            "'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            # Cycle 19: fixture values for the three Wave 2 Batch 1
            # declarations (same parser-fixture convention as the
            # Cycle 17 lines above; Function.cantor_surjective
            # genuinely depends on no axioms — the zero-axiom form
            # is exercised here too).
            "'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Function.cantor_surjective' does not depend on any axioms\n"
            # Cycle 20: fixture values for the three Wave 2 Batch 2
            # declarations — these are the axiom sets actually
            # observed in the Cycle 20 direct type-check of
            # VerifyClassics.lean (6 Dec 2026, exit 0), matching
            # the tightened VERIFY_MAX_AXIOMS bounds.
            "'Real.not_summable_one_div_natCast' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'intermediate_value_Icc' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            # Cycle 21: fixture values for the six Wave 3
            # declarations — the axiom sets actually observed in
            # the Cycle 21 direct type-check of
            # VerifyClassics.lean (6 Dec 2026, exit 0), matching
            # the explicit VERIFY_MAX_AXIOMS bounds.
            "'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: "
            "[propext,\nClassical.choice, Quot.sound]\n"
            "'ZMod.chineseRemainder' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            "'Nat.ModEq.pow_totient' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'num_dvd_of_is_root' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            "'den_dvd_of_is_root' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            "'abs_real_inner_le_norm' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            # Cycle 22: fixture values for the seven Path B/C
            # declarations — the axiom sets actually observed
            # in the Cycle 22 direct type-check of
            # VerifyClassics.lean (6 Dec 2026, exit 0),
            # matching the explicit VERIFY_MAX_AXIOMS bounds.
            # Nat.find_min' exercises the primed-name parse:
            # Lean prints it as 'Nat.find_min''.
            "'Nat.find_spec' does not depend on any axioms\n"
            "'Nat.find_min'' does not depend on any axioms\n"
            "'Nat.div_add_mod' depends on axioms: [propext]\n"
            "'Nat.mod_lt' does not depend on any axioms\n"
            "'Real.exists_isLUB' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'exists_nat_gt' depends on axioms: [propext, "
            "Classical.choice, Quot.sound]\n"
            "'tendsto_subseq_of_bounded' depends on axioms: "
            "[propext,\nClassical.choice, Quot.sound]\n"
            # Cycle 23: fixture values for the ten Wave 4
            # declarations — the axiom sets observed in
            # the Cycle 23 direct type-check (6 Dec 2026,
            # exit 0; cycle23-work/coordinator/
            # direct-lean-run23.txt): all ten depend on
            # exactly the full standard set, matching the
            # explicit VERIFY_MAX_AXIOMS bounds
            # (parser-fixture convention as above; the
            # production gate is the <= rule).
            "'Nat.Prime.irrational_sqrt' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'irrational_sqrt_natCast_iff' depends on "
            "axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'exists_hasDerivAt_eq_zero' depends on axioms: "
            "[propext,\nClassical.choice, Quot.sound]\n"
            "'exists_deriv_eq_zero' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'exists_hasDerivAt_eq_slope' depends on axioms: "
            "[propext,\nClassical.choice, Quot.sound]\n"
            "'exists_deriv_eq_slope' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'tendsto_of_tendsto_of_tendsto_of_le_of_le' "
            "depends on axioms: [propext,\nClassical.choice, "
            "Quot.sound]\n"
            "'tendsto_of_tendsto_of_tendsto_of_le_of_le'' "
            "depends on axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'IsCompact.exists_isMaxOn' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'IsCompact.exists_isMinOn' depends on axioms: "
            "[propext,\nClassical.choice, Quot.sound]\n"
            # Cycle 24 Increment 3 (Batch A): ten more
            # declarations, standard axioms only.
            "'Continuous.deriv_integral' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'intervalIntegral.integral_deriv_eq_sub' "
            "depends on axioms: [propext,\nClassical.choice, "
            "Quot.sound]\n"
            "'riemannZeta_eulerProduct_hasProd' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'hasSum_zeta_two' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Nat.Primes.not_summable_one_div' depends on "
            "axioms: [propext,\nClassical.choice, Quot.sound]\n"
            "'Chebyshev.theta_le_log4_mul_x' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Chebyshev.psi_le' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Chebyshev.psi_le_const_mul_self' depends on "
            "axioms: [propext,\nClassical.choice, Quot.sound]\n"
            "'Chebyshev.psi_ge' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Nat.exists_prime_lt_and_le_two_mul' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            # Cycle 24 Increment 4 (PNT + Dirichlet): five
            # more declarations, standard axioms only.
            "'Nat.isEquivalent_primeCounting' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Chebyshev.isEquivalent_theta_id' depends on "
            "axioms: [propext,\nClassical.choice, "
            "Quot.sound]\n"
            "'Chebyshev.isEquivalent_psi_id' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Nat.forall_exists_prime_gt_and_modEq' depends "
            "on axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'Nat.isEquivalent_card_prime_modEq' depends on "
            "axioms: [propext,\nClassical.choice, "
            "Quot.sound]\n"
            # v33 batch: thirteen more declarations.
            "'ContractingWith.eq_or_edist_eq_top_of_fixedPoints' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'ContractingWith.exists_fixedPoint' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'ContractingWith.fixedPoint_unique'' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'IsCompact.uniformContinuousOn_of_continuous' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Nat.Prime.sq_add_sq' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Nat.eq_sq_add_sq_iff' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Nat.sum_four_squares' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Real.tendsto_one_add_div_pow_exp' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'fermatLastTheoremFour' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'legendreSym.quadratic_reciprocity' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'not_fermat_42' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'taylor_mean_remainder_lagrange' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'taylor_mean_remainder_lagrange_iteratedDeriv' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Subgroup.card_subgroup_dvd_card' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Complex.exists_root' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Matrix.aeval_self_charpoly' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'LinearMap.finrank_range_add_finrank_ker' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'Function.Embedding.antisymm' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
            "'one_add_mul_le_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ZMod.euler_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ConvexOn.map_sum_le' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Real.inner_le_Lp_mul_Lq' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Real.Lp_add_le' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Orthonormal.sum_inner_products_le' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Matrix.IsHermitian.spectral_theorem' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Finset.all_card_le_biUnion_card_iff_exists_injective' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Finset.inclusion_exclusion_card_biUnion' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'SimpleGraph.sum_degrees_eq_twice_card_edges' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Real.young_inequality_of_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'EuclideanGeometry.law_cos' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Polynomial.IsPrimitive.mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Matrix.det_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Complex.cos_add_sin_mul_I_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ProbabilityTheory.cond_eq_inv_mul_cond_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'MeasureTheory.mul_meas_ge_le_integral_of_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ProbabilityTheory.meas_ge_le_variance_div_sq' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Differentiable.apply_eq_apply_of_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Polynomial.irreducible_of_eisenstein_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Polynomial.coeff_eq_esymm_roots_of_card' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'MulAction.card_orbit_mul_card_stabilizer_eq_card_group' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Sylow.exists_subgroup_card_pow_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Finset.sum_range_by_parts' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            # v45 Core 12: twelve more declarations, axiom sets
            # observed in the v45 verify-pipeline run (25 Dec 2026,
            # PASS 133 checks): all twelve depend on exactly the
            # full standard set, matching VERIFY_MAX_AXIOMS bounds.
            "'ComputablePred.halting_problem' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'isSolvable_gal_of_irreducible' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'IsGalois.intermediateFieldEquivSubgroup' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ProbabilityTheory.strong_law_ae' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'exists_extension_norm_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'isCompact_univ_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'DifferentiableOn.analyticOnNhd' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Stirling.factorial_isEquivalent_stirling' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'irrational_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
        )
        result = parse_axioms(out)
        self.assertEqual(set(result), set(EXPECTED_DECLS))
        for decl in EXPECTED_DECLS:
            # Cycle 15: subset, not equality — a declaration may use
            # FEWER axioms than the allowed set (Int.gcd_eq_gcd_ab
            # genuinely depends only on [propext, Quot.sound], verified
            # by the live type-check). The production gate is the same
            # <= rule (test_axioms_within_max); an exact-equality
            # assertion would fail every honest declaration that does
            # not use all three axioms.
            self.assertTrue(set(result[decl]) <= set(ALLOWED_AXIOMS),
                            f"{decl}: {result[decl]} not within allowed")

    def test_reordered_axiom_lists(self):
        out = full_output({
            decl: ["Quot.sound", "propext", "Classical.choice"]
            for decl in EXPECTED_DECLS
        })
        result = parse_axioms(out)
        for decl in EXPECTED_DECLS:
            # Order-independent: the set is what matters.
            self.assertEqual(set(result[decl]), set(ALLOWED_AXIOMS))

    def test_zero_axiom_form(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["Finset.sum_range_id"] = None
        result = parse_axioms(full_output(ax_map))
        self.assertEqual(result["Finset.sum_range_id"], [])
        self.assertEqual(set(result["Finset.sum_range_id"]),
                         set())

    def test_sorry_ax_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = ["propext", "sorryAx"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_custom_axiom_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = [
            "propext", "Classical.choice", "Quot.sound", "MyCustomAxiom"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_of_reduce_bool_and_trust_compiler_rejected(self):
        for bad in ("Lean.ofReduceBool", "Lean.trustCompiler"):
            ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                      for decl in EXPECTED_DECLS}
            ax_map["Nat.infinite_setOfPred_prime"] = ["propext", bad]
            with self.assertRaises(ValueError, msg=bad):
                parse_axioms(full_output(ax_map))

    def test_duplicate_declaration_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_duplicate_across_forms_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' does not depend on any axioms\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_extra_declaration_rejected(self):
        out = full_output({}) + (
            "'SomeOther.theorem' depends on axioms: [propext]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_missing_declaration_rejected(self):
        lines = full_output({}).splitlines()[:-1]
        with self.assertRaises(ValueError):
            parse_axioms("\n".join(lines) + "\n")

    def test_stderr_sorry_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="warning: declaration uses 'sorry'\n")

    def test_stderr_error_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="error: unknown identifier 'foo'\n")

    def test_empty_stdout_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms("")

    def test_test_lean_expected_axioms(self):
        # Ground truth, verified live 5 Dec 2026: `decide` makes
        # three_dvd_twelve depend on [propext]; the other three
        # depend on no axioms. Cycle 2 first assumed all four were
        # axiom-free; the parser caught that error.
        out = (
            "'two_plus_two' does not depend on any axioms\n"
            "'three_dvd_twelve' depends on axioms: [propext]\n"
            "'add_comm_example' does not depend on any axioms\n"
            "'sum_first_three' does not depend on any axioms\n"
        )
        result = parse_axioms(out, expected=TEST_DECLS,
                              allowed=ALLOWED_AXIOMS)
        for decl, expected in TEST_EXPECTED_AXIOMS.items():
            self.assertEqual(set(result[decl]), set(expected))


class TestStripComments(unittest.TestCase):
    def test_line_comment_with_sorry_removed(self):
        src = "theorem foo : True := trivial -- sorry here\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_block_comment_with_sorry_removed(self):
        src = "/- sorryAx inside a block comment -/\ntheorem foo : True := trivial\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_nested_block_comments(self):
        src = ("/- outer /- inner sorry -/ still comment -/\n"
               "theorem foo : True := trivial\n")
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_dashes_inside_string_preserved(self):
        src = 'def s := "a -- b /- c -/"\ntheorem foo : True := trivial\n'
        stripped = strip_comments(src)
        self.assertIn('"a -- b /- c -/"', stripped)

    def test_block_comment_markers_inside_string_preserved(self):
        src = 'def s := "/- not a comment -/"\n'
        self.assertIn('"/- not a comment -/"', strip_comments(src))

    def test_line_numbers_preserved(self):
        src = "line one\n-- comment\nline three\n"
        stripped = strip_comments(src)
        self.assertEqual(stripped.count("\n"), src.count("\n"))


class TestBoundaryAndPaths(unittest.TestCase):
    def test_boundary_from_model_verbatim(self):
        env = {"verification_boundary": "Model boundary text.",
               "lean_toolchain": "4.36.0", "mathlib_version": "v4.36.0"}
        self.assertEqual(boundary_from_model(env), "Model boundary text.")

    def test_boundary_derived_without_hardcoded_version(self):
        env = {"lean_toolchain": "9.99.9", "mathlib_version": "v9.99.9"}
        boundary = boundary_from_model(env)
        self.assertIn("9.99.9", boundary)
        self.assertNotIn("4.36.0", boundary)

    def test_unique_run_paths_do_not_collide(self):
        first = unique_run_path()
        second = unique_run_path()
        self.assertNotEqual(first, second)


class TestClassifyResult(unittest.TestCase):
    def test_no_failures_is_pass(self):
        self.assertEqual(classify_result([], []), ("PASS", "pass"))

    def test_genuine_failure_is_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"], []),
            ("FAIL", "verification_failure"))

    def test_infra_only_is_error_not_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("ERROR", "infrastructure_error"))

    def test_genuine_failure_outranks_infra_error(self):
        # A run that both timed out and failed a check is FAIL, not ERROR.
        self.assertEqual(
            classify_result(["test_lean_exit_0", "axioms_parse"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sorry_is_never_downgraded_to_error(self):
        # FAIL precedence (Cycle 6, B): a sorry present alongside a
        # timeout is still FAIL — a sorry must never be downgraded
        # to ERROR by the infrastructure split.
        self.assertEqual(
            classify_result(["no_sorry_in_test_file",
                             "verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sha_mismatch_is_never_downgraded_to_error(self):
        self.assertEqual(
            classify_result(["verify_file_sha256_matches_model",
                             "test_lean_exit_0"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_pipeline_error_only_is_error(self):
        self.assertEqual(
            classify_result(["pipeline_error"], []),
            ("ERROR", "pipeline_error"))

    def test_axiom_reasons_cover_every_test_decl(self):
        self.assertEqual(set(TEST_AXIOM_REASONS), set(TEST_DECLS))
        for decl, reason in TEST_AXIOM_REASONS.items():
            self.assertTrue(reason.strip(), decl)


class TestClassifySubprocessExit(unittest.TestCase):
    """Cycle 6 (B): negative codes and 137/143 are infra, not FAIL."""

    def test_exit_0_is_pass(self):
        self.assertEqual(classify_subprocess_exit(0), "pass")

    def test_exit_1_is_genuine(self):
        self.assertEqual(classify_subprocess_exit(1), "genuine")

    def test_negative_return_code_is_infra(self):
        # subprocess returns -N when the child dies by signal N.
        self.assertEqual(classify_subprocess_exit(-9), "infra")
        self.assertEqual(classify_subprocess_exit(-15), "infra")

    def test_137_and_143_are_infra(self):
        # 137 = OOM-kill (128+9), 143 = SIGTERM under a supervisor.
        self.assertEqual(classify_subprocess_exit(137), "infra")
        self.assertEqual(classify_subprocess_exit(143), "infra")

    def test_timeout_is_infra(self):
        self.assertEqual(classify_subprocess_exit(1, timed_out=True),
                         "infra")

    def test_none_exit_is_infra(self):
        self.assertEqual(classify_subprocess_exit(None), "infra")


class TestPerDeclMaxAxiomGate(unittest.TestCase):
    """Cycle 8 (d): the Test.lean gate is a per-declaration upper
    bound, not a global subset and not an exact match."""

    def test_current_map_passes_max_gate(self):
        ok, violations = test_axioms_within_max(TEST_EXPECTED_AXIOMS,
                                                TEST_MAX_AXIOMS)
        self.assertTrue(ok)
        self.assertEqual(violations, {})

    def test_future_propext_free_map_passes(self):
        # A future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve must PASS, not fail.
        future = dict(TEST_EXPECTED_AXIOMS)
        future["three_dvd_twelve"] = []
        ok, _ = test_axioms_within_max(future, TEST_MAX_AXIOMS)
        self.assertTrue(ok)

    def test_forbidden_axiom_fails_max_gate(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["three_dvd_twelve"] = ["propext", "sorryAx"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations, {"three_dvd_twelve": ["sorryAx"]})

    def test_classical_axiom_regression_into_rfl_decl_fails(self):
        # The Cycle 6 global subset gate let this pass silently:
        # Classical.choice creeping into two_plus_two (rfl).
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["two_plus_two"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"two_plus_two": ["Classical.choice"]})

    def test_quot_sound_regression_into_add_comm_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["add_comm_example"] = ["Quot.sound"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_propext_regression_into_sum_first_three_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["sum_first_three"] = ["propext"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_exact_match_is_not_a_gate(self):
        # Deliberately: the pipeline no longer contains a
        # test_axioms_match_expected CHECK call (the name still
        # appears once in the module docstring, explaining its
        # removal — that is documentation, not a gate).
        src = Path(vp.__file__).read_text()
        self.assertNotIn('check("test_axioms_match_expected"', src)
        self.assertNotIn("test_axioms_match_expected\", match", src)

    def test_empty_axiom_map_fails_max_gate(self):
        # Cycle 10, Gemini Cycle 9 (d): the old gate iterated over
        # an empty dict and returned (True, {}) — a vacuous pass.
        ok, violations = test_axioms_within_max({}, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertIn("__empty__", violations)

    def test_empty_max_map_with_axioms_fails(self):
        # A declaration with axioms and no max bound at all fails.
        ok, violations = test_axioms_within_max(
            {"two_plus_two": ["propext"]}, {})
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"two_plus_two": ["propext"]})

    def test_unknown_declaration_has_no_silent_default_max(self):
        # Cycle 10, Gemini Cycle 9 (d): a declaration with no
        # explicit entry in VERIFY_MAX_AXIOMS must be reported
        # missing — never silently given the full allowed set.
        max_map, missing = explicit_max_bounds(
            ["Nat.infinite_setOfPred_prime", "Some.New.Decl"])
        self.assertEqual(missing, ["Some.New.Decl"])
        self.assertNotIn("Some.New.Decl", max_map)
        # Cycle 20: VERIFY_MAX_AXIOMS is an explicit tight-bound
        # table (observed axiom sets), so the bound is compared
        # as a set, not against the old derived sorted list.
        self.assertEqual(
            set(max_map["Nat.infinite_setOfPred_prime"]),
            set(ALLOWED_AXIOMS))

    def test_known_declarations_all_have_explicit_bounds(self):
        max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
        self.assertEqual(missing, [])
        self.assertEqual(set(max_map), set(EXPECTED_DECLS))

    def test_cycle20_tight_bounds_match_observed_axioms(self):
        # Cycle 20 tightening (Gemini Cycle 19 verdict hardening
        # item (iv)): every bound equals the axiom set observed
        # in the Cycle 20 direct type-check (6 Dec 2026, exit 0).
        # The two declarations below the full standard set are
        # the load-bearing cases.
        # Cycle 24 Inc 4: 55 declarations (50 + PNT/Dirichlet's
        # 5); derived from the bounds map so the count cannot
        # go stale silently.
        self.assertEqual(len(EXPECTED_DECLS),
                         len(VERIFY_MAX_AXIOMS))
        self.assertEqual(len(EXPECTED_DECLS), 116)  # v45 Core12
        for decl in ("Nat.isEquivalent_primeCounting",
                     "Chebyshev.isEquivalent_theta_id",
                     "Chebyshev.isEquivalent_psi_id",
                     "Nat.forall_exists_prime_gt_and_modEq",
                     "Nat.isEquivalent_card_prime_modEq"):
            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
                             set(ALLOWED_AXIOMS))
        self.assertEqual(
            VERIFY_MAX_AXIOMS["Function.cantor_surjective"], [])
        self.assertEqual(
            set(VERIFY_MAX_AXIOMS["Int.gcd_eq_gcd_ab"]),
            {"propext", "Quot.sound"})
        for decl in ("Real.not_summable_one_div_natCast",
                     "Real.geom_mean_le_arith_mean2_weighted",
                     "intermediate_value_Icc"):
            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
                             set(ALLOWED_AXIOMS))
        # The observed axiom map itself passes the tightened gate.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")

    def test_classical_choice_in_cantor_fails_tightened_gate(self):
        # Injecting Classical.choice into Cantor's (empty) axiom
        # set must FAIL — under the old derived full-allowed-set
        # bounds this regression passed silently.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Function.cantor_surjective"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(
            violations,
            {"Function.cantor_surjective": ["Classical.choice"]})

    def test_classical_choice_in_bezout_fails_tightened_gate(self):
        # Bézout (Int.gcd_eq_gcd_ab) was observed at
        # [propext, Quot.sound]; gaining Classical.choice must
        # FAIL the tightened gate.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Int.gcd_eq_gcd_ab"] = [
            "propext", "Classical.choice", "Quot.sound"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(
            violations,
            {"Int.gcd_eq_gcd_ab": ["Classical.choice"]})

    def test_cycle21_wave3_bounds_match_observed_axioms(self):
        # Cycle 21 (Wave 3): the six new declarations carry
        # explicit bounds equal to the axiom sets observed in
        # the Cycle 21 direct type-check (6 Dec 2026, exit 0;
        # cycle21-work/ws-b/direct-lean-run.txt) — the full
        # standard set for all six.
        wave3 = ("Nat.prime_iff_fac_equiv_neg_one",
                 "ZMod.chineseRemainder",
                 "Nat.ModEq.pow_totient",
                 "num_dvd_of_is_root",
                 "den_dvd_of_is_root",
                 "abs_real_inner_le_norm")
        for decl in wave3:
            self.assertIn(decl, EXPECTED_DECLS)
            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
                             set(ALLOWED_AXIOMS),
                             f"{decl}: bound != observed full set")
        # The observed map (bounds themselves) passes the gate.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")

    def test_wave3_axiom_creep_fails_tightened_gate(self):
        # Creep control for a Wave 3 bound: because the bound is
        # the full standard set, creep means an axiom OUTSIDE
        # the allowed set — parse_axioms rejects it before the
        # gate (sorryAx / custom axioms), and the gate itself
        # rejects any set not within the bound. Both layers are
        # exercised: (1) a Wave 3 declaration reporting sorryAx
        # must fail parsing; (2) a Wave 3 declaration whose
        # bound entry is removed must be reported missing by
        # explicit_max_bounds (no silent full-set default).
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["abs_real_inner_le_norm"] = ["propext", "sorryAx"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))
        saved = VERIFY_MAX_AXIOMS.pop("ZMod.chineseRemainder")
        try:
            max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
            self.assertEqual(missing, ["ZMod.chineseRemainder"])
            self.assertNotIn("ZMod.chineseRemainder", max_map)
        finally:
            VERIFY_MAX_AXIOMS["ZMod.chineseRemainder"] = saved

    def test_cycle22_bounds_match_observed_axioms(self):
        # Cycle 22 (Path B & Path C): the seven new
        # declarations carry explicit bounds equal to the
        # axiom sets observed in the Cycle 22 direct
        # type-check (6 Dec 2026, exit 0;
        # cycle22-work/ws-b/direct-lean-run.txt).
        cycle22 = ("Nat.find_spec", "Nat.find_min'",
                   "Nat.div_add_mod", "Nat.mod_lt",
                   "Real.exists_isLUB", "exists_nat_gt",
                   "tendsto_subseq_of_bounded")
        for decl in cycle22:
            self.assertIn(decl, EXPECTED_DECLS)
        # Zero-axiom declarations: well-ordering (both
        # halves) and the core remainder bound.
        for decl in ("Nat.find_spec", "Nat.find_min'",
                     "Nat.mod_lt"):
            self.assertEqual(VERIFY_MAX_AXIOMS[decl], [],
                             f"{decl}: bound != observed []")
        self.assertEqual(VERIFY_MAX_AXIOMS["Nat.div_add_mod"],
                         ["propext"])
        for decl in ("Real.exists_isLUB", "exists_nat_gt",
                     "tendsto_subseq_of_bounded"):
            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
                             set(ALLOWED_AXIOMS),
                             f"{decl}: bound != observed full set")
        # The observed map (bounds themselves) passes the gate.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")

    def test_classical_choice_in_find_spec_fails_tightened_gate(self):
        # Nat.find_spec was observed with NO axioms;
        # Classical.choice creep must FAIL — under a derived
        # full-allowed-set bound this regression would pass
        # silently.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Nat.find_spec"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(
            violations,
            {"Nat.find_spec": ["Classical.choice"]})

    def test_classical_choice_in_mod_lt_fails_tightened_gate(self):
        # Nat.mod_lt (Lean core) was observed with NO axioms;
        # Classical.choice creep must FAIL.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Nat.mod_lt"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(
            violations,
            {"Nat.mod_lt": ["Classical.choice"]})

    def test_axiom_creep_into_find_min_and_div_add_mod_fails(self):
        # Nat.find_min' bound is [] (any axiom is creep);
        # Nat.div_add_mod bound is [propext] (Classical.choice
        # or Quot.sound creep fails, propext itself passes).
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Nat.find_min'"] = ["propext"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"Nat.find_min'": ["propext"]})
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Nat.div_add_mod"] = [
            "propext", "Classical.choice"]
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(
            violations,
            {"Nat.div_add_mod": ["Classical.choice"]})

    def test_primed_declaration_name_parses(self):
        # Cycle 22 parse fix: Lean prints the primed name as
        # 'Nat.find_min'' — the parser must recover the exact
        # declaration name Nat.find_min' (the old [^']+
        # pattern silently dropped it, reported missing).
        ax_map = {decl: list(VERIFY_MAX_AXIOMS[decl])
                  for decl in EXPECTED_DECLS}
        out = full_output(
            {d: (ax if ax else None) for d, ax in ax_map.items()})
        self.assertIn("'Nat.find_min'' does not depend", out)
        result = parse_axioms(out)
        self.assertEqual(set(result), set(EXPECTED_DECLS))
        self.assertEqual(result["Nat.find_min'"], [])
        self.assertEqual(result["Nat.find_spec"], [])
        self.assertEqual(result["Nat.mod_lt"], [])
        self.assertEqual(result["Nat.div_add_mod"], ["propext"])

    def test_cycle22_missing_bound_is_reported_not_defaulted(self):
        # Removing a Cycle 22 bound entry must surface the
        # declaration as missing — never a silent full-set
        # default (mirrors the Wave 3 control).
        saved = VERIFY_MAX_AXIOMS.pop("Nat.find_spec")
        try:
            max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
            self.assertEqual(missing, ["Nat.find_spec"])
            self.assertNotIn("Nat.find_spec", max_map)
        finally:
            VERIFY_MAX_AXIOMS["Nat.find_spec"] = saved

    def test_cycle23_bounds_match_observed_axioms(self):
        # Cycle 23 (Wave 4 analysis): the ten new
        # declarations carry explicit bounds equal to the
        # axiom sets observed in the Cycle 23 direct
        # type-check (6 Dec 2026, exit 0;
        # cycle23-work/coordinator/direct-lean-run23.txt):
        # all ten observed at exactly the full standard
        # set [propext, Classical.choice, Quot.sound], so
        # no sub-full-set creep test is needed (the
        # sorryAx/missing-bound control below covers the
        # full-set creep case).
        cycle23 = ("Nat.Prime.irrational_sqrt",
                   "irrational_sqrt_natCast_iff",
                   "exists_hasDerivAt_eq_zero",
                   "exists_deriv_eq_zero",
                   "exists_hasDerivAt_eq_slope",
                   "exists_deriv_eq_slope",
                   "tendsto_of_tendsto_of_tendsto_of_le_of_le",
                   "tendsto_of_tendsto_of_tendsto_of_le_of_le'",
                   "IsCompact.exists_isMaxOn",
                   "IsCompact.exists_isMinOn")
        for decl in cycle23:
            self.assertIn(decl, EXPECTED_DECLS)
            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
                             set(ALLOWED_AXIOMS),
                             f"{decl}: bound != observed full set")
        # The observed map (bounds themselves) passes the gate.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        ok, violations = test_axioms_within_max(
            observed, VERIFY_MAX_AXIOMS)
        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")

    def test_cycle23_axiom_creep_fails_tightened_gate(self):
        # Creep control for a Cycle 23 bound: because the
        # bound is the full standard set, creep means an
        # axiom OUTSIDE the allowed set — parse_axioms
        # rejects it before the gate (sorryAx / custom
        # axioms), and a removed bound entry must be
        # reported missing by explicit_max_bounds (no
        # silent full-set default). Mirrors the Wave 3
        # control. If any Cycle 23 declaration is observed
        # below the full set, add a Classical.choice
        # creep test for it here.
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["exists_hasDerivAt_eq_zero"] = ["propext", "sorryAx"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))
        saved = VERIFY_MAX_AXIOMS.pop(
            "tendsto_of_tendsto_of_tendsto_of_le_of_le")
        try:
            max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
            self.assertEqual(
                missing,
                ["tendsto_of_tendsto_of_tendsto_of_le_of_le"])
            self.assertNotIn(
                "tendsto_of_tendsto_of_tendsto_of_le_of_le",
                max_map)
        finally:
            VERIFY_MAX_AXIOMS[
                "tendsto_of_tendsto_of_tendsto_of_le_of_le"] = saved

    def test_dropping_an_axiom_still_passes_tightened_gate(self):
        # The gate is <=, not equality: a future constructive
        # proof that drops an axiom still passes.
        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
                    for decl in EXPECTED_DECLS}
        observed["Int.gcd_eq_gcd_ab"] = ["propext"]
        ok, _ = test_axioms_within_max(observed, VERIFY_MAX_AXIOMS)
        self.assertTrue(ok)

    def test_no_silent_default_max_in_step_4(self):
        # The old VERIFY_MAX_AXIOMS.get(d, sorted(ALLOWED_AXIOMS))
        # default must not appear in the pipeline CODE (mirrors the
        # Cycle 8 test_global_subset_gate_is_gone). The module
        # docstring legitimately names it once as removed, so the
        # docstring is excluded from the check.
        src = Path(vp.__file__).read_text()
        body = src.split('"""', 2)[-1]
        self.assertNotIn("VERIFY_MAX_AXIOMS.get(", body)

    def test_global_subset_gate_is_gone(self):
        # The Cycle 6 function must not exist any more, and must not
        # be called anywhere outside the module docstring (which
        # legitimately names it once, as removed).
        self.assertFalse(hasattr(vp, "test_axioms_within_allowed"))
        src = Path(vp.__file__).read_text()
        doc_end = src.index('"""', src.index('"""') + 3) + 3
        self.assertNotIn("test_axioms_within_allowed", src[doc_end:])


class TestStderrSorryScan(unittest.TestCase):
    """Cycle 8 (b): a sorry that only appears in stderr must be
    caught even when the Lean run did not complete."""

    def test_sorry_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("error: declaration uses 'sorry'\n"),
            "sorry")

    def test_sorry_ax_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("depends on sorryAx\n"), "sorryAx")

    def test_clean_stderr_is_none(self):
        self.assertIsNone(stderr_sorry_match("exit 0\n"))
        self.assertIsNone(stderr_sorry_match(""))
        self.assertIsNone(stderr_sorry_match(None))

    def test_run_captured_keeps_timeout_stderr(self):
        # A sorry printed to stderr before a timeout must survive
        # the timeout: run_captured returns the exception with its
        # stderr, where run() would have raised and lost it.
        proc, _dur, exc = run_captured(
            ["sh", "-c", "echo sorry >&2; sleep 5"], HERE, timeout=1)
        self.assertIsNone(proc)
        self.assertIsNotNone(exc)
        self.assertEqual(stderr_sorry_match(exc.stderr), "sorry")

    def test_run_captured_pass_returns_proc_no_exc(self):
        proc, _dur, exc = run_captured(["true"], HERE, timeout=5)
        self.assertIsNotNone(proc)
        self.assertIsNone(exc)
        self.assertEqual(proc.returncode, 0)


class TestMintDecision(unittest.TestCase):
    """Cycle 6 (B): the mint decision is asserted by code, not prose."""

    def test_fail_on_verified_proof_requires_mint(self):
        d = mint_decision("FAIL", "verification_failure", ["verified"])
        self.assertTrue(d["mint_required"])

    def test_error_never_requires_mint(self):
        d = mint_decision("ERROR", "infrastructure_error", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_pass_never_requires_mint(self):
        d = mint_decision("PASS", "pass", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_fail_with_nothing_verified_requires_no_mint(self):
        # Cycle 8 fix (Gemini Cycle 7): the old second branch
        # returned mint_required True here, contradicting the
        # docstring and the spec — no verified proof means no
        # status transition to mint.
        d = mint_decision("FAIL", "verification_failure", ["failed"])
        self.assertFalse(d["mint_required"])
        self.assertIn("no status transition", d["reason"])


class TestConsecutiveErrors(unittest.TestCase):
    def _write_run(self, d, name, result, sha, timeout=False):
        rec = {"result": result,
               "environment": {"verify_file_sha256": sha},
               "infra_failures": ["verifyclassics_exit_0"] if timeout else [],
               "checks": [{"name": "verifyclassics_exit_0", "ok": False,
                           "detail": "timeout after 900s"}] if timeout else []}
        (Path(d) / name).write_text(json.dumps(rec))

    def test_counts_trailing_errors_on_same_sha(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "PASS", "aaa")
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (2, 2))

    def test_pass_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "PASS", "aaa")
            self.assertEqual(consecutive_error_count(d, "aaa"), (0, 0))

    def test_different_sha_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "bbb", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (1, 1))

    def test_mixed_streak_timeouts_reset_on_non_timeout_error(self):
        # Cycle 8 (b): [timeout, oom, timeout, timeout] (oldest to
        # newest) has trailing timeouts 2, not 3 — the oom ERROR
        # breaks the timeout run even though the ERROR streak is 4.
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=False)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-4.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (4, 2))

    def test_non_timeout_errors_count_toward_error_streak(self):
        # Three consecutive non-timeout ERRORs count as 3 errors
        # with 0 timeouts — the Cycle 8 escalation trigger.
        with tempfile.TemporaryDirectory() as d:
            for i in (1, 2, 3):
                self._write_run(d, f"run-{i}.json", "ERROR", "aaa",
                                timeout=False)
            self.assertEqual(consecutive_error_count(d, "aaa"), (3, 0))


class TestRealSubprocessClassification(unittest.TestCase):
    """Cycle 6 (B): classification proved with real subprocesses,
    not just mocked result strings."""

    def test_sleep_with_short_timeout_raises(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            vp.run(["sleep", "5"], HERE, timeout=1)

    def test_nonexistent_binary_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            vp.run(["mathnet-no-such-binary-xyz"], HERE, timeout=5)

    def test_sigkill_gives_negative_return_code(self):
        proc, _dur = vp.run(["sh", "-c", "kill -9 $$"], HERE, timeout=5)
        self.assertEqual(proc.returncode, -9)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "infra")

    def test_true_exit_0_is_pass(self):
        proc, _dur = vp.run(["true"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode), "pass")

    def test_false_exit_1_is_genuine(self):
        proc, _dur = vp.run(["false"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "genuine")


class TestAtomicWriteAndNoMint(unittest.TestCase):
    """Cycle 6 (B): latest.json is written atomically, and the
    no-mint / no-status-change invariant is asserted by a test."""

    def test_write_record_is_atomic_and_valid(self):
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                record = {"pipeline": "test", "result": "PASS",
                          "result_kind": "pass", "environment": {}}
                out, sha = write_record(record)
                self.assertTrue(out.is_file())
                latest = json.loads((Path(d) / "latest.json").read_text())
                self.assertEqual(latest["result"], "PASS")
                self.assertEqual(latest["run_file"], out.name)
                self.assertEqual(
                    hashlib.sha256(out.read_bytes()).hexdigest(), sha)
                # No temp files left behind.
                self.assertEqual([p.name for p in Path(d).glob(".*.tmp-*")],
                                 [])
            finally:
                vp.RUNS_DIR = old_runs

    def test_write_record_does_not_touch_the_model(self):
        model = HERE.parent / "model" / "mathnet-model-v1.json"
        before = hashlib.sha256(model.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                write_record({"pipeline": "test", "result": "ERROR",
                              "result_kind": "infrastructure_error",
                              "environment": {},
                              "mint_decision": mint_decision(
                                  "ERROR", "infrastructure_error",
                                  ["verified"])})
                latest = json.loads((Path(d) / "latest.json").read_text())
            finally:
                vp.RUNS_DIR = old_runs
        after = hashlib.sha256(model.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        # An ERROR record carries no mint and no status change.
        self.assertFalse(latest["mint_decision"]["mint_required"])
        self.assertNotIn("verification_status", latest)


if __name__ == "__main__":
    unittest.main(verbosity=2)

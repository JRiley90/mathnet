/-
NQE_Cores.lean — exact-arithmetic and abstract cores of NQE Theorems 8.1, 8.5, 8.6
(Jake Riley, "Nonlinear Quantum Extensions", Standalone Paper §8), formalised for
MATHNET Research Lab admission. Independent re-verification, 7 Dec 2026.

Scope (stated plainly): this file proves the exact-arithmetic cores (τ/Kraft
arithmetic, the 8.5 constants table, the 8.6 case evaluations), the abstract
inner-product-space cores (barycentric formula, negative-mass bounds S₋ ≤ M and
S₋ ≤ M′/m_j, reconstruction), the tree-bound induction, the signed-extension
assembly, and the explicit SIC/simplex Gram instantiations. It does NOT prove:
the eigenvalue facts about D_d (Tr(ρ²) ≤ 1, Tr(ρ²) ≥ 1/(d−1) on the boundary,
B(c,r) ⊆ D_d via eigenvalue continuity, Tr(ρv_k) ≥ 0) — those enter as
hypotheses here and are hand-verified + numerically checked in the companion
Python scripts. No human specialist review has taken place.
-/
import Mathlib.Tactic
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Orthogonal
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Log.Base

open Finset Real Matrix
open scoped InnerProductSpace

/-! ## Part 1. The Huffman factor τ, Kraft counts, and the 8.1 constants -/

/-- Huffman tree factor with the floor-log given explicitly:
τ(n) = L + b/n, b = 2n − 2^(L+1), for 2^L ≤ n ≤ 2^(L+1). -/
def tauOf (L n : ℕ) : ℚ := L + (2 * n - 2 ^ (L + 1)) / n

theorem tauOf_values :
    tauOf 0 1 = 0 ∧ tauOf 1 2 = 1 ∧ tauOf 1 3 = 5 / 3 ∧ tauOf 2 4 = 2 ∧
    tauOf 2 5 = 12 / 5 ∧ tauOf 2 6 = 8 / 3 ∧ tauOf 2 7 = 20 / 7 ∧
    tauOf 3 8 = 3 ∧ tauOf 3 9 = 29 / 9 ∧ tauOf 3 15 = 59 / 15 ∧
    tauOf 4 16 = 4 ∧ tauOf 4 25 = 118 / 25 ∧ tauOf 5 36 = 47 / 9 ∧
    tauOf 5 49 = 279 / 49 ∧ tauOf 6 64 = 6 := by
  norm_num [tauOf]

/-- Kraft counts: with L leaves and k = ⌈log₂ L⌉, n_{k−1} = 2^k − L leaves sit
at depth k−1 and n_k = 2L − 2^k at depth k; the depth sum is L(k+1) − 2^k. -/
theorem kraft_depth_sum (L k : ℕ) :
    ((k : ℚ) - 1) * (2 ^ k - L) + k * (2 * L - 2 ^ k) = L * (k + 1) - 2 ^ k ∧
    ((2 ^ k : ℚ) - L) + (2 * L - 2 ^ k) = L := by
  constructor <;> push_cast <;> ring

theorem tauOf_bounds {L n : ℕ} (h1 : 2 ^ L ≤ n) (h2 : n ≤ 2 ^ (L + 1)) :
    (L : ℚ) ≤ tauOf L n ∧ tauOf L n ≤ L + 1 := by
  have hn : (0 : ℚ) < n := by
    have : 0 < 2 ^ L := by positivity
    exact_mod_cast lt_of_lt_of_le this h1
  have hb : (0 : ℚ) ≤ (2 * (n : ℚ) - 2 ^ (L + 1)) / n ∧ (2 * (n : ℚ) - 2 ^ (L + 1)) / n ≤ 1 := by
    constructor
    · apply div_nonneg _ hn.le
      have : (2 : ℚ) ^ (L + 1) ≤ 2 * n := by
        have h : 2 ^ (L + 1) ≤ 2 * n := by
          rw [pow_succ']; exact Nat.mul_le_mul_left 2 h1
        exact_mod_cast h
      linarith
    · rw [div_le_one hn]
      have : (2 : ℚ) ^ (L + 1) ≥ n := by exact_mod_cast h2
      have hpos : (0 : ℚ) ≤ 2 ^ (L + 1) := by positivity
      linarith
  unfold tauOf
  constructor <;> linarith [hb.1, hb.2]

theorem tauOf_mono_same {L m n : ℕ} (h1 : 2 ^ L ≤ m) (_h2 : n ≤ 2 ^ (L + 1))
    (hmn : m ≤ n) : tauOf L m ≤ tauOf L n := by
  have hm : (0 : ℚ) < m := by
    have : 0 < 2 ^ L := by positivity
    exact_mod_cast lt_of_lt_of_le this h1
  have hn : (0 : ℚ) < n := lt_of_lt_of_le hm (by exact_mod_cast hmn)
  have hform : ∀ k : ℕ, (0 : ℚ) < k → tauOf L k = L + 2 - 2 ^ (L + 1) / k := by
    intro k hk
    unfold tauOf
    field_simp
    ring
  rw [hform m hm, hform n hn]
  have hdiv : (2 : ℚ) ^ (L + 1) / n ≤ 2 ^ (L + 1) / m := by
    apply div_le_div_of_nonneg_left (by positivity) hm (by exact_mod_cast hmn)
  linarith

/-- τ is monotone in n (used for tree bounds on vertex subsets). -/
theorem tauOf_mono {Lm Ln m n : ℕ} (hm1 : 2 ^ Lm ≤ m) (hm2 : m ≤ 2 ^ (Lm + 1))
    (hn1 : 2 ^ Ln ≤ n) (hn2 : n ≤ 2 ^ (Ln + 1)) (hmn : m ≤ n) :
    tauOf Lm m ≤ tauOf Ln n := by
  have hle : Lm ≤ Ln + 1 := by
    have h : 2 ^ Lm ≤ 2 ^ (Ln + 1) := le_trans hm1 (le_trans hmn hn2)
    exact Nat.pow_le_pow_iff_right (by norm_num : 1 < 2) |>.mp h
  rcases Nat.lt_or_ge Lm Ln with h | h
  · exact le_trans (tauOf_bounds hm1 hm2).2
      (le_trans (by exact_mod_cast Nat.succ_le_of_lt h) (tauOf_bounds hn1 hn2).1)
  · rcases Nat.eq_or_lt_of_le h with rfl | hlt
    · exact tauOf_mono_same hm1 hn2 hmn
    · -- Lm = Ln + 1 forces m = n = 2 ^ Lm, and both sides equal Lm
      have hLm : Lm = Ln + 1 := by omega
      have hmn_eq : m = 2 ^ Lm ∧ n = 2 ^ Lm := by
        constructor
        · exact le_antisymm (le_trans hmn (by rw [hLm]; exact hn2)) hm1
        · exact le_antisymm (by rw [hLm]; exact hn2) (le_trans hm1 hmn)
      have e1 : tauOf Lm m = Lm := by
        rw [hmn_eq.1]; unfold tauOf
        have hnum : (2 * ((2 ^ Lm : ℕ) : ℚ) - 2 ^ (Lm + 1)) = 0 := by
          push_cast; rw [pow_succ]; ring
        rw [hnum]; simp
      have e2 : tauOf Ln n = Lm := by
        rw [hmn_eq.2, hLm]; unfold tauOf
        have hpos : (0 : ℚ) < 2 ^ (Ln + 1) := by positivity
        field_simp
        push_cast
        ring
      rw [e1, e2]

/-- M = (d²−1)(d−1), the crude negative-mass bound of Theorem 8.1. -/
theorem M_values :
    (2 ^ 2 - 1) * (2 - 1) = 3 ∧ (3 ^ 2 - 1) * (3 - 1) = 16 ∧
    (4 ^ 2 - 1) * (4 - 1) = 45 ∧ (5 ^ 2 - 1) * (5 - 1) = 96 ∧
    (6 ^ 2 - 1) * (6 - 1) = 175 ∧ (7 ^ 2 - 1) * (7 - 1) = 288 ∧
    (8 ^ 2 - 1) * (8 - 1) = 441 := by norm_num

/-- ⌈log₂ n⌉ = k when 2^(k−1) < n ≤ 2^k (n > 1). -/
theorem ceil_logb_two_eq {n k : ℕ} (hn : 1 < n) (h1 : 2 ^ (k - 1) < n)
    (h2 : n ≤ 2 ^ k) : ⌈Real.logb 2 n⌉ = k := by
  have hk : 0 < k := by
    rcases Nat.eq_zero_or_pos k with rfl | h
    · simp at h2; omega
    · exact h
  have hnR : (0 : ℝ) < n := by exact_mod_cast lt_trans (by norm_num) hn
  rw [Int.ceil_eq_iff]
  constructor
  · -- (k : ℝ) - 1 < logb 2 n
    have h1R : (2 : ℝ) ^ (k - 1) < n := by exact_mod_cast h1
    have hkm : ((k : ℤ) : ℝ) - 1 = ((k - 1 : ℕ) : ℝ) := by
      rw [Nat.cast_sub hk]; push_cast; ring
    rw [hkm, Real.lt_logb_iff_rpow_lt (by norm_num) hnR]
    calc (2 : ℝ) ^ ((k - 1 : ℕ) : ℝ) = (2 : ℝ) ^ (k - 1) := by
          rw [Real.rpow_natCast]
      _ < n := h1R
  · -- logb 2 n ≤ k
    rw [Real.logb_le_iff_le_rpow (by norm_num) hnR]
    calc (n : ℝ) ≤ (2 : ℝ) ^ k := by exact_mod_cast h2
      _ = (2 : ℝ) ^ (k : ℝ) := by rw [Real.rpow_natCast]

/-- Theorem 8.1 constants: C₂ ≤ 18, C₃ ≤ 149, and the Part IV column. -/
theorem C81_values :
    (1 + 3) + (1 + 2 * 3) * 2 = 18 ∧ (1 + 16) + (1 + 2 * 16) * 4 = 149 ∧
    (1 + 45) + (1 + 2 * 45) * 4 = 410 ∧ (1 + 96) + (1 + 2 * 96) * 5 = 1062 ∧
    (1 + 175) + (1 + 2 * 175) * 6 = 2282 ∧ (1 + 288) + (1 + 2 * 288) * 6 = 3751 ∧
    (1 + 441) + (1 + 2 * 441) * 6 = 5740 := by norm_num

theorem ceil_two_logb_values :
    ⌈Real.logb 2 (2 ^ 2 : ℕ)⌉ = 2 ∧ ⌈Real.logb 2 (3 ^ 2 : ℕ)⌉ = 4 ∧
    ⌈Real.logb 2 (4 ^ 2 : ℕ)⌉ = 4 ∧ ⌈Real.logb 2 (5 ^ 2 : ℕ)⌉ = 5 ∧
    ⌈Real.logb 2 (6 ^ 2 : ℕ)⌉ = 6 ∧ ⌈Real.logb 2 (7 ^ 2 : ℕ)⌉ = 6 ∧
    ⌈Real.logb 2 (8 ^ 2 : ℕ)⌉ = 6 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    apply ceil_logb_two_eq <;> norm_num

/-! ## Part 2. Theorem 8.5: the sharpened constant table -/

/-- g_d(j) = (−j + (d−1)√(Nj(N+1−j)))/(N+1), N = d²−1. -/
noncomputable def gOf (N d j : ℕ) : ℝ :=
  (-(j : ℝ) + (d - 1 : ℕ) * Real.sqrt (N * j * (N + 1 - j))) / (N + 1)

/-- Clean bound: g_d(j) ≤ (d−1)√N/2 for all j (AM–GM step of §8.5). -/
theorem gOf_le_clean (N d j : ℕ) (hN : 0 < N) (hj : j ≤ N) :
    gOf N d j ≤ (d - 1 : ℕ) * Real.sqrt N / 2 := by
  have hjR : (j : ℝ) ≤ N := by exact_mod_cast hj
  have hN1 : (0 : ℝ) < N + 1 := by positivity
  have hcast : ((N * j * (N + 1 - j) : ℕ) : ℝ) = (N : ℝ) * j * (N + 1 - j) := by
    push_cast [Nat.cast_sub (Nat.le_succ_of_le hj)]
    ring
  have h2 : Real.sqrt ((j : ℝ) * (N + 1 - j)) ≤ (N + 1) / 2 := by
    rw [Real.sqrt_le_iff]
    refine ⟨by positivity, ?_⟩
    nlinarith [sq_nonneg (2 * (j : ℝ) - (N + 1))]
  have h1 : Real.sqrt ((N : ℝ) * j * (N + 1 - j)) ≤ Real.sqrt N * ((N + 1) / 2) := by
    have e : Real.sqrt ((N : ℝ) * j * (N + 1 - j))
        = Real.sqrt N * Real.sqrt ((j : ℝ) * (N + 1 - j)) := by
      rw [mul_assoc, Real.sqrt_mul (by positivity)]
    rw [e]
    exact mul_le_mul_of_nonneg_left h2 (Real.sqrt_nonneg _)
  unfold gOf
  rw [div_le_iff₀ hN1]
  have hd : (0 : ℝ) ≤ ((d - 1 : ℕ) : ℝ) := by positivity
  have key : ((d - 1 : ℕ) : ℝ) * Real.sqrt ((N : ℝ) * j * (N + 1 - j))
      ≤ ((d - 1 : ℕ) : ℝ) * (Real.sqrt N * ((N + 1) / 2)) :=
    mul_le_mul_of_nonneg_left h1 hd
  have hjj : (0 : ℝ) ≤ j := by positivity
  nlinarith [key, hjj]

/-- Squared comparison behind the M′ maxima: for the maximiser j* of g_d,
g_d(j) ≤ g_d(j*) reduces, after isolating the square root and squaring, to
(j−j*)·B(j) ≤ 2(j−j*)(d−1)√C with B decreasing in j. We prove the comparison
directly: (d−1)√(Nj(N+1−j)) ≤ (j−j*) + (d−1)√C, given the two numeric
conditions at j*−1 and j*. -/
theorem gOf_le_max_aux {N d js : ℕ} (hN : 0 < N) (hjs : js ≤ N)
    (hRHS : (js : ℝ) ≤ (d - 1 : ℕ) * Real.sqrt (N * js * (N + 1 - js)))
    (hhi : ((d - 1 : ℕ) : ℝ) * N * (N - 2 * js) ≤ 2 * Real.sqrt (N * js * (N + 1 - js)))
    (hlo : 2 * Real.sqrt (N * js * (N + 1 - js)) ≤ ((d - 1 : ℕ) : ℝ) * N * (N + 2 - 2 * js) + 1 / ((d - 1 : ℕ) : ℝ))
    (hd : 2 ≤ d) {j : ℕ} (hj : j ≤ N) :
    gOf N d j ≤ gOf N d js := by
  set e : ℝ := ((d - 1 : ℕ) : ℝ) with he_def
  set s : ℝ := Real.sqrt ((N : ℝ) * js * (N + 1 - js)) with hs_def
  set t : ℝ := Real.sqrt ((N : ℝ) * j * (N + 1 - j)) with ht_def
  have he : 1 ≤ e := by
    rw [he_def]; exact_mod_cast Nat.one_le_iff_ne_zero.mpr (by omega)
  have he0 : (0 : ℝ) ≤ e := le_trans zero_le_one he
  have hs0 : (0 : ℝ) ≤ s := Real.sqrt_nonneg _
  have ht0 : (0 : ℝ) ≤ t := Real.sqrt_nonneg _
  have ht2 : t ^ 2 = (N : ℝ) * j * (N + 1 - j) := by
    rw [ht_def, Real.sq_sqrt]
    have hjR : (j : ℝ) ≤ N := by exact_mod_cast hj
    exact mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) (by linarith)
  have hs2 : s ^ 2 = (N : ℝ) * js * (N + 1 - js) := by
    rw [hs_def, Real.sq_sqrt]
    have hjsR : (js : ℝ) ≤ N := by exact_mod_cast hjs
    exact mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) (by linarith)
  -- main comparison: e * t ≤ (j − js) + e * s
  have hRHS' : (0 : ℝ) ≤ (j : ℝ) - js + e * s := by
    have hjj : (0 : ℝ) ≤ j := by positivity
    have h1 : (js : ℝ) ≤ e * s := hRHS
    linarith
  have hdiff : ((j : ℝ) - js + e * s) ^ 2 - (e * t) ^ 2
      = ((j : ℝ) - js) * (2 * e * s - (e ^ 2 * N * (N + 1 - j - js) - (j - js))) := by
    linear_combination e ^ 2 * hs2 - e ^ 2 * ht2
  have hB : (e ^ 2 * N * (N + 1 - j - js) - (j - js))
      = e ^ 2 * N * (N + 1 - 2 * js) - ((j : ℝ) - js) * (e ^ 2 * N + 1) := by ring
  have hsign : (0 : ℝ) ≤ ((j : ℝ) - js) * (2 * e * s - (e ^ 2 * N * (N + 1 - j - js) - (j - js))) := by
    rw [hB]
    rcases lt_trichotomy j js with h | h | h
    · -- j < js: first factor negative, second ≤ 0
      have h1 : (j : ℝ) - js ≤ -1 := by
        have : (j : ℝ) + 1 ≤ js := by exact_mod_cast h
        linarith
      have h2 : 2 * e * s - (e ^ 2 * N * (N + 1 - 2 * js) - ((j : ℝ) - js) * (e ^ 2 * N + 1)) ≤ 0 := by
        have h3 : e * (2 * s) ≤ e * (e * N * (N + 2 - 2 * js) + 1 / e) :=
          mul_le_mul_of_nonneg_left hlo he0
        rw [mul_add, mul_one_div_cancel (ne_of_gt (lt_of_lt_of_le one_pos he))] at h3
        have h4 : (e ^ 2 * N + 1) ≤ -(((j : ℝ) - js) * (e ^ 2 * N + 1)) := by
          have hpos : (0 : ℝ) < e ^ 2 * N + 1 := by positivity
          nlinarith [mul_le_mul_of_nonneg_right h1 hpos.le]
        nlinarith [h3, h4]
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) h2
    · -- j = js
      subst h; simp
    · -- j > js: both factors ≥ 0
      have h1 : (1 : ℝ) ≤ (j : ℝ) - js := by
        have : (js : ℝ) + 1 ≤ j := by exact_mod_cast h
        linarith
      have h2 : (0 : ℝ) ≤ 2 * e * s - (e ^ 2 * N * (N + 1 - 2 * js) - ((j : ℝ) - js) * (e ^ 2 * N + 1)) := by
        have h3 : e * (e * N * (N - 2 * js)) ≤ e * (2 * s) :=
          mul_le_mul_of_nonneg_left hhi he0
        have h4 : (e ^ 2 * N + 1) ≤ ((j : ℝ) - js) * (e ^ 2 * N + 1) := by
          have hpos : (0 : ℝ) < e ^ 2 * N + 1 := by positivity
          nlinarith [mul_le_mul_of_nonneg_right h1 hpos.le]
        nlinarith [h3, h4]
      exact mul_nonneg (by linarith) h2
  have hsq : (e * t) ^ 2 ≤ ((j : ℝ) - js + e * s) ^ 2 := by linarith [hdiff, hsign]
  have hmain : e * t ≤ (j : ℝ) - js + e * s := by
    nlinarith [hsq, hRHS', mul_nonneg he0 ht0]
  unfold gOf
  rw [div_le_div_iff_of_pos_right (by positivity : (0 : ℝ) < N + 1), ← hs_def, ← ht_def, ← he_def]
  push_cast
  linarith [hmain]

theorem sqrt_eq_of_sq {x y : ℝ} (hy : 0 ≤ y) (h : y ^ 2 = x) : Real.sqrt x = y := by
  rw [Real.sqrt_eq_cases]
  left
  exact ⟨by rw [← h]; ring, hy⟩

/-- M′ maxima: g_d(j) ≤ g_d(j*) for all j ≤ N, d = 2..8, with j* as listed. -/
theorem gOf_max_d2 {j : ℕ} (hj : j ≤ 3) : gOf 3 2 j ≤ 1 / 2 := by
  have hs : Real.sqrt ((3 : ℝ) * 1 * (3 + 1 - 1)) = 3 := by
    apply sqrt_eq_of_sq (by norm_num); norm_num
  have hmax : gOf 3 2 j ≤ gOf 3 2 1 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; norm_num
    · push_cast; rw [hs]; norm_num
    · push_cast; rw [hs]; norm_num
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]; norm_num

theorem sqrt160 : Real.sqrt (160 : ℝ) = 4 * Real.sqrt 10 := by
  rw [show (160 : ℝ) = 16 * 10 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 4 by norm_num) (by norm_num)]

theorem gOf_max_d3 {j : ℕ} (hj : j ≤ 8) : gOf 8 3 j ≤ -4 / 9 + 8 * Real.sqrt 10 / 9 := by
  have hs : Real.sqrt ((8 : ℝ) * 4 * (8 + 1 - 4)) = 4 * Real.sqrt 10 := by
    have e : (8 : ℝ) * 4 * (8 + 1 - 4) = 160 := by norm_num
    rw [e]; exact sqrt160
  have hlo : (3 : ℝ) ≤ Real.sqrt 10 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 10 ≤ 4 := by
    have h := Real.sqrt_le_sqrt (show (10 : ℝ) ≤ 16 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 4) (show (4 : ℝ) ^ 2 = 16 by norm_num)] at h
  have hmax : gOf 8 3 j ≤ gOf 8 3 4 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 10]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 10]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 10]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

theorem sqrt945 : Real.sqrt (945 : ℝ) = 3 * Real.sqrt 105 := by
  rw [show (945 : ℝ) = 9 * 105 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 3 by norm_num) (by norm_num)]

theorem gOf_max_d4 {j : ℕ} (hj : j ≤ 15) : gOf 15 4 j ≤ -7 / 16 + 9 * Real.sqrt 105 / 16 := by
  have hs : Real.sqrt ((15 : ℝ) * 7 * (15 + 1 - 7)) = 3 * Real.sqrt 105 := by
    have e : (15 : ℝ) * 7 * (15 + 1 - 7) = 945 := by norm_num
    rw [e]; exact sqrt945
  have hlo : (10 : ℝ) ≤ Real.sqrt 105 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 105 ≤ 11 := by
    have h := Real.sqrt_le_sqrt (show (105 : ℝ) ≤ 121 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 11) (show (11 : ℝ) ^ 2 = 121 by norm_num)] at h
  have hmax : gOf 15 4 j ≤ gOf 15 4 7 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 105]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 105]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 105]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

theorem sqrt3744 : Real.sqrt (3744 : ℝ) = 12 * Real.sqrt 26 := by
  rw [show (3744 : ℝ) = 144 * 26 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 12 by norm_num) (by norm_num)]

theorem gOf_max_d5 {j : ℕ} (hj : j ≤ 24) : gOf 24 5 j ≤ -12 / 25 + 48 * Real.sqrt 26 / 25 := by
  have hs : Real.sqrt ((24 : ℝ) * 12 * (24 + 1 - 12)) = 12 * Real.sqrt 26 := by
    have e : (24 : ℝ) * 12 * (24 + 1 - 12) = 3744 := by norm_num
    rw [e]; exact sqrt3744
  have hlo : (5 : ℝ) ≤ Real.sqrt 26 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 26 ≤ 6 := by
    have h := Real.sqrt_le_sqrt (show (26 : ℝ) ≤ 36 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 6) (show (6 : ℝ) ^ 2 = 36 by norm_num)] at h
  have hmax : gOf 24 5 j ≤ gOf 24 5 12 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 26]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 26]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 26]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

theorem gOf_max_d6 {j : ℕ} (hj : j ≤ 35) : gOf 35 6 j ≤ -17 / 36 + 5 * Real.sqrt 11305 / 36 := by
  have hs : Real.sqrt ((35 : ℝ) * 17 * (35 + 1 - 17)) = Real.sqrt 11305 := by
    have e : (35 : ℝ) * 17 * (35 + 1 - 17) = 11305 := by norm_num
    rw [e]
  have hlo : (106 : ℝ) ≤ Real.sqrt 11305 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 11305 ≤ 107 := by
    have h := Real.sqrt_le_sqrt (show (11305 : ℝ) ≤ 11449 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 107) (show (107 : ℝ) ^ 2 = 11449 by norm_num)] at h
  have hmax : gOf 35 6 j ≤ gOf 35 6 17 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 11305]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 11305]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 11305]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

theorem sqrt28800 : Real.sqrt (28800 : ℝ) = 120 * Real.sqrt 2 := by
  rw [show (28800 : ℝ) = 14400 * 2 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 120 by norm_num) (by norm_num)]

theorem gOf_max_d7 {j : ℕ} (hj : j ≤ 48) : gOf 48 7 j ≤ -24 / 49 + 720 * Real.sqrt 2 / 49 := by
  have hs : Real.sqrt ((48 : ℝ) * 24 * (48 + 1 - 24)) = 120 * Real.sqrt 2 := by
    have e : (48 : ℝ) * 24 * (48 + 1 - 24) = 28800 := by norm_num
    rw [e]; exact sqrt28800
  have hlo : (1 : ℝ) ≤ Real.sqrt 2 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 2 ≤ 2 := by
    have h := Real.sqrt_le_sqrt (show (2 : ℝ) ≤ 4 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 2) (show (2 : ℝ) ^ 2 = 4 by norm_num)] at h
  have hmax : gOf 48 7 j ≤ gOf 48 7 24 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 2]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 2]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 2]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

theorem sqrt64449 : Real.sqrt (64449 : ℝ) = 3 * Real.sqrt 7161 := by
  rw [show (64449 : ℝ) = 9 * 7161 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 3 by norm_num) (by norm_num)]

theorem gOf_max_d8 {j : ℕ} (hj : j ≤ 63) : gOf 63 8 j ≤ -31 / 64 + 21 * Real.sqrt 7161 / 64 := by
  have hs : Real.sqrt ((63 : ℝ) * 31 * (63 + 1 - 31)) = 3 * Real.sqrt 7161 := by
    have e : (63 : ℝ) * 31 * (63 + 1 - 31) = 64449 := by norm_num
    rw [e]; exact sqrt64449
  have hlo : (84 : ℝ) ≤ Real.sqrt 7161 := Real.le_sqrt_of_sq_le (by norm_num)
  have hhi : Real.sqrt 7161 ≤ 85 := by
    have h := Real.sqrt_le_sqrt (show (7161 : ℝ) ≤ 7225 by norm_num)
    rwa [sqrt_eq_of_sq (by norm_num : (0:ℝ) ≤ 85) (show (85 : ℝ) ^ 2 = 7225 by norm_num)] at h
  have hmax : gOf 63 8 j ≤ gOf 63 8 31 := by
    apply gOf_le_max_aux (by norm_num) (by norm_num) _ _ _ (by norm_num) hj
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 7161]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 7161]
    · push_cast; rw [hs]; nlinarith [hlo, hhi, Real.sqrt_nonneg 7161]
  refine le_trans hmax ?_
  unfold gOf
  push_cast
  rw [hs]
  apply le_of_eq
  field_simp
  ring

/-- Table 2, clean form: (1 + (d−1)√N/2) + (1 + (d−1)√N)·τ_d ≤ corrected decimal.
The printed decimals 7.33 (d=2) and 108.01 (d=5) are below the exact values and
are corrected upward here (see discrepancy log). -/
theorem table2_clean :
    (1 + 1 * Real.sqrt 3 / 2) + (1 + 1 * Real.sqrt 3) * 2 ≤ 7.34 ∧
    (1 + 2 * Real.sqrt 8 / 2) + (1 + 2 * Real.sqrt 8) * (29 / 9) ≤ 25.28 ∧
    (1 + 3 * Real.sqrt 15 / 2) + (1 + 3 * Real.sqrt 15) * 4 ≤ 57.29 ∧
    (1 + 4 * Real.sqrt 24 / 2) + (1 + 4 * Real.sqrt 24) * (118 / 25) ≤ 108.02 ∧
    (1 + 5 * Real.sqrt 35 / 2) + (1 + 5 * Real.sqrt 35) * (47 / 9) ≤ 175.49 ∧
    (1 + 6 * Real.sqrt 48 / 2) + (1 + 6 * Real.sqrt 48) * (279 / 49) ≤ 264.17 ∧
    (1 + 7 * Real.sqrt 63 / 2) + (1 + 7 * Real.sqrt 63) * 6 ≤ 368.15 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num), Real.sqrt_nonneg 3,
      Real.sq_sqrt (show (0:ℝ) ≤ 8 by norm_num), Real.sqrt_nonneg 8,
      Real.sq_sqrt (show (0:ℝ) ≤ 15 by norm_num), Real.sqrt_nonneg 15,
      Real.sq_sqrt (show (0:ℝ) ≤ 24 by norm_num), Real.sqrt_nonneg 24,
      Real.sq_sqrt (show (0:ℝ) ≤ 35 by norm_num), Real.sqrt_nonneg 35,
      Real.sq_sqrt (show (0:ℝ) ≤ 48 by norm_num), Real.sqrt_nonneg 48,
      Real.sq_sqrt (show (0:ℝ) ≤ 63 by norm_num), Real.sqrt_nonneg 63]

/-- Table 2, exact j-maximum form: (1 + M′) + (1 + 2M′)·τ_d ≤ corrected decimal.
Printed 169.82 (d=6) and 361.67 (d=8) corrected upward. -/
theorem table2_exact :
    (1 + 1 / 2) + (1 + 2 * (1 / 2 : ℝ)) * 2 ≤ 5.50 ∧
    (1 + (-4 / 9 + 8 * Real.sqrt 10 / 9)) + (1 + 2 * (-4 / 9 + 8 * Real.sqrt 10 / 9)) * (29 / 9) ≤ 21.84 ∧
    (1 + (-7 / 16 + 9 * Real.sqrt 105 / 16)) + (1 + 2 * (-7 / 16 + 9 * Real.sqrt 105 / 16)) * 4 ≤ 52.94 ∧
    (1 + (-12 / 25 + 48 * Real.sqrt 26 / 25)) + (1 + 2 * (-12 / 25 + 48 * Real.sqrt 26 / 25)) * (118 / 25) ≤ 102.92 ∧
    (1 + (-17 / 36 + 5 * Real.sqrt 11305 / 36)) + (1 + 2 * (-17 / 36 + 5 * Real.sqrt 11305 / 36)) * (47 / 9) ≤ 169.83 ∧
    (1 + (-24 / 49 + 720 * Real.sqrt 2 / 49)) + (1 + 2 * (-24 / 49 + 720 * Real.sqrt 2 / 49)) * (279 / 49) ≤ 258.05 ∧
    (1 + (-31 / 64 + 21 * Real.sqrt 7161 / 64)) + (1 + 2 * (-31 / 64 + 21 * Real.sqrt 7161 / 64)) * 6 ≤ 361.68 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 10 by norm_num), Real.sqrt_nonneg 10,
      Real.sq_sqrt (show (0:ℝ) ≤ 105 by norm_num), Real.sqrt_nonneg 105,
      Real.sq_sqrt (show (0:ℝ) ≤ 26 by norm_num), Real.sqrt_nonneg 26,
      Real.sq_sqrt (show (0:ℝ) ≤ 11305 by norm_num), Real.sqrt_nonneg 11305,
      Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2,
      Real.sq_sqrt (show (0:ℝ) ≤ 7161 by norm_num), Real.sqrt_nonneg 7161]

/-! ## Part 2b. Theorem 8.6 numeric cores: m_j and B_j -/

/-- τ values for n ≤ 9 as reals (τ(n) = tauOf ⌊log₂ n⌋ n; see tauR_spec). -/
noncomputable def tauR : ℕ → ℝ
  | 0 => 0 | 1 => 0 | 2 => 1 | 3 => 5 / 3 | 4 => 2 | 5 => 12 / 5
  | 6 => 8 / 3 | 7 => 20 / 7 | 8 => 3 | 9 => 29 / 9 | _ => 0

theorem tauR_spec : ∀ n, 1 ≤ n → n ≤ 9 → ∃ L : ℕ, 2 ^ L ≤ n ∧ n ≤ 2 ^ (L + 1) ∧
    tauR n = (tauOf L n : ℚ) := by
  intro n hn1 hn9
  interval_cases n
  · exact ⟨0, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨1, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨1, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨2, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨2, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨2, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨2, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨3, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩
  · exact ⟨3, by norm_num, by norm_num, by norm_num [tauR, tauOf]⟩

/-- m_j for d = 3: min(j/3, (−j + √(8j(9−j)))/9). -/
noncomputable def m3 (j : ℕ) : ℝ :=
  min (j / 3) ((-(j : ℝ) + Real.sqrt ((8 * j * (9 - j) : ℕ) : ℝ)) / 9)

theorem sqrt112 : Real.sqrt (112 : ℝ) = 4 * Real.sqrt 7 := by
  rw [show (112 : ℝ) = 16 * 7 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 4 by norm_num) (by norm_num)]

theorem m3_values :
    m3 0 = 0 ∧ m3 1 = 1 / 3 ∧ m3 2 = 2 / 3 ∧ m3 3 = 1 ∧
    m3 4 = -4 / 9 + 4 * Real.sqrt 10 / 9 ∧ m3 5 = -5 / 9 + 4 * Real.sqrt 10 / 9 ∧
    m3 6 = 2 / 3 ∧ m3 7 = -7 / 9 + 4 * Real.sqrt 7 / 9 ∧ m3 8 = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> unfold m3
  · norm_num [Real.sqrt_zero]
  · rw [show Real.sqrt ((8 * 1 * (9 - 1) : ℕ) : ℝ) = 8 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_left (by norm_num)]; norm_num
  · rw [show Real.sqrt ((8 * 2 * (9 - 2) : ℕ) : ℝ) = 4 * Real.sqrt 7 from by
      norm_num only [Nat.cast_ofNat]; exact sqrt112]
    have h7 : (2 : ℝ) ≤ Real.sqrt 7 := Real.le_sqrt_of_sq_le (by norm_num)
    rw [min_eq_left (by norm_num only [Nat.cast_ofNat]; linarith)]
    norm_num
  · rw [show Real.sqrt ((8 * 3 * (9 - 3) : ℕ) : ℝ) = 12 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_left (by norm_num)]; norm_num
  · rw [show Real.sqrt ((8 * 4 * (9 - 4) : ℕ) : ℝ) = 4 * Real.sqrt 10 from by
      norm_num only [Nat.cast_ofNat]; exact sqrt160]
    rw [min_eq_right]
    · ring
    · nlinarith [Real.sqrt_nonneg 10, Real.sq_sqrt (show (0:ℝ) ≤ 10 by norm_num)]
  · rw [show Real.sqrt ((8 * 5 * (9 - 5) : ℕ) : ℝ) = 4 * Real.sqrt 10 from by
      norm_num only [Nat.cast_ofNat]; exact sqrt160]
    rw [min_eq_right]
    · ring
    · nlinarith [Real.sqrt_nonneg 10, Real.sq_sqrt (show (0:ℝ) ≤ 10 by norm_num)]
  · rw [show Real.sqrt ((8 * 6 * (9 - 6) : ℕ) : ℝ) = 12 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_right (by norm_num)]; norm_num
  · rw [show Real.sqrt ((8 * 7 * (9 - 7) : ℕ) : ℝ) = 4 * Real.sqrt 7 from by
      norm_num only [Nat.cast_ofNat]; exact sqrt112]
    rw [min_eq_right]
    · ring
    · nlinarith [Real.sqrt_nonneg 7, Real.sq_sqrt (show (0:ℝ) ≤ 7 by norm_num)]
  · rw [show Real.sqrt ((8 * 8 * (9 - 8) : ℕ) : ℝ) = 8 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_right (by norm_num)]; norm_num

/-- B_j for d = 3, j ≥ 1: (1+m_j)(1+τ(9−j)) + m_j·τ(j). (j = 0 is the direct
tree bound τ(9) = 29/9, handled in the assembly.) -/
noncomputable def B3 (j : ℕ) : ℝ := (1 + m3 j) * (1 + tauR (9 - j)) + m3 j * tauR j

theorem B3_values_le :
    B3 1 = 16 / 3 ∧ B3 2 = 149 / 21 ∧ B3 3 = 9 ∧
    B3 4 = 17 / 5 + 27 / 5 * (-4 / 9 + 4 * Real.sqrt 10 / 9) ∧
    B3 5 = 12 * Real.sqrt 10 / 5 ∧ B3 6 = 56 / 9 ∧
    B3 7 = -16 / 9 + 136 * Real.sqrt 7 / 63 ∧ B3 8 = 1 ∧
    (∀ j, 1 ≤ j → j ≤ 8 → B3 j ≤ 9) := by
  obtain ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8⟩ := m3_values
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold B3; rw [h1]; simp only [tauR]; norm_num
  · unfold B3; rw [h2]; simp only [tauR]; norm_num
  · unfold B3; rw [h3]; simp only [tauR]; norm_num
  · unfold B3; rw [h4]; simp only [tauR]; ring
  · unfold B3; rw [h5]; simp only [tauR]; ring
  · unfold B3; rw [h6]; simp only [tauR]; norm_num
  · unfold B3; rw [h7]; simp only [tauR]; ring
  · unfold B3; rw [h8]; simp only [tauR]; norm_num
  · intro j hj1 hj8
    interval_cases j <;> unfold B3
    · rw [h1]; simp only [tauR]; norm_num
    · rw [h2]; simp only [tauR]; norm_num
    · rw [h3]; simp only [tauR]; norm_num
    · rw [h4]; simp only [tauR]
      nlinarith [Real.sqrt_nonneg 10, Real.sq_sqrt (show (0:ℝ) ≤ 10 by norm_num)]
    · rw [h5]; simp only [tauR]
      nlinarith [Real.sqrt_nonneg 10, Real.sq_sqrt (show (0:ℝ) ≤ 10 by norm_num)]
    · rw [h6]; simp only [tauR]; norm_num
    · rw [h7]; simp only [tauR]
      nlinarith [Real.sqrt_nonneg 7, Real.sq_sqrt (show (0:ℝ) ≤ 7 by norm_num)]
    · rw [h8]; simp only [tauR]; norm_num

/-- m_j for d = 2: min(j/2, (−j + √(3j(4−j)))/4). -/
noncomputable def m2 (j : ℕ) : ℝ :=
  min (j / 2) ((-(j : ℝ) + Real.sqrt ((3 * j * (4 - j) : ℕ) : ℝ)) / 4)

theorem sqrt12 : Real.sqrt (12 : ℝ) = 2 * Real.sqrt 3 := by
  rw [show (12 : ℝ) = 4 * 3 by norm_num, Real.sqrt_mul (by norm_num),
    sqrt_eq_of_sq (show (0:ℝ) ≤ 2 by norm_num) (by norm_num)]

theorem m2_values :
    m2 0 = 0 ∧ m2 1 = 1 / 2 ∧ m2 2 = -1 / 2 + Real.sqrt 3 / 2 ∧ m2 3 = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> unfold m2
  · norm_num [Real.sqrt_zero]
  · rw [show Real.sqrt ((3 * 1 * (4 - 1) : ℕ) : ℝ) = 3 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_left (by norm_num)]; norm_num
  · rw [show Real.sqrt ((3 * 2 * (4 - 2) : ℕ) : ℝ) = 2 * Real.sqrt 3 from by
      norm_num only [Nat.cast_ofNat]; exact sqrt12]
    rw [min_eq_right]
    · ring
    · nlinarith [Real.sqrt_nonneg 3, Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)]
  · rw [show Real.sqrt ((3 * 3 * (4 - 3) : ℕ) : ℝ) = 3 from by
      apply sqrt_eq_of_sq (by norm_num); norm_num]
    rw [min_eq_right (by norm_num)]; norm_num

/-- B_j for d = 2, j ≥ 1. (j = 0: direct tree bound τ(4) = 2.) -/
noncomputable def B2 (j : ℕ) : ℝ := (1 + m2 j) * (1 + tauR (4 - j)) + m2 j * tauR j

theorem B2_values_le :
    B2 1 = 4 ∧ B2 2 = 1 / 2 + 3 * Real.sqrt 3 / 2 ∧ B2 3 = 1 ∧
    (∀ j, 1 ≤ j → j ≤ 3 → B2 j ≤ 4) := by
  obtain ⟨h0, h1, h2, h3⟩ := m2_values
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold B2; rw [h1]; simp only [tauR]; norm_num
  · unfold B2; rw [h2]; simp only [tauR]; ring
  · unfold B2; rw [h3]; simp only [tauR]; norm_num
  · intro j hj1 hj3
    interval_cases j <;> unfold B2
    · rw [h1]; simp only [tauR]; norm_num
    · rw [h2]; simp only [tauR]
      nlinarith [Real.sqrt_nonneg 3, Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)]
    · rw [h3]; simp only [tauR]; norm_num

/-! ## Part 3. Abstract inner-product cores -/

section GramCore

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- For a family with Gram (a on the diagonal, b off it),
‖Σ_{k∈s} u k‖² = a·|s| + b·|s|·(|s|−1). -/
theorem norm_sum_sq_of_gram {n : ℕ} (u : Fin n → E) (a b : ℝ)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then a else b) (s : Finset (Fin n)) :
    ‖∑ k ∈ s, u k‖ ^ 2 = a * s.card + b * s.card * (s.card - 1) := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  have hsum : ∀ j ∈ s, (∑ k ∈ s, ⟪u j, u k⟫_ℝ) = a + (s.card - 1 : ℝ) * b := by
    intro j hj
    have h1 : (∑ k ∈ s, ⟪u j, u k⟫_ℝ) = ∑ k ∈ s, (b + (if j = k then a - b else 0)) := by
      apply Finset.sum_congr rfl
      intro k _
      rw [hG j k]
      by_cases h : j = k <;> simp [h]
    rw [h1, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul,
      Finset.sum_ite_eq s j (fun _ => a - b), if_pos hj]
    ring
  calc ∑ j ∈ s, ⟪u j, ∑ k ∈ s, u k⟫_ℝ = ∑ _j ∈ s, (a + (s.card - 1 : ℝ) * b) := by
        apply Finset.sum_congr rfl
        intro j hj
        rw [inner_sum]
        exact hsum j hj
    _ = a * s.card + b * s.card * (s.card - 1) := by
        rw [Finset.sum_const, nsmul_eq_mul]
        ring

/-- If the Gram row sum vanishes (a + (n−1)b = 0) then Σ u k = 0. -/
theorem sum_eq_zero_of_gram {n : ℕ} (u : Fin n → E) (a b : ℝ)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then a else b)
    (h0 : a * n + b * n * (n - 1 : ℝ) = 0) : ∑ k, u k = 0 := by
  have h := norm_sum_sq_of_gram u a b hG Finset.univ
  rw [Finset.card_univ, Fintype.card_fin] at h
  rw [h0] at h
  have : ‖∑ k, u k‖ = 0 := by
    have := pow_eq_zero_iff (n := 2) (by norm_num : (2 : ℕ) ≠ 0) |>.mp h
    exact this
  exact norm_eq_zero.mp this

/-- A vector in span(u) orthogonal to every u j is zero. -/
theorem eq_zero_of_mem_span_of_orth {n : ℕ} (u : Fin n → E) (z : E)
    (hz : z ∈ Submodule.span ℝ (Set.range u))
    (horth : ∀ j, ⟪z, u j⟫_ℝ = 0) : z = 0 := by
  have hzorth : z ∈ (Submodule.span ℝ (Set.range u))ᗮ := by
    rw [Submodule.mem_orthogonal]
    intro y hy
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨j, rfl⟩ := hy
      rw [real_inner_comm]
      exact horth j
    | zero => simp
    | add y₁ y₂ _ _ ih₁ ih₂ => rw [inner_add_left, ih₁, ih₂, add_zero]
    | smul r y _ ih => rw [real_inner_smul_left, ih, mul_zero]
  have hzz : ⟪z, z⟫_ℝ = 0 := Submodule.inner_left_of_mem_orthogonal hz hzorth
  exact inner_self_eq_zero.mp hzz

/-- Simplex barycentric formula (Lemma 8.2.2, algebraic core): for the regular
simplex Gram (1, −1/N) in an abstract real inner product space, the coordinates
α_k = (1 + (N/r)⟪x, u_k⟫)/(N+1) sum to 1 and reconstruct x (centred form:
r·Σα_k u_k = x) whenever x lies in span(u). -/
theorem simplex_barycentric {N : ℕ} (hN : 0 < N) (u : Fin (N + 1) → E)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then 1 else -(1 / (N : ℝ)))
    (x : E) (hx : x ∈ Submodule.span ℝ (Set.range u)) (r : ℝ) (hr : r ≠ 0) :
    (∑ k, (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1) = 1) ∧
    (r • ∑ k, ((1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1)) • u k = x) := by
  have hNR : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  have hN1 : ((N : ℝ) + 1) ≠ 0 := by positivity
  have hsumu : ∑ k, u k = 0 := by
    apply sum_eq_zero_of_gram u 1 (-(1 / (N : ℝ))) hG
    field_simp
    push_cast
    ring
  set α : Fin (N + 1) → ℝ := fun k => (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1) with hα
  have hαsum : ∑ k, α k = 1 := by
    have h1 : ∑ k, (1 + (N / r) * ⟪x, u k⟫_ℝ) = (N + 1 : ℝ) := by
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        ← Finset.mul_sum, ← inner_sum, hsumu]
      simp
    rw [← Finset.sum_div, h1]
    field_simp
  refine ⟨hαsum, ?_⟩
  have hzspan : r • ∑ k, α k • u k - x ∈ Submodule.span ℝ (Set.range u) := by
    apply Submodule.sub_mem _ _ hx
    apply Submodule.smul_mem
    apply Submodule.sum_mem
    intro k _
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩)
  have hz0 : r • ∑ k, α k • u k - x = 0 := by
    apply eq_zero_of_mem_span_of_orth u _ hzspan
    intro j
    have hinner : ⟪∑ k, α k • u k, u j⟫_ℝ = ((N + 1) * α j - 1) / N := by
      rw [sum_inner]
      have hterm : ∀ k : Fin (N + 1), ⟪α k • u k, u j⟫_ℝ
          = α k * (if k = j then (1 : ℝ) else -(1 / (N : ℝ))) := by
        intro k
        rw [real_inner_smul_left, hG k j]
      have hsplit : (∑ k : Fin (N + 1), α k * (if k = j then (1 : ℝ) else -(1 / (N : ℝ))))
          = α j * (if j = j then (1 : ℝ) else -(1 / (N : ℝ)))
            + ∑ k ∈ Finset.univ \ {j}, α k * (if k = j then (1 : ℝ) else -(1 / (N : ℝ))) := by
        rw [Finset.sdiff_singleton_eq_erase]
        exact (Finset.add_sum_erase Finset.univ _ (Finset.mem_univ j)).symm
      rw [Finset.sum_congr rfl (fun k _ => hterm k), hsplit]
      have hdiff : ∑ k ∈ Finset.univ \ {j}, α k * (if k = j then (1 : ℝ) else -(1 / (N : ℝ)))
          = -(1 / (N : ℝ)) * (1 - α j) := by
        have h1 : ∑ k ∈ Finset.univ \ {j}, α k * (if k = j then (1 : ℝ) else -(1 / (N : ℝ)))
            = ∑ k ∈ Finset.univ \ {j}, α k * (-(1 / (N : ℝ))) := by
          apply Finset.sum_congr rfl
          intro k hk
          have hkj : k ≠ j := by
            have := Finset.mem_sdiff.mp hk
            simpa using this.2
          simp [hkj]
        rw [h1, ← Finset.sum_mul]
        have h2 : α j + ∑ k ∈ Finset.univ \ {j}, α k = 1 := by
          have h3 : (∑ k : Fin (N + 1), α k) = α j + ∑ k ∈ Finset.univ \ {j}, α k := by
            rw [Finset.sdiff_singleton_eq_erase]
            exact (Finset.add_sum_erase Finset.univ α (Finset.mem_univ j)).symm
          rw [h3] at hαsum
          exact hαsum
        have h4 : ∑ k ∈ Finset.univ \ {j}, α k = 1 - α j := by linarith
        rw [h4]
        ring
      rw [hdiff]
      simp
      field_simp
      ring
    have hαj : ((N + 1) * α j - 1) / N = ⟪x, u j⟫_ℝ / r := by
      rw [hα]
      field_simp
      ring
    rw [inner_sub_left, real_inner_smul_left, hinner, hαj]
    field_simp
    ring
  exact sub_eq_zero.mp hz0

/-- Simplex negative-mass bounds (Lemmas 8.2.2 and 8.5, algebraic core):
with ‖x‖ ≤ R, S₋ ≤ (N/r)·R (crude) and
S₋ ≤ (−j + (N/r)·R·√(j(N+1−j)/N))/(N+1) (sharp), j = #{k : α_k < 0}. -/
theorem simplex_neg_mass {N : ℕ} (hN : 0 < N) (u : Fin (N + 1) → E)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then 1 else -(1 / (N : ℝ)))
    (x : E) (r R : ℝ) (hr : 0 < r) (hxR : ‖x‖ ≤ R) :
    let α : Fin (N + 1) → ℝ := fun k => (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1)
    let s := Finset.univ.filter (fun k => α k < 0)
    (-(∑ k ∈ s, α k) ≤ (N / r) * R) ∧
    (-(∑ k ∈ s, α k) ≤ (-(s.card : ℝ) + (N / r) * R *
      Real.sqrt (s.card * (N + 1 - s.card) / N)) / (N + 1)) := by
  have hNR : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  have hN1 : (0 : ℝ) < N + 1 := by positivity
  have hNr : (0 : ℝ) ≤ N / r := by positivity
  have hunorm : ∀ k, ‖u k‖ = 1 := by
    intro k
    have h := hG k k
    rw [if_pos rfl] at h
    have h2 : ‖u k‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq]; exact h
    have h3 : ‖u k‖ = 1 := by
      nlinarith [norm_nonneg (u k), h2]
    exact h3
  set α : Fin (N + 1) → ℝ := fun k => (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1) with hα
  set s := Finset.univ.filter (fun k => α k < 0) with hs
  have hR0 : (0 : ℝ) ≤ R := le_trans (norm_nonneg x) hxR
  constructor
  · -- crude bound
    have hαge : ∀ k, (1 - (N / r) * R) / (N + 1) ≤ α k := by
      intro k
      have h1 : -(R : ℝ) ≤ ⟪x, u k⟫_ℝ := by
        have h2 : |⟪x, u k⟫_ℝ| ≤ R := by
          calc |⟪x, u k⟫_ℝ| ≤ ‖x‖ * ‖u k‖ := abs_real_inner_le_norm x (u k)
            _ = ‖x‖ := by rw [hunorm k, mul_one]
            _ ≤ R := hxR
        linarith [neg_abs_le (⟪x, u k⟫_ℝ)]
      rw [hα]
      apply div_le_div_of_nonneg_right _ hN1.le
      · have : (N / r) * (-R) ≤ (N / r) * ⟪x, u k⟫_ℝ :=
          mul_le_mul_of_nonneg_left h1 hNr
        linarith
    have hS : -(∑ k ∈ s, α k) ≤ s.card * (((N / r) * R - 1) / (N + 1)) := by
      rw [← Finset.sum_neg_distrib]
      calc ∑ k ∈ s, -α k ≤ ∑ k ∈ s, ((N / r) * R - 1) / (N + 1) := by
            apply Finset.sum_le_sum
            intro k _
            have := hαge k
            rw [hα] at this ⊢
            have h1 : (1 - (N / r) * R) / (N + 1) ≤ (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1) := this
            have h2 : -((1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1)) ≤ ((N / r) * R - 1) / (N + 1) := by
              have h3 : (1 - (N / r) * R) / (N + 1) = -(((N / r) * R - 1) / (N + 1)) := by
                field_simp
                ring
              rw [h3] at h1
              linarith
            exact h2
        _ = s.card * (((N / r) * R - 1) / (N + 1)) := by
            rw [Finset.sum_const, nsmul_eq_mul]
    have hcard : (s.card : ℝ) ≤ N + 1 := by
      have h1 : s.card ≤ N + 1 := by
        calc s.card ≤ Finset.univ.card := Finset.card_filter_le _ _
          _ = N + 1 := by rw [Finset.card_univ, Fintype.card_fin]
      exact_mod_cast h1
    calc -(∑ k ∈ s, α k) ≤ s.card * (((N / r) * R - 1) / (N + 1)) := hS
      _ ≤ (N / r) * R := by
          have hq : (0 : ℝ) ≤ (N / r) * R := mul_nonneg hNr hR0
          by_cases hcase : (0 : ℝ) ≤ (N / r) * R - 1
          · rw [← mul_div_assoc, div_le_iff₀ hN1]
            calc (s.card : ℝ) * ((N / r) * R - 1) ≤ (N + 1) * ((N / r) * R - 1) :=
                  mul_le_mul_of_nonneg_right hcard hcase
              _ ≤ (N / r) * R * (N + 1) := by
                  have h5 : ((N : ℝ) + 1) * ((N / r) * R - 1) = (N / r) * R * (N + 1) - (N + 1) := by ring
                  rw [h5]
                  linarith [hN1]
          · have hneg : (s.card : ℝ) * (((N / r) * R - 1) / (N + 1)) ≤ 0 :=
              mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg _)
                (div_nonpos_of_nonpos_of_nonneg (le_of_lt (lt_of_not_ge hcase)) hN1.le)
            linarith [hq]
  · -- sharp bound
    set U : E := ∑ k ∈ s, u k with hU
    have hsumα : ∑ k ∈ s, α k = (s.card + (N / r) * ⟪x, U⟫_ℝ) / (N + 1) := by
      rw [← Finset.sum_div]
      congr 1
      rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum,
        ← inner_sum]
      simp [hU]
    have hUnorm : ‖U‖ = Real.sqrt (s.card * (N + 1 - s.card) / N) := by
      have h2 : ‖U‖ ^ 2 = s.card * (N + 1 - s.card) / N := by
        rw [hU, norm_sum_sq_of_gram u 1 (-(1 / (N : ℝ))) hG s]
        field_simp
        ring
      rw [← Real.sqrt_sq (norm_nonneg U), h2]
    have hCS : -(N / r) * ⟪x, U⟫_ℝ ≤ (N / r) * R * ‖U‖ := by
      have h1 : -⟪x, U⟫_ℝ ≤ R * ‖U‖ := by
        calc -⟪x, U⟫_ℝ ≤ |⟪x, U⟫_ℝ| := neg_le_abs _
          _ ≤ ‖x‖ * ‖U‖ := abs_real_inner_le_norm x U
          _ ≤ R * ‖U‖ := mul_le_mul_of_nonneg_right hxR (norm_nonneg U)
      have h2 : (N / r) * (-⟪x, U⟫_ℝ) ≤ (N / r) * (R * ‖U‖) :=
        mul_le_mul_of_nonneg_left h1 hNr
      have h3 : (N / r) * (-⟪x, U⟫_ℝ) = -(N / r) * ⟪x, U⟫_ℝ := by ring
      rw [h3] at h2
      calc -(N / r) * ⟪x, U⟫_ℝ ≤ (N / r) * (R * ‖U‖) := h2
        _ = (N / r) * R * ‖U‖ := by ring
    rw [hsumα]
    have h4 : -(s.card + (N / r) * ⟪x, U⟫_ℝ) = -(s.card : ℝ) + (-(N / r) * ⟪x, U⟫_ℝ) := by
      push_cast
      ring
    have h5 : -(s.card : ℝ) + (-(N / r) * ⟪x, U⟫_ℝ)
        ≤ -(s.card : ℝ) + (N / r) * R * Real.sqrt (s.card * (N + 1 - s.card) / N) := by
      rw [← hUnorm]
      linarith [hCS]
    have h6 : (-(s.card + (N / r) * ⟪x, U⟫_ℝ)) / (N + 1)
        ≤ (-(s.card : ℝ) + (N / r) * R * Real.sqrt (s.card * (N + 1 - s.card) / N)) / (N + 1) := by
      rw [div_le_div_iff_of_pos_right hN1]
      rw [h4]
      exact h5
    have h7 : -((s.card + (N / r) * ⟪x, U⟫_ℝ) / (N + 1))
        = (-(s.card + (N / r) * ⟪x, U⟫_ℝ)) / (N + 1) := by ring
    rw [h7]
    exact h6

/-- Sharp simplex bound in gOf form: with R = (d−1)·r, S₋ ≤ g_d(j) ≤ M′_d. -/
theorem simplex_neg_mass_gOf {N d : ℕ} (hN : 0 < N) (hd : 2 ≤ d)
    (u : Fin (N + 1) → E)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then 1 else -(1 / (N : ℝ)))
    (x : E) (r : ℝ) (hr : 0 < r) (hxR : ‖x‖ ≤ (d - 1 : ℕ) * r) :
    let α : Fin (N + 1) → ℝ := fun k => (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1)
    let s := Finset.univ.filter (fun k => α k < 0)
    (-(∑ k ∈ s, α k) ≤ (N : ℝ) * (d - 1)) ∧
    (-(∑ k ∈ s, α k) ≤ gOf N d s.card) := by
  obtain ⟨hcrude, hsharp⟩ := simplex_neg_mass hN u hG x r ((d - 1 : ℕ) * r) hr hxR
  have hd1 : ((d - 1 : ℕ) : ℝ) = (d : ℝ) - 1 := by
    rw [Nat.cast_sub (show 1 ≤ d by omega)]; norm_num
  have hNr : (N : ℝ) / r * ((d - 1 : ℕ) * r) = N * (d - 1) := by
    rw [hd1]; field_simp
  refine ⟨?_, ?_⟩
  · rwa [hNr] at hcrude
  · dsimp only at hsharp ⊢
    set s : Finset (Fin (N + 1)) := Finset.univ.filter (fun k => (1 + (N / r) * ⟪x, u k⟫_ℝ) / (N + 1) < 0) with hs_def
    have hcard : s.card ≤ N + 1 := by
      calc s.card ≤ Finset.univ.card := Finset.card_filter_le _ _
        _ = N + 1 := by rw [Finset.card_univ, Fintype.card_fin]
    have hN0 : (0 : ℝ) < N := by exact_mod_cast hN
    have hcardR : (s.card : ℝ) ≤ N + 1 := by exact_mod_cast hcard
    have hnn : (0 : ℝ) ≤ (s.card : ℝ) * (N + 1 - s.card) :=
      mul_nonneg (Nat.cast_nonneg _) (by linarith)
    have hsqrt : (N : ℝ) / r * ((d - 1 : ℕ) * r) *
        Real.sqrt ((s.card : ℝ) * (N + 1 - s.card) / N)
        = ((d - 1 : ℕ) : ℝ) * Real.sqrt ((N : ℝ) * s.card * (N + 1 - s.card)) := by
      have hsqrtN : Real.sqrt (N : ℝ) ≠ 0 := (Real.sqrt_pos.mpr hN0).ne'
      calc (N : ℝ) / r * ((d - 1 : ℕ) * r) * Real.sqrt ((s.card : ℝ) * (N + 1 - s.card) / N)
          = ((d - 1 : ℕ) : ℝ) * (Real.sqrt N * Real.sqrt ((s.card : ℝ) * (N + 1 - s.card))) := by
            rw [hNr, Real.sqrt_div hnn, hd1, ← mul_div_assoc, div_eq_iff hsqrtN]
            linear_combination (-((d : ℝ) - 1) * Real.sqrt ((s.card : ℝ) * (N + 1 - s.card))) *
              Real.mul_self_sqrt hN0.le
        _ = ((d - 1 : ℕ) : ℝ) * Real.sqrt ((N : ℝ) * s.card * (N + 1 - s.card)) := by
            rw [← Real.sqrt_mul hN0.le,
              show (N : ℝ) * ((s.card : ℝ) * (N + 1 - s.card)) = (N : ℝ) * s.card * (N + 1 - s.card) by ring]
    have h2 : (-(s.card : ℝ) + (N / r) * ((d - 1 : ℕ) * r) *
        Real.sqrt ((s.card : ℝ) * (N + 1 - s.card) / N)) / (N + 1)
        = gOf N d s.card := by
      unfold gOf
      rw [hsqrt]
    exact le_trans hsharp (le_of_eq h2)

/-- Generic SIC barycentric lemma: Gram (a, b) with a + (n−1)b = 0,
α_k = p⟪x, u_k⟫ + 1/n with p(a−b) = 1 reconstructs x ∈ span(u), and
S₋ ≤ min (j·(pc − 1/n)) (p√a·√(j(a+b(j−1))) − j/n) given ‖x‖² ≤ a and
⟪x, u_k⟫ ≥ −c (the Tr(ρv_k) ≥ 0 input). -/
theorem sic_barycentric {n : ℕ} (hn : 0 < n) (u : Fin n → E) (a b p c : ℝ)
    (hG : ∀ j k, ⟪u j, u k⟫_ℝ = if j = k then a else b)
    (hsum0 : a + (n - 1 : ℝ) * b = 0)
    (hp : p * (a - b) = 1) (hp0 : 0 ≤ p)
    (x : E) (hx : x ∈ Submodule.span ℝ (Set.range u))
    (hxnorm : ‖x‖ ^ 2 ≤ a) (htr : ∀ k, -c ≤ ⟪x, u k⟫_ℝ) :
    let α : Fin n → ℝ := fun k => p * ⟪x, u k⟫_ℝ + 1 / n
    let s := Finset.univ.filter (fun k => α k < 0)
    (∑ k, α k = 1) ∧ (∑ k, α k • u k = x) ∧
    (-(∑ k ∈ s, α k) ≤ s.card * (p * c - 1 / n)) ∧
    (-(∑ k ∈ s, α k) ≤ p * Real.sqrt a *
      Real.sqrt (s.card * (a + b * (s.card - 1))) - s.card / n) := by
  have hnR : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  have ha0 : (0 : ℝ) ≤ a := by
    have h := hG ⟨0, hn⟩ ⟨0, hn⟩
    rw [if_pos rfl] at h
    have h2 : (0 : ℝ) ≤ ⟪u ⟨0, hn⟩, u ⟨0, hn⟩⟫_ℝ := by
      rw [real_inner_self_eq_norm_sq]
      positivity
    rw [h] at h2
    exact h2
  have hsumu : ∑ k, u k = 0 := by
    apply sum_eq_zero_of_gram u a b hG
    have h1 : a * n + b * n * (n - 1 : ℝ) = n * (a + (n - 1 : ℝ) * b) := by ring
    rw [h1, hsum0, mul_zero]
  set α : Fin n → ℝ := fun k => p * ⟪x, u k⟫_ℝ + 1 / n with hα
  set s := Finset.univ.filter (fun k => α k < 0) with hs
  have hαsum : ∑ k, α k = 1 := by
    have h1 : ∑ k, (p * ⟪x, u k⟫_ℝ + 1 / n) = 1 := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← inner_sum, hsumu,
        Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      simp
      field_simp
    exact h1
  have hrecon : ∑ k, α k • u k = x := by
    have hzspan : ∑ k, α k • u k - x ∈ Submodule.span ℝ (Set.range u) := by
      apply Submodule.sub_mem _ _ hx
      apply Submodule.sum_mem
      intro k _
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩)
    have hz0 : ∑ k, α k • u k - x = 0 := by
      apply eq_zero_of_mem_span_of_orth u _ hzspan
      intro j
      have hinner : ⟪∑ k, α k • u k, u j⟫_ℝ = ⟪x, u j⟫_ℝ := by
        rw [sum_inner]
        have hterm : ∀ k : Fin n, ⟪α k • u k, u j⟫_ℝ
            = p * ⟪x, u k⟫_ℝ * (if k = j then a else b) + (1 / n) * (if k = j then a else b) := by
          intro k
          rw [real_inner_smul_left, hG k j, hα]
          by_cases h : k = j <;> simp [h] <;> ring
        rw [Finset.sum_congr rfl (fun k _ => hterm k), Finset.sum_add_distrib]
        have hpart2 : ∑ k : Fin n, (1 / n) * (if k = j then a else b) = 0 := by
          rw [← Finset.mul_sum]
          have h1 : ∑ k : Fin n, (if k = j then a else b) = a + (n - 1 : ℝ) * b := by
            have h2 : (∑ k : Fin n, (if k = j then a else b))
                = ∑ k : Fin n, (b + (if k = j then a - b else 0)) := by
              apply Finset.sum_congr rfl
              intro k _
              by_cases h : k = j <;> simp [h]
            rw [h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
              Fintype.card_fin, nsmul_eq_mul, Finset.sum_ite_eq' Finset.univ j (fun _ => a - b),
              if_pos (Finset.mem_univ j)]
            ring
          rw [h1, hsum0, mul_zero]
        have hpart1 : ∑ k : Fin n, p * ⟪x, u k⟫_ℝ * (if k = j then a else b) = ⟪x, u j⟫_ℝ := by
          have hterm2 : ∀ k : Fin n, p * ⟪x, u k⟫_ℝ * (if k = j then a else b)
              = p * b * ⟪x, u k⟫_ℝ + (if k = j then p * (a - b) * ⟪x, u j⟫_ℝ else 0) := by
            intro k
            by_cases hk : k = j
            · subst hk; simp only [eq_self_iff_true, if_true]; ring
            · simp only [hk, if_false]; ring
          rw [Finset.sum_congr rfl (fun k _ => hterm2 k), Finset.sum_add_distrib,
            Finset.sum_ite_eq' Finset.univ j (fun _ => p * (a - b) * ⟪x, u j⟫_ℝ),
            if_pos (Finset.mem_univ j)]
          have h3 : ∑ k : Fin n, ⟪x, u k⟫_ℝ = 0 := by
            rw [← inner_sum, hsumu]
            simp
          have h4 : ∑ k : Fin n, p * b * ⟪x, u k⟫_ℝ = 0 := by
            rw [← Finset.mul_sum, h3, mul_zero]
          rw [h4, zero_add, hp, one_mul]
        rw [hpart1, hpart2, add_zero]
      rw [inner_sub_left, hinner, sub_self]
    exact sub_eq_zero.mp hz0
  refine ⟨hαsum, hrecon, ?_, ?_⟩
  · -- S₋ ≤ j (pc − 1/n)
    rw [← Finset.sum_neg_distrib]
    calc ∑ k ∈ s, -α k ≤ ∑ k ∈ s, (p * c - 1 / n) := by
          apply Finset.sum_le_sum
          intro k _
          have h1 : -c ≤ ⟪x, u k⟫_ℝ := htr k
          have h2 : p * (-c) ≤ p * ⟪x, u k⟫_ℝ := mul_le_mul_of_nonneg_left h1 hp0
          rw [hα]
          linarith
      _ = s.card * (p * c - 1 / n) := by rw [Finset.sum_const, nsmul_eq_mul]
  · -- S₋ ≤ p√a·√(j(a+b(j−1))) − j/n
    set U : E := ∑ k ∈ s, u k with hU
    have hsumα : ∑ k ∈ s, α k = p * ⟪x, U⟫_ℝ + s.card / n := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← inner_sum, Finset.sum_const,
        nsmul_eq_mul]
      simp [hU]
      field_simp
    have hUnorm : ‖U‖ = Real.sqrt (s.card * (a + b * (s.card - 1))) := by
      have h2 : ‖U‖ ^ 2 = s.card * (a + b * (s.card - 1)) := by
        rw [hU, norm_sum_sq_of_gram u a b hG s]
        ring
      rw [← Real.sqrt_sq (norm_nonneg U), h2]
    have hxle : ‖x‖ ≤ Real.sqrt a := by
      rw [← Real.sqrt_sq (norm_nonneg x)]
      exact Real.sqrt_le_sqrt hxnorm
    have hCS : -p * ⟪x, U⟫_ℝ ≤ p * Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1))) := by
      have h1 : -⟪x, U⟫_ℝ ≤ Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1))) := by
        calc -⟪x, U⟫_ℝ ≤ |⟪x, U⟫_ℝ| := neg_le_abs _
          _ ≤ ‖x‖ * ‖U‖ := abs_real_inner_le_norm x U
          _ ≤ Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1))) := by
              rw [← hUnorm]
              exact mul_le_mul hxle le_rfl (norm_nonneg U) (Real.sqrt_nonneg a)
      have h2 : p * (-⟪x, U⟫_ℝ) ≤ p * (Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1)))) :=
        mul_le_mul_of_nonneg_left h1 hp0
      have h3 : p * (-⟪x, U⟫_ℝ) = -p * ⟪x, U⟫_ℝ := by ring
      rw [h3] at h2
      calc -p * ⟪x, U⟫_ℝ ≤ p * (Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1)))) := h2
        _ = p * Real.sqrt a * Real.sqrt (s.card * (a + b * (s.card - 1))) := by ring
    rw [hsumα]
    have h4 : -(p * ⟪x, U⟫_ℝ + s.card / n) = -p * ⟪x, U⟫_ℝ - s.card / n := by ring
    rw [h4]
    linarith [hCS]

end GramCore

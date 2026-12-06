-- Extracted verbatim from the paper Doc "From Grokking to Geometry"
-- (Gemini turn, 2 Dec 2026 4:15pm): "Lean 4 Formal Verification Suite
-- (0 sorry, 0 custom axioms — Theorems 3.29 & 3.30 Exact Algebraic Identities)".
-- Requires Mathlib. NOT type-checked in the Research Lab verification pass
-- (pure-core bundles only); all four identities were verified algebraically
-- with sympy on 6 Dec 2026.
import Mathlib.Tactic
theorem thm329_y1_constants : let E_mm : Rat := 1 / 2; let C_bg : Rat := 1 / 20; let E_pp_ex : Rat := E_mm - C_bg; (E_pp_ex - 0 + E_mm) / (E_pp_ex - E_mm) = -19 := by norm_num
theorem thm329_shortfall_identity (E_pp E_1 E_mm : Rat) (h1 : E_pp != 0) (h2 : E_pp - E_mm != 0) : let gamma := (E_pp - E_1 + E_mm) / (E_pp - E_mm); let gamma_add := 1 - E_1 / E_pp; let delta_mm := (E_mm / (E_pp - E_mm)) * (1 + gamma_add); gamma = gamma_add + delta_mm := by dsimp; field_simp; ring
theorem thm330_baseline_shift_identity (C_1 C_2 s_1 s_2 : Rat) (h1 : C_1 - s_1 != 0) (h2 : C_1 - s_2 != 0) : let f1 := (C_2 - s_1) / (C_1 - s_1); let f2 := (C_2 - s_2) / (C_1 - s_2); f1 - f2 = ((s_2 - s_1) / (C_1 - s_1)) * (1 - f2) := by dsimp; field_simp; ring
theorem thm330_pure_memorizer_v4_cosine_sq (M : Rat) (hM : M != 0) : let E_ip := M / 4; let E_L2 := 3 * M ^ 2 / 16; let E_Y2 : Rat := 1 / 2; (E_ip ^ 2) / (E_L2 * E_Y2) = 2 / 3 := by dsimp; field_simp; ring

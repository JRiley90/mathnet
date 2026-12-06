namespace GrokkingGeometry


private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -x := by omega
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [<- hsq]
    exact Int.mul_nonneg hn hn


private theorem sq_eq_zero_iff (x : Int) : x * x = 0 <-> x = 0 := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with hx | hx <;> exact hx
  · intro h; subst h; rfl


private theorem sq_add_sub (x y : Int) :
    (x + y) * (x + y) + (x - y) * (x - y) = 2 * (x * x + y * y) := by
  have h1 : (x + y) * (x + y) = x * x + x * y + (x * y + y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  have h2 : (x - y) * (x - y) = x * x - x * y - (x * y - y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega


private theorem sq_diff_add_sub (x y : Int) :
    (x + y) * (x + y) - (x - y) * (x - y) = 4 * (x * y) := by
  have h1 : (x + y) * (x + y) = x * x + x * y + (x * y + y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  have h2 : (x - y) * (x - y) = x * x - x * y - (x * y - y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega


-- Theorem 3.2: Rank-2 Circle Criterion (r_eff(G_B) <= 2, equality iff ||u|| = ||v|| and u perp v)
theorem rank2_circle_identity (a b c : Int) :
    2 * (a * a + b * b + 2 * (c * c)) - (a + b) * (a + b) =
    (a - b) * (a - b) + 4 * (c * c) := by
  have h1 : (a + b) * (a + b) = a * a + a * b + (a * b + b * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
  have h2 : (a - b) * (a - b) = a * a - a * b - (a * b - b * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  omega


theorem rank2_circle_bound (a b c : Int) :
    (a + b) * (a + b) <= 2 * (a * a + b * b + 2 * (c * c)) := by
  have hid := rank2_circle_identity a b c
  have h1 := sq_nonneg (a - b)
  have h2 := sq_nonneg c
  omega


theorem rank2_circle_eq_iff (a b c : Int) :
    (a + b) * (a + b) = 2 * (a * a + b * b + 2 * (c * c)) <-> a = b /\ c = 0 := by
  have hid := rank2_circle_identity a b c
  have h1 := sq_nonneg (a - b)
  have h2 := sq_nonneg c
  constructor
  · intro heq
    have hz1 : (a - b) * (a - b) = 0 := by omega
    have hz2 : c * c = 0 := by omega
    have hab : a - b = 0 := (sq_eq_zero_iff (a - b)).mp hz1
    have hc : c = 0 := (sq_eq_zero_iff c).mp hz2
    exact ⟨by omega, hc⟩
  · rintro ⟨hab, hc⟩
    have hsub : a - b = 0 := by omega
    have hz1 : (a - b) * (a - b) = 0 := (sq_eq_zero_iff (a - b)).mpr hsub
    have hz2 : c * c = 0 := (sq_eq_zero_iff c).mpr hc
    omega


-- Theorem 3.26 Part 1: Sign-Even / Sign-Odd Pairwise Orthogonality
theorem sign_even_odd_orthogonality (x y : Int) :
    (x + y) * (x - y) + (y + x) * (y - x) = 0 := by
  have h1 : (x + y) * (x - y) = (x * x - x * y) + (x * y - y * y) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  have h2 : (y + x) * (y - x) = (y * y - x * y) + (x * y - x * x) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega


-- Theorem 3.28 Part 1: Exact Klein-Four V_4 4-Channel Parseval Identities (scaled by 16)
theorem v4_parseval_identities (f00 f01 f10 f11 : Int) :
    let p_pp := f00 + f01 + f10 + f11
    let p_pm := f00 + f01 - f10 - f11
    let p_mp := f00 - f01 + f10 - f11
    let p_mm := f00 - f01 - f10 + f11
    (p_pp * p_pp + p_pm * p_pm + p_mp * p_mp + p_mm * p_mm =
      4 * (f00 * f00 + f01 * f01 + f10 * f10 + f11 * f11)) /\
    (p_pp * p_pp - p_mm * p_mm =
      4 * (f00 * f01 + f00 * f10 + f01 * f11 + f10 * f11)) /\
    (p_pp * p_pp - p_pm * p_pm - p_mp * p_mp + p_mm * p_mm =
      8 * (f00 * f11 + f01 * f10)) := by
  intro p_pp p_pm p_mp p_mm
  let u := f00 + f11
  let v := f01 + f10
  let w := f00 - f11
  let z := f01 - f10
  have hpp : p_pp = u + v := by omega
  have hmm : p_mm = u - v := by omega
  have hpm : p_pm = w + z := by omega
  have hmp : p_mp = w - z := by omega
  rw [hpp, hmm, hpm, hmp]
  have h_uv_add := sq_add_sub u v
  have h_wz_add := sq_add_sub w z
  have h_00_add : u * u + w * w = 2 * (f00 * f00 + f11 * f11) := sq_add_sub f00 f11
  have h_01_add : v * v + z * z = 2 * (f01 * f01 + f10 * f10) := sq_add_sub f01 f10
  have h_uv_diff := sq_diff_add_sub u v
  have h_00_diff : u * u - w * w = 4 * (f00 * f11) := sq_diff_add_sub f00 f11
  have h_01_diff : v * v - z * z = 4 * (f01 * f10) := sq_diff_add_sub f01 f10
  have huv : u * v = (f00 * f01 + f00 * f10) + (f01 * f11 + f10 * f11) := by
    dsimp only [u, v]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm f11 f01, Int.mul_comm f11 f10]
  refine ⟨by omega, by omega, by omega⟩


-- Theorem 3.28 Part 2: Exact Output-Head Ridge-Whitening Numerator Identity
theorem ridge_whitening_numerator (a k : Int) :
    (1 + a) * (1 - a + k) - (1 - a) * (1 + a + k) = 2 * (a * k) := by
  have h1 : (1 + a) * (1 - a + k) = (1 * (1 - a) + 1 * k) + (a * (1 - a) + a * k) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have h2 : (1 - a) * (1 + a + k) = (1 * (1 + a) + 1 * k) - (a * (1 + a) + a * k) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add]
  have h3 : a * (1 - a) = a * 1 - a * a := Int.mul_sub a 1 a
  have h4 : a * (1 + a) = a * 1 + a * a := Int.mul_add a 1 a
  have h5 : 1 * (1 - a) = 1 - a := Int.one_mul (1 - a)
  have h6 : 1 * (1 + a) = 1 + a := Int.one_mul (1 + a)
  have h7 : 1 * k = k := Int.one_mul k
  have h8 : a * 1 = a := Int.mul_one a
  omega


-- Theorem 3.29 Part 1(ii): Exact Quadratic-Shortfall Odd-Odd Lift Identity (corrected sign)
theorem shortfall_odd_odd_lift_identity (Epp E1 Emm : Int) :
    (Epp - E1 + Emm) * Epp - (Epp - E1) * (Epp - Emm) =
    Emm * (2 * Epp - E1) := by
  have h1 : (Epp - E1 + Emm) * Epp = Epp * Epp - E1 * Epp + Emm * Epp := by
    rw [Int.add_mul, Int.sub_mul]
  have h2 : (Epp - E1) * (Epp - Emm) = (Epp * Epp - Epp * Emm) - (E1 * Epp - E1 * Emm) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h3 : Emm * (2 * Epp - E1) = 2 * (Emm * Epp) - Emm * E1 := by
    rw [Int.mul_sub, <- Int.mul_assoc, Int.mul_comm Emm 2, Int.mul_assoc]
  have hc1 : Epp * Emm = Emm * Epp := Int.mul_comm Epp Emm
  have hc2 : E1 * Emm = Emm * E1 := Int.mul_comm E1 Emm
  omega


-- Theorem 3.30 Part 1(ii): Exact Hebbian Baseline-Shift Overshoot Identity
theorem hebbian_baseline_shift_identity (C1 C2 s1 s2 : Int) :
    (C2 - s1) * (C1 - s2) - (C2 - s2) * (C1 - s1) = (s2 - s1) * (C1 - C2) := by
  have h1 : (C2 - s1) * (C1 - s2) = (C2 * C1 - C2 * s2) - (s1 * C1 - s1 * s2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h2 : (C2 - s2) * (C1 - s1) = (C2 * C1 - C2 * s1) - (s2 * C1 - s2 * s1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h3 : (s2 - s1) * (C1 - C2) = (s2 * C1 - s2 * C2) - (s1 * C1 - s1 * C2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have hc1 : s1 * s2 = s2 * s1 := Int.mul_comm s1 s2
  have hc2 : s2 * C2 = C2 * s2 := Int.mul_comm s2 C2
  have hc3 : s1 * C2 = C2 * s1 := Int.mul_comm s1 C2
  omega


end GrokkingGeometry

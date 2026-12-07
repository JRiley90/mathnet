/-
  EMO_Completion_Cores.lean — 7 December 2026.

  Lean 4 formalisation of the checkable cores of EMO Paper A Theorems 5.1
  and 4.3, produced under Jake Riley's instruction of 7 Dec 2026
  ("do them so they're proven then add them with the Lean") for the
  MATHNET Research Lab completion round.

  SCOPE (stated plainly): this file formalises the *algorithm-level cores*
  of the proof chains — the binary-counter exhaustion induction (S2 §7B
  Lemma M4), the quantifier-tree evaluation induction (S1 §7 L_semantic
  P(d)), the timing-accounting arithmetic (S1 §7B / Lemma 4.1 style
  bounds), the sparsification-constant identity, and the ETH-contradiction
  logical skeleton with ETH as an explicit hypothesis. It does NOT
  formalise the 999-transition M_SAT table or the 1,324-transition M*
  table themselves: a transition-level formalisation of either machine
  (encoding layouts, 17-case positional induction over concrete rows)
  is a separate, larger project, outlined in S1 §7's Lean draft. The
  transition-level links are carried by the hand proofs (S2 §7 D2 + §7B
  M1–M4; S1 §7 mark-presence fixpoint + 17-case positional induction),
  verified line-by-line in the completion round's verification reports.
  Nothing in this file claims the machines themselves are machine-checked.

  ETH is a hypothesis throughout: Theorem 5.1 is conditional on ETH and
  is never stated unconditionally here or in the Lab record.

  Contents:
    1. E-EMO-08 correction: validBndTriple with sixth triple (L, INT, R);
       E.2/E.3 analogues re-proved; all six ring windows valid.
    2. M4 core: little-endian binary counter over (Fin n → Bool):
       every assignment is reached, intOf counts iterations, least
       satisfying assignment is reached first.
    3. L_semantic core: recursive quantifier evaluation equals the
       ∀/∃ semantics (induction P(d)).
    4. Timing arithmetic: per-assignment bound ⇒ total bound
       2^n · B; tape-confinement space bound.
    5. Constant identity (3/ε)^9 = (k/ε)^(3k) at k = 3 (over ℚ), and
       the ETH contradiction skeleton (predictor for every finite
       constant ⇒ choose ε < s₃ ⇒ contradiction with ETH lower bound).
-/

import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace EMOCompletion

-- ============================================================================
-- 1. E-EMO-08 CORRECTION (validBndTriple sixth triple)
-- ============================================================================

inductive BoundaryMarker where
  | INT | L | R
  deriving DecidableEq, Repr

inductive FlagState where
  | OK | ACC | ERR
  deriving DecidableEq, Repr

inductive HeadState where
  | none | q0 | qacc
  deriving DecidableEq, Repr

structure CellState where
  tape : Bool
  head : HeadState
  flag : FlagState
  bnd  : BoundaryMarker
  deriving DecidableEq, Repr

def isHead (h : HeadState) : Nat :=
  match h with
  | HeadState.none => 0
  | _              => 1

/-- Corrected boundary-triple predicate (E-EMO-08): sixth triple is
    (L, INT, R), per Foundational Theory §6.3 and the D8 verification,
    replacing the v0.19 listing's (R, L, R). -/
def validBndTriple' (b_m1 b_0 b_p1 : BoundaryMarker) : Bool :=
  match b_m1, b_0, b_p1 with
  | BoundaryMarker.INT, BoundaryMarker.INT, BoundaryMarker.INT => true
  | BoundaryMarker.R,   BoundaryMarker.L,   BoundaryMarker.INT => true
  | BoundaryMarker.L,   BoundaryMarker.INT, BoundaryMarker.INT => true
  | BoundaryMarker.INT, BoundaryMarker.INT, BoundaryMarker.R   => true
  | BoundaryMarker.INT, BoundaryMarker.R,   BoundaryMarker.L   => true
  | BoundaryMarker.L,   BoundaryMarker.INT, BoundaryMarker.R   => true
  | _, _, _ => false

def headCountUngated (u_m1 u_0 u_p1 : CellState) : Nat :=
  isHead u_m1.head + isHead u_0.head + isHead u_p1.head

def headCountGated (u_m1 u_0 u_p1 : CellState) : Nat :=
  let c_left  := if u_m1.bnd == BoundaryMarker.R && u_0.bnd == BoundaryMarker.L then 0 else isHead u_m1.head
  let c_right := if u_0.bnd == BoundaryMarker.R && u_p1.bnd == BoundaryMarker.L then 0 else isHead u_p1.head
  c_left + isHead u_0.head + c_right

def stepFlagStationary' (u_m1 u_0 u_p1 : CellState) (gated : Bool) : FlagState :=
  let v1 := u_m1.flag != FlagState.ERR && u_0.flag != FlagState.ERR && u_p1.flag != FlagState.ERR
  let h_cnt := if gated then headCountGated u_m1 u_0 u_p1 else headCountUngated u_m1 u_0 u_p1
  let v2 := decide (h_cnt ≤ 1)
  let v3 := validBndTriple' u_m1.bnd u_0.bnd u_p1.bnd
  if v1 && v2 && v3 then FlagState.OK else FlagState.ERR

-- The six-cell ring (L, I, R, L, I, R), heads at cells 2 and 3 (as in E.2/E.3).
def cell0 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.L⟩
def cell1 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.INT⟩
def cell2 : CellState := ⟨false, HeadState.q0,   FlagState.OK, BoundaryMarker.R⟩
def cell3 : CellState := ⟨false, HeadState.q0,   FlagState.OK, BoundaryMarker.L⟩
def cell4 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.INT⟩
def cell5 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.R⟩

/-- Under the corrected predicate every window of the six-cell ring is a
    valid boundary triple (the old (R,L,R) listing left the (L,INT,R)
    windows at cells 1 and 4 invalid). -/
theorem ring_windows_valid' :
    validBndTriple' cell5.bnd cell0.bnd cell1.bnd = true ∧
    validBndTriple' cell0.bnd cell1.bnd cell2.bnd = true ∧
    validBndTriple' cell1.bnd cell2.bnd cell3.bnd = true ∧
    validBndTriple' cell2.bnd cell3.bnd cell4.bnd = true ∧
    validBndTriple' cell3.bnd cell4.bnd cell5.bnd = true ∧
    validBndTriple' cell4.bnd cell5.bnd cell0.bnd = true := by
  decide

/-- E.2 analogue under the corrected predicate: ungated rule still
    latches ERR at cells 2 and 3 (the counterexample is unaffected). -/
theorem prop_E2_counterexample_cell2' :
    stepFlagStationary' cell1 cell2 cell3 false = FlagState.ERR := rfl

theorem prop_E2_counterexample_cell3' :
    stepFlagStationary' cell2 cell3 cell4 false = FlagState.ERR := rfl

/-- E.3 analogue under the corrected predicate: gated rule still OK. -/
theorem thm_E3_gated_repair_cell2' :
    stepFlagStationary' cell1 cell2 cell3 true = FlagState.OK := rfl

theorem thm_E3_gated_repair_cell3' :
    stepFlagStationary' cell2 cell3 cell4 true = FlagState.OK := rfl

-- ============================================================================
-- 2. M4 CORE: BINARY-COUNTER EXHAUSTION (S2 §7B Lemma M4)
-- ============================================================================

/-- Little-endian integer of an assignment v : Fin n → Bool,
    int(v) = Σ_j v_j · 2^j, defined recursively (bit 0 + 2 · tail). -/
def intOf : {n : Nat} → (Fin n → Bool) → Nat
  | 0, _ => 0
  | _ + 1, v => (if v 0 then 1 else 0) + 2 * intOf (Fin.tail v)

/-- Binary increment (little-endian; carry propagates upward). -/
def inc : {n : Nat} → (Fin n → Bool) → (Fin n → Bool)
  | 0, v => v
  | _ + 1, v => if v 0 then Fin.cons false (inc (Fin.tail v))
                else Fin.cons true (Fin.tail v)

/-- Iterated increment: assignment after r counter steps. -/
def iterInc {n : Nat} (r : Nat) (v : Fin n → Bool) : Fin n → Bool :=
  match r with
  | 0 => v
  | r + 1 => iterInc r (inc v)

def zeroAssign (n : Nat) : Fin n → Bool := fun _ => false

theorem intOf_zero (n : Nat) : intOf (zeroAssign n) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    show (if zeroAssign (n + 1) 0 then 1 else 0) + 2 * intOf (Fin.tail (zeroAssign (n + 1))) = 0
    have htail : Fin.tail (zeroAssign (n + 1)) = zeroAssign n := by
      funext i; rfl
    rw [htail, ih]
    rfl

/-- intOf on a cons: bit₀ + 2 · intOf tail. -/
theorem intOf_cons {n : Nat} (b : Bool) (w : Fin n → Bool) :
    intOf (Fin.cons b w) = (if b then 1 else 0) + 2 * intOf w := by
  show (if (Fin.cons b w : Fin (n + 1) → Bool) 0 then 1 else 0)
      + 2 * intOf (Fin.tail (Fin.cons b w : Fin (n + 1) → Bool)) = _
  rw [Fin.cons_zero, Fin.tail_cons]

/-- intOf is bounded by 2^n (assignments form a finite counter). -/
theorem intOf_lt {n : Nat} (v : Fin n → Bool) : intOf v < 2 ^ n := by
  induction n with
  | zero => simp [intOf]
  | succ n ih =>
    show (if v 0 then 1 else 0) + 2 * intOf (Fin.tail v) < 2 ^ (n + 1)
    have h := ih (Fin.tail v)
    have h2 : (2 : Nat) ^ (n + 1) = 2 * 2 ^ n := by ring
    by_cases h0 : v 0 = true <;> simp [h0] <;> omega

/-- One increment adds exactly 1 to intOf, below the counter maximum. -/
theorem intOf_inc {n : Nat} (v : Fin n → Bool) (hv : intOf v < 2 ^ n - 1) :
    intOf (inc v) = intOf v + 1 := by
  induction n with
  | zero => simp [intOf] at hv
  | succ n ih =>
    by_cases h0 : v 0 = true
    · -- carry case
      have hsplit : intOf v = 1 + 2 * intOf (Fin.tail v) := by
        show (if v 0 then 1 else 0) + 2 * intOf (Fin.tail v) = _
        rw [h0]; simp
      have htail_lt : intOf (Fin.tail v) < 2 ^ n - 1 := by
        have hlt := intOf_lt (Fin.tail v)
        have h2 : (2 : Nat) ^ (n + 1) = 2 * 2 ^ n := by ring
        omega
      have hinc_tail := ih (Fin.tail v) htail_lt
      have hincv : intOf (inc v) = 2 * intOf (inc (Fin.tail v)) := by
        show intOf (if v 0 then Fin.cons false (inc (Fin.tail v))
                    else Fin.cons true (Fin.tail v)) = _
        rw [h0]
        simp [intOf_cons]
      rw [hincv, hinc_tail, hsplit]
      omega
    · -- no-carry case
      have h0' : v 0 = false := by
        cases h : v 0 with
        | true => exact absurd h h0
        | false => rfl
      have hsplit : intOf v = 2 * intOf (Fin.tail v) := by
        show (if v 0 then 1 else 0) + 2 * intOf (Fin.tail v) = _
        rw [h0']; simp
      have hincv : intOf (inc v) = 1 + 2 * intOf (Fin.tail v) := by
        show intOf (if v 0 then Fin.cons false (inc (Fin.tail v))
                    else Fin.cons true (Fin.tail v)) = _
        rw [h0']
        simp [intOf_cons]
      rw [hincv, hsplit]
      omega

/-- The counter visits assignments in intOf order: after r steps from
    zero, intOf = r, for r < 2^n. (The exhaustion induction of M4.) -/
theorem intOf_iterInc_zero {n : Nat} :
    ∀ r : Nat, r < 2 ^ n → intOf (iterInc r (zeroAssign n)) = r := by
  intro r
  induction r with
  | zero => intro _; exact intOf_zero n
  | succ r ih =>
    intro hr
    have hr' : r < 2 ^ n := by omega
    have hstep_gen : ∀ (r : Nat) (v : Fin n → Bool),
        iterInc (r + 1) v = inc (iterInc r v) := by
      intro r
      induction r with
      | zero => intro v; rfl
      | succ r ih =>
        intro v
        show iterInc (r + 1) (inc v) = inc (iterInc (r + 1) v)
        rw [ih (inc v)]
        congr 1
    rw [hstep_gen r (zeroAssign n)]
    have hiv : intOf (iterInc r (zeroAssign n)) = r := ih hr'
    have hlt : intOf (iterInc r (zeroAssign n)) < 2 ^ n - 1 := by
      rw [hiv]
      have h2 : 0 < 2 ^ n := by positivity
      omega
    rw [intOf_inc _ hlt, hiv]

/-- intOf is injective: an assignment is recovered from its integer. -/
theorem intOf_inj : ∀ {n : Nat} (u v : Fin n → Bool), intOf u = intOf v → u = v := by
  intro n
  induction n with
  | zero =>
    intro u v _
    funext j
    exact j.elim0
  | succ n ih =>
    intro u v h
    have hu : intOf u = (if u 0 then 1 else 0) + 2 * intOf (Fin.tail u) := rfl
    have hv : intOf v = (if v 0 then 1 else 0) + 2 * intOf (Fin.tail v) := rfl
    rw [hu, hv] at h
    have hbit : u 0 = v 0 := by
      have hmod := congrArg (· % 2) h
      cases hu0 : u 0 <;> cases hv0 : v 0 <;> simp [hu0, hv0] at hmod ⊢
    have htail : intOf (Fin.tail u) = intOf (Fin.tail v) := by
      have hdiv := congrArg (· / 2) h
      cases hu0 : u 0 <;> cases hv0 : v 0 <;> simp [hu0, hv0] at hdiv ⊢ <;> omega
    have htail_eq : Fin.tail u = Fin.tail v := ih _ _ htail
    funext j
    by_cases hj : j.val = 0
    · have hj0 : j = 0 := by
        apply Fin.ext
        simp [hj]
      rw [hj0, hbit]
    · have h2 := congrFun htail_eq ⟨j.val - 1, by omega⟩
      simp only [Fin.tail] at h2
      have hju : (⟨j.val - 1, by omega⟩ : Fin n).succ = j := by
        apply Fin.ext
        simp
        omega
      rw [hju] at h2
      exact h2

/-- Every assignment is reached by the counter (exhaustion). -/
theorem counter_exhausts {n : Nat} (v : Fin n → Bool) :
    ∃ r : Nat, r < 2 ^ n ∧ iterInc r (zeroAssign n) = v ∧ intOf v = r := by
  refine ⟨intOf v, intOf_lt v, ?_, rfl⟩
  apply intOf_inj
  exact intOf_iterInc_zero _ (intOf_lt v)

/-- Least-witness reach (M4's conclusion shape): if P is satisfiable,
    the counter reaches a satisfying assignment, and the first one it
    reaches has minimal intOf among satisfying assignments. -/
theorem counter_least_witness {n : Nat} (P : (Fin n → Bool) → Prop)
    [DecidablePred P] (hsat : ∃ v, P v) :
    ∃ r : Nat, r < 2 ^ n ∧ P (iterInc r (zeroAssign n)) ∧
      ∀ s : Nat, s < r → ¬ P (iterInc s (zeroAssign n)) := by
  obtain ⟨v₀, hv₀⟩ := hsat
  have hex : ∃ v, P v ∧ ∀ w, P w → intOf v ≤ intOf w := by
    have hgen : ∀ k : Nat, ∀ v₀ : Fin n → Bool, intOf v₀ ≤ k → P v₀ →
        ∃ v, P v ∧ ∀ w, P w → intOf v ≤ intOf w := by
      intro k
      induction k with
      | zero =>
        intro v₀ hk hv₀
        refine ⟨v₀, hv₀, fun w _ => ?_⟩
        omega
      | succ k ih =>
        intro v₀ hk hv₀
        by_cases hmin : ∀ w, P w → intOf v₀ ≤ intOf w
        · exact ⟨v₀, hv₀, hmin⟩
        · have hex2 : ∃ w, P w ∧ intOf w < intOf v₀ := by
            by_contra hc
            apply hmin
            intro w hw
            by_contra hlt
            exact hc ⟨w, hw, by omega⟩
          obtain ⟨w, hw, hlt⟩ := hex2
          exact ih w (by omega) hw
    exact hgen (intOf v₀) v₀ (Nat.le_refl _) hv₀
  obtain ⟨v, hv, hmin⟩ := hex
  obtain ⟨r, hr, hreach, hint⟩ := counter_exhausts v
  refine ⟨r, hr, by rw [hreach]; exact hv, ?_⟩
  intro s hs hPs
  have h1 : intOf (iterInc s (zeroAssign n)) = s := intOf_iterInc_zero s (by omega)
  have h2 := hmin (iterInc s (zeroAssign n)) hPs
  rw [h1] at h2
  omega

-- ============================================================================
-- 3. L_SEMANTIC CORE: QUANTIFIER-TREE EVALUATION (S1 §7 P(d))
-- ============================================================================

inductive Quant where
  | all | ex
  deriving DecidableEq, Repr

/-- Semantics of a quantified formula over n variables: qs is the
    quantifier prefix (length ≤ n), ψ the matrix predicate on full
    assignments. semQ qs ψ d a = value of Q_d x_d … ψ(a with x_d..). -/
def semQ : List Quant → ((Nat → Bool) → Prop) → (Nat → Bool) → Prop
  | [], ψ, a => ψ a
  | Quant.all :: qs, ψ, a => ∀ b : Bool, semQ qs ψ (fun i => if i = 0 then b else a (i - 1))
  | Quant.ex :: qs, ψ, a => ∃ b : Bool, semQ qs ψ (fun i => if i = 0 then b else a (i - 1))

/-- The machine's recursive evaluation (backtracking over the
    quantifier tree): evalQ computes the same recursion returning Bool,
    given a decidable matrix. -/
def evalQ : List Quant → ((Nat → Bool) → Bool) → (Nat → Bool) → Bool
  | [], ψ, a => ψ a
  | Quant.all :: qs, ψ, a =>
      evalQ qs ψ (fun i => if i = 0 then false else a (i - 1)) &&
      evalQ qs ψ (fun i => if i = 0 then true else a (i - 1))
  | Quant.ex :: qs, ψ, a =>
      evalQ qs ψ (fun i => if i = 0 then false else a (i - 1)) ||
      evalQ qs ψ (fun i => if i = 0 then true else a (i - 1))

/-- L_semantic core (P(d) induction): recursive evaluation agrees with
    the ∀/∃ semantics at every depth. -/
theorem evalQ_correct (qs : List Quant) (ψ : (Nat → Bool) → Bool)
    (a : Nat → Bool) :
    evalQ qs ψ a = true ↔ semQ qs (fun x => ψ x = true) a := by
  induction qs generalizing a with
  | nil => exact Iff.rfl
  | cons q qs ih =>
    cases q with
    | all =>
      simp only [evalQ, semQ]
      constructor
      · intro h b
        have h' := Bool.and_eq_true_iff.mp h
        cases b with
        | false => exact (ih _).mp h'.1
        | true => exact (ih _).mp h'.2
      · intro h
        apply Bool.and_eq_true_iff.mpr
        exact ⟨(ih _).mpr (h false), (ih _).mpr (h true)⟩
    | ex =>
      simp only [evalQ, semQ]
      constructor
      · intro h
        have h' := Bool.or_eq_true_iff.mp h
        cases h' with
        | inl h1 => exact ⟨false, (ih _).mp h1⟩
        | inr h2 => exact ⟨true, (ih _).mp h2⟩
      · intro h
        obtain ⟨b, hb⟩ := h
        apply Bool.or_eq_true_iff.mpr
        cases b with
        | false => exact Or.inl ((ih _).mpr hb)
        | true => exact Or.inr ((ih _).mpr hb)

/-- Quantifier-prefix congruence (the formal core of the Tseitin step in
    Theorem 4.3's hardness chain): pointwise-equivalent matrices give
    equivalent quantified formulas under any prefix. Tseitin supplies
    φ(x) ↔ ∃y·ψ(x,y) pointwise with ψ in CNF; appending the ∃y block
    innermost preserves truth by this congruence applied at the matrix. -/
theorem semQ_congr (qs : List Quant) {ψ ψ' : (Nat → Bool) → Prop}
    (h : ∀ a, ψ a ↔ ψ' a) (a : Nat → Bool) :
    semQ qs ψ a ↔ semQ qs ψ' a := by
  induction qs generalizing a with
  | nil => exact h a
  | cons q qs ih =>
    cases q with
    | all =>
      constructor
      · intro hall b; exact (ih _).mp (hall b)
      · intro hall b; exact (ih _).mpr (hall b)
    | ex =>
      constructor
      · rintro ⟨b, hb⟩; exact ⟨b, (ih _).mp hb⟩
      · rintro ⟨b, hb⟩; exact ⟨b, (ih _).mpr hb⟩

/-- A clause containing both x and ¬x is true under every assignment
    (the tautology case of Theorem 4.3's edge-case handling: such
    clauses may be dropped without changing truth under any prefix). -/
theorem tautology_clause_true (x : Bool) : (x || !x) = true := by
  cases x <;> rfl

-- ============================================================================
-- 4. TIMING ARITHMETIC (per-assignment bound ⇒ total bound; space)
-- ============================================================================

/-- If each of 2^n counter stages costs at most B steps, the total is
    at most 2^n · B (the accounting shape of S2 §7B M4 / S1 L_term). -/
theorem total_bound {n B : Nat} (cost : Nat → Nat)
    (h : ∀ r, r < 2 ^ n → cost r ≤ B) :
    (List.range (2 ^ n)).foldr (fun r acc => cost r + acc) 0 ≤ 2 ^ n * B := by
  have hgen : ∀ (l : List Nat), (∀ r ∈ l, cost r ≤ B) →
      l.foldr (fun r acc => cost r + acc) 0 ≤ l.length * B := by
    intro l
    induction l with
    | nil => intro _; simp
    | cons r rs ih =>
      intro hl
      simp only [List.foldr_cons, List.length_cons]
      have h1 : cost r ≤ B := hl r (by simp)
      have h2 := ih (fun s hs => hl s (List.mem_cons_of_mem r hs))
      have h3 : (rs.length + 1) * B = B + rs.length * B := by
        rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
      omega
  have := hgen (List.range (2 ^ n)) (fun r hr => h r (List.mem_range.mp hr))
  rwa [List.length_range] at this

/-- Space: a head confined to positions < L uses at most L cells
    (the confinement shape behind Lemma 4.1's polynomial-space bound:
    tape length L = (m+1)(n+1) for M*, stated here abstractly). -/
theorem space_bound {L : Nat} (pos : Nat → Nat) (T : Nat)
    (h : ∀ t, t ≤ T → pos t < L) :
    ∀ t, t ≤ T → pos t + 1 ≤ L := by
  intro t ht
  have := h t ht
  omega

/-- Tape length is polynomial in the input parameters:
    (m+1)(n+1) ≤ (m+n+2)^2, and the M* step bound 2^n·m²·n²
    is 2^n times a polynomial factor bounded by (m·n+1)^2 · 2^n shape —
    recorded as the exact Nat inequalities used in the accounting. -/
theorem tape_length_poly (m n : Nat) : (m + 1) * (n + 1) ≤ (m + n + 2) ^ 2 := by
  have h1 : (m + 1) * (n + 1) ≤ (m + n + 2) * (m + n + 2) := by
    apply Nat.mul_le_mul <;> omega
  calc (m + 1) * (n + 1) ≤ (m + n + 2) * (m + n + 2) := h1
    _ = (m + n + 2) ^ 2 := by ring

theorem mstar_step_factor (m n : Nat) : m ^ 2 * n ^ 2 = (m * n) ^ 2 := by ring

-- ============================================================================
-- 5. CONSTANT IDENTITY + ETH CONTRADICTION SKELETON
-- ============================================================================

/-- The sparsification constant at k = 3: (k/ε)^(3k) = (3/ε)^9 over ℚ.
    (The sourced bound carries an O(·) factor — Calabro 2009 Lemma 10.1:
    f ≤ O(k/ε)^{3k}; the identity here is the exact-arithmetic part.
    The O(·) factor is carried in the Lab record's statement, not hidden.) -/
theorem constant_k3 (ε : ℚ) : ((3 : ℚ) / ε) ^ (3 * 3) = ((3 : ℚ) / ε) ^ 9 := by
  norm_num

/-- α₃(ε) = (8/ε)·lg(128/ε) ≤ 56/ε² for ε ∈ (0,1] (lg = log₂).
    Proof: with t = 1/ε ≥ 1, lg(128t) ≤ 7t, since 128t ≤ 2^(7t):
    2^(7t) = 128·2^(7t−7) and 2^x ≥ 1 + x·ln 2 ≥ 1 + 0.69x gives
    2^(7t−7) ≥ 1 + 0.69(7t−7) ≥ t for t ≥ 1. -/
theorem alpha3_le {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε ≤ 1) :
    (8 / ε) * Real.logb 2 (128 / ε) ≤ 56 / ε ^ 2 := by
  set t : ℝ := 1 / ε with ht
  have ht1 : 1 ≤ t := by
    rw [ht]
    exact one_le_one_div hε0 hε1
  have h128 : (128 : ℝ) * t ≤ 2 ^ (7 * t) := by
    have h1 : (2 : ℝ) ^ (7 * t) = 128 * 2 ^ (7 * t - 7) := by
      rw [show (7 * t : ℝ) = 7 + (7 * t - 7) by ring, Real.rpow_add (by norm_num)]
      norm_num
    have h2 : (1 : ℝ) + (7 * t - 7) * Real.log 2 ≤ 2 ^ (7 * t - 7) := by
      have hexp : Real.exp ((7 * t - 7) * Real.log 2) = 2 ^ (7 * t - 7) := by
        rw [Real.rpow_def_of_pos (by norm_num : (0:ℝ) < 2), mul_comm]
      have h3 := Real.add_one_le_exp ((7 * t - 7) * Real.log 2)
      rw [hexp] at h3
      linarith [h3]
    have hlog2 : (0.69 : ℝ) < Real.log 2 := by
      have := Real.log_two_gt_d9
      linarith
    rw [h1]
    have h4 : (1 : ℝ) + (7 * t - 7) * Real.log 2 ≥ t := by
      have h5 : (7 * t - 7) * Real.log 2 ≥ (7 * t - 7) * 0.69 := by
        apply mul_le_mul_of_nonneg_left (le_of_lt hlog2)
        linarith
      linarith
    calc (128 : ℝ) * t ≤ 128 * (1 + (7 * t - 7) * Real.log 2) := by
          apply mul_le_mul_of_nonneg_left h4 (by norm_num)
      _ ≤ 128 * 2 ^ (7 * t - 7) := by
          apply mul_le_mul_of_nonneg_left h2 (by norm_num)
  have hlg : Real.logb 2 (128 / ε) ≤ 7 * t := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by positivity)]
    calc (128 : ℝ) / ε = 128 * t := by rw [ht]; field_simp
      _ ≤ 2 ^ (7 * t) := h128
  calc (8 / ε) * Real.logb 2 (128 / ε) ≤ (8 / ε) * (7 * t) := by
        apply mul_le_mul_of_nonneg_left hlg (by positivity)
    _ = 56 / ε ^ 2 := by rw [ht]; field_simp; ring

/-- Resolved explicit sparsification bound at k = 3 (Calabro 2009,
    Thm 5.15 / Lemma 5.6 proof chain): C_exp(ε) = 4 + 2α₃ + (32/3)α₃²
    satisfies C_exp(ε) ≤ 2·(3/ε)⁹ for ε ∈ (0,1] — the sourced O(·)
    constant is C₀ = 2, named. The bare (3/ε)⁹ (C₀ = 1) is false at
    ε = 1 (C_exp(1) ≈ 33,566.7 > 19,683). -/
theorem cexp_le {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε ≤ 1) :
    4 + 2 * ((8 / ε) * Real.logb 2 (128 / ε))
      + (32 / 3) * ((8 / ε) * Real.logb 2 (128 / ε)) ^ 2
      ≤ 2 * (3 / ε) ^ 9 := by
  set α : ℝ := (8 / ε) * Real.logb 2 (128 / ε) with hα
  have hαle : α ≤ 56 / ε ^ 2 := alpha3_le hε0 hε1
  have hα0 : 0 ≤ α := by
    rw [hα]
    apply mul_nonneg (by positivity)
    apply Real.logb_nonneg (by norm_num)
    rw [le_div_iff₀ hε0]
    linarith
  set u : ℝ := 1 / ε with hu
  have hu1 : 1 ≤ u := by
    rw [hu]
    exact one_le_one_div hε0 hε1
  have hαu : α ≤ 56 * u ^ 2 := by
    have : (56 : ℝ) / ε ^ 2 = 56 * u ^ 2 := by rw [hu]; field_simp
    rwa [this] at hαle
  have hα2 : α ^ 2 ≤ (56 * u ^ 2) ^ 2 := by
    apply pow_le_pow_left₀ hα0 hαu
  have hpow : ∀ k : ℕ, k ≤ 9 → u ^ k ≤ u ^ 9 := by
    intro k hk
    exact pow_le_pow_right₀ hu1 hk
  have htarget : (2 : ℝ) * (3 / ε) ^ 9 = 39366 * u ^ 9 := by
    rw [hu]
    field_simp
    ring
  rw [htarget]
  have h1 : (4 : ℝ) ≤ 4 * u ^ 9 := by
    have := hpow 0 (by norm_num)
    simp at this
    linarith
  have h2 : 2 * α ≤ 112 * u ^ 9 := by
    have := hpow 2 (by norm_num)
    linarith [hαu]
  have h3 : (32 / 3 : ℝ) * α ^ 2 ≤ 33451 * u ^ 9 := by
    have h4 : (56 * u ^ 2) ^ 2 = 3136 * u ^ 4 := by ring
    have h5 := hpow 4 (by norm_num)
    have h6 : (32 / 3 : ℝ) * α ^ 2 ≤ (32 / 3) * (3136 * u ^ 4) := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      rw [← h4]
      exact hα2
    have h7 : (32 / 3 : ℝ) * (3136 * u ^ 4) ≤ 33451 * u ^ 9 := by
      have hu4 : (0:ℝ) ≤ u ^ 4 := by positivity
      nlinarith [h5, hu4]
    linarith
  linarith

/-- ETH contradiction skeleton (Theorem 5.1's logical shape, ETH as an
    explicit hypothesis). Abstract form: suppose ETH gives a positive
    threshold s₃ such that no 3-SAT solver beats 2^(s₃·n) asymptotically
    (packaged here as: any claimed solver yields some ε < s₃ it would
    need to beat). A predictor handling EVERY finite sparsification
    constant c = C(3, ε) lets ε be chosen below s₃, contradicting ETH.
    Formalised as the pure logic step: from "∀ ε > 0, solver beats
    2^(εn)" and "∃ s₃ > 0, ¬ solver beats 2^(s₃n)" derive False by
    instantiating ε := s₃/2. The analytic content (sparsification,
    overhead accounting) is carried by the conversion hand proof;
    this lemma machine-checks the quantifier step that a single fixed
    c cannot perform. -/
theorem eth_skeleton {Beats : ℚ → Prop}
    (hETH : ∃ s₃ : ℚ, 0 < s₃ ∧ ¬ Beats s₃)
    (hPred : ∀ ε : ℚ, 0 < ε → Beats ε) : False := by
  obtain ⟨s₃, hs₃, hnot⟩ := hETH
  exact hnot (hPred s₃ hs₃)

/-- The ε-choice form used in the conversion: given the predictor for
    every ε > 0 and ETH's s₃, the choice ε = s₃/2 is legitimate
    (0 < s₃/2 < s₃) — the step a single fixed c = C(3, ε₀) cannot make
    when ε₀ ≥ s₃. -/
theorem eth_epsilon_choice {s₃ : ℚ} (hs₃ : 0 < s₃) :
    0 < s₃ / 2 ∧ s₃ / 2 < s₃ := by
  constructor <;> linarith

end EMOCompletion

-- Axiom audit (printed at build time; expected: standard axioms only,
-- several declarations axiom-free).
#print axioms EMOCompletion.ring_windows_valid'
#print axioms EMOCompletion.prop_E2_counterexample_cell2'
#print axioms EMOCompletion.thm_E3_gated_repair_cell2'
#print axioms EMOCompletion.intOf_iterInc_zero
#print axioms EMOCompletion.counter_exhausts
#print axioms EMOCompletion.counter_least_witness
#print axioms EMOCompletion.evalQ_correct
#print axioms EMOCompletion.total_bound
#print axioms EMOCompletion.constant_k3
#print axioms EMOCompletion.alpha3_le
#print axioms EMOCompletion.cexp_le
#print axioms EMOCompletion.semQ_congr
#print axioms EMOCompletion.tautology_clause_true
#print axioms EMOCompletion.eth_skeleton
#print axioms EMOCompletion.intOf_cons
#print axioms EMOCompletion.intOf_inc
#print axioms EMOCompletion.intOf_inj
#print axioms EMOCompletion.space_bound
#print axioms EMOCompletion.tape_length_poly
#print axioms EMOCompletion.mstar_step_factor
#print axioms EMOCompletion.eth_epsilon_choice

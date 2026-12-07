/-
  RECONSTRUCTION — 25 November 2026.
  The original EMO_Stage1_and_CA.lean is missing from Drive. This file was REMADE
  on 25 November 2026 by extracting it verbatim from Framework Development v0.19,
  Listing M3.1 (Doc element 280, 6,302 characters), under Jake Riley's authorisation
  to remake what cannot be found. It is a reconstruction, not the original file:
  if the original is found on the author's phone or computer, the original replaces
  this file. Nothing below the reconstruction notice has been altered, except that
  vertical-tab characters (\x0b) in the Doc listing have been replaced by newlines.

  ERRATUM E-EMO-08 (kept verbatim, not silently corrected): `validBndTriple`
  lists (R, L, R) as its sixth triple, as printed in v0.19. Foundational Theory
  section 6.3 and the D8 construction-vs-embedding verification of 25 November
  2026 both give the sixth triple as (L, I, R), and the package embedding agrees.
  The (R, L, R) entry here is therefore flagged, not fixed: it is the v0.19
  listing as printed. `stepFlagStationary` checks only V1/V2/V3 (flag computation
  only); there is no V4 check in this file.

  COMPILE STATUS — 25 November 2026: this file elaborates cleanly under
  Lean 4.36.0 (leanprover/lean4:v4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9),
  exit code 0, no errors, no warnings, no `sorry`, no `axiom`, no `admit`.
  That settles the v0.19 open item "Lean compiler execution is OPEN" for this
  module: the Stage 1 and Stage 3 proofs it contains are kernel-checked as
  written. (The file contains definitions and proofs only; it is not a
  verification of the CA embedding in Paper A section 3 — that is D8.)

  EMO_Stage1_and_CA.lean
  External Mathematical Observer (EMO) — Candidate v0.19 Formal Verification Module
  Target: Lean 4 (Core library only; zero external Mathlib dependencies required)
  Contents:
    1. Stage 1 Deterministic Compatibility (L1), Composition (L2), Fibre Consistency (L3),
       and Deterministic Quotient Descent (L3b-Det) — Complete Proofs.
    2. Stage 3 Six-Cell Ring Counterexample (Proposition E.2 / v0.17 Correction J.3(c))
       and v0.18 Boundary-Gated Rule Repair (Theorem E.3 / J.3c-Rep) — Kernel-Decidable Proofs.
-/

namespace EMO

-- ============================================================================
-- PART 1: STAGE 1 FOUNDATIONAL COMPATIBILITY (L1, L2, L3, L3b-Det)
-- ============================================================================

/-- Exact deterministic compatibility (L1 commuting condition):
    evolving in X via Phi then representing via rho equals representing via rho then evolving in Omega via F. -/
def ExactCompat {X Ω : Type} (ρ : X → Ω) (Φ : X → X) (F : Ω → Ω) : Prop :=
  ∀ x : X, ρ (Φ x) = F (ρ x)

/-- Fibre consistency (L3 strong lumpability in the deterministic Dirac regime):
    states in the same rho-fibre map to the same represented successor. -/
def FibreConsistent {X Ω : Type} (ρ : X → Ω) (Φ : X → X) : Prop :=
  ∀ x₁ x₂ : X, ρ x₁ = ρ x₂ → ρ (Φ x₁) = ρ (Φ x₂)

/-- Theorem L2 (Composition of Exact Compatibility):
    If (Phi_1, F_1) and (Phi_2, F_2) are compatible with rho, then their composition is compatible with rho. -/
theorem L2_composition {X Ω : Type} (ρ : X → Ω)
    (Φ₁ Φ₂ : X → X) (F₁ F₂ : Ω → Ω)
    (h₁ : ExactCompat ρ Φ₁ F₁) (h₂ : ExactCompat ρ Φ₂ F₂) :
    ExactCompat ρ (fun x => Φ₂ (Φ₁ x)) (fun ω => F₂ (F₁ ω)) := by
  intro x
  rw [h₂ (Φ₁ x), h₁ x]

/-- Theorem L3 (Exact Compatibility implies Fibre Consistency):
    If ExactCompat holds for (rho, Phi, F), then Phi is fibre-consistent with respect to rho. -/
theorem L3_fibre_consistency {X Ω : Type} (ρ : X → Ω) (Φ : X → X) (F : Ω → Ω)
    (h : ExactCompat ρ Φ F) : FibreConsistent ρ Φ := by
  intro x₁ x₂ h_eq
  rw [h x₁, h x₂, h_eq]

/-- Theorem L3b-Det (Quotient Descent via Right-Inverse Section):
    If Phi is fibre-consistent with respect to rho and sigma : Omega -> X is a section (rho (sigma omega) = omega)
    on a surjective representation, then F_hat(omega) := rho(Phi(sigma(omega))) is exactly compatible with Phi. -/
theorem L3b_quotient_descent {X Ω : Type} (ρ : X → Ω) (Φ : X → X) (ς : Ω → X)
    (h_sec : ∀ ω : Ω, ρ (ς ω) = ω)
    (h_fib : FibreConsistent ρ Φ) :
    ExactCompat ρ Φ (fun ω => ρ (Φ (ς ω))) := by
  intro x
  apply h_fib
  exact Eq.symm (h_sec (ρ x))

-- ============================================================================
-- PART 2: STAGE 3 CELLULAR AUTOMATON J.3(c) COUNTEREXAMPLE & v0.18 REPAIR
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

def validBndTriple (b_m1 b_0 b_p1 : BoundaryMarker) : Bool :=
  match b_m1, b_0, b_p1 with
  | BoundaryMarker.INT, BoundaryMarker.INT, BoundaryMarker.INT => true
  | BoundaryMarker.R,   BoundaryMarker.L,   BoundaryMarker.INT => true
  | BoundaryMarker.L,   BoundaryMarker.INT, BoundaryMarker.INT => true
  | BoundaryMarker.INT, BoundaryMarker.INT, BoundaryMarker.R   => true
  | BoundaryMarker.INT, BoundaryMarker.R,   BoundaryMarker.L   => true
  | BoundaryMarker.R,   BoundaryMarker.L,   BoundaryMarker.R   => true
  | _, _, _ => false

/-- Ungated V2 Head Count (v0.16 rule phi* / phi+): counts heads across all 3 cells in window. -/
def headCountUngated (u_m1 u_0 u_p1 : CellState) : Nat :=
  isHead u_m1.head + isHead u_0.head + isHead u_p1.head

/-- Boundary-Gated V2 Head Count (v0.18 rule phi^sep): masks neighbours across (R, L) interface. -/
def headCountGated (u_m1 u_0 u_p1 : CellState) : Nat :=
  let c_left  := if u_m1.bnd == BoundaryMarker.R && u_0.bnd == BoundaryMarker.L then 0 else isHead u_m1.head
  let c_right := if u_0.bnd == BoundaryMarker.R && u_p1.bnd == BoundaryMarker.L then 0 else isHead u_p1.head
  c_left + isHead u_0.head + c_right

def stepFlagStationary (u_m1 u_0 u_p1 : CellState) (gated : Bool) : FlagState :=
  let v1 := u_m1.flag != FlagState.ERR && u_0.flag != FlagState.ERR && u_p1.flag != FlagState.ERR
  let h_cnt := if gated then headCountGated u_m1 u_0 u_p1 else headCountUngated u_m1 u_0 u_p1
  let v2 := decide (h_cnt ≤ 1)
  let v3 := validBndTriple u_m1.bnd u_0.bnd u_p1.bnd
  if v1 && v2 && v3 then FlagState.OK else FlagState.ERR

-- The v0.17 Six-Cell Ring Counterexample Configuration: (L, I, R, L, I, R) with heads at cells 2 and 3
def cell0 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.L⟩
def cell1 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.INT⟩
def cell2 : CellState := ⟨false, HeadState.q0,   FlagState.OK, BoundaryMarker.R⟩
def cell3 : CellState := ⟨false, HeadState.q0,   FlagState.OK, BoundaryMarker.L⟩
def cell4 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.INT⟩
def cell5 : CellState := ⟨false, HeadState.none, FlagState.OK, BoundaryMarker.R⟩

/-- Proposition E.2 (Formal Refutation of Ungated J.3(c)):
    At cell 2 (and cell 3), the ungated rule detects 2 heads across (R, L) and latches ERR. -/
theorem prop_E2_counterexample_cell2 :
    stepFlagStationary cell1 cell2 cell3 false = FlagState.ERR := rfl

theorem prop_E2_counterexample_cell3 :
    stepFlagStationary cell2 cell3 cell4 false = FlagState.ERR := rfl

/-- Theorem E.3 (Formal Verification of Boundary-Gated Rule phi^sep on the 6-cell boundary):
    Under boundary gating, cells 2 and 3 mask the cross-boundary neighbour and remain OK. -/
theorem thm_E3_gated_repair_cell2 :
    stepFlagStationary cell1 cell2 cell3 true = FlagState.OK := rfl

theorem thm_E3_gated_repair_cell3 :
    stepFlagStationary cell2 cell3 cell4 true = FlagState.OK := rfl

end EMO


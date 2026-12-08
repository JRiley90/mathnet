import EMO_Tables_Bridge
import EMO_Tables_Bridge_MSat
import EMO_Completion_Cores

/-!
# EMO table formalisation — connection layer

This file connects the full-table formalisation (`EMO_Tables.lean`,
`EMO_Tables_Bridge.lean`, `EMO_Tables_Bridge_MSat.lean`) to the abstract
cores in `EMO_Completion_Cores.lean`, and packages the trace-level
consequences the hand proofs use:

* `MStar.phiM_err_free`: on every trace from an invariant configuration,
  every step keeps at most one mark of each kind and uses a row that is
  not dangerous at the current abstract node — the φ_M ERR-freedom
  property in trace form.
* `MStar.stepR_eq_step` / `MStar.stepRN_eq_stepN`: the §3 prose rule
  (`rule_identity`) lifted to the step semantics (D8 at semantics level).
* `MStar.btat_combine` + `MStar.evalQ_cons_combine`: the BTAT rows
  compute exactly the cons-case combine of `EMOCompletion.evalQ`
  (`||` for ∃, `&&` for ∀), whose correctness is
  `EMOCompletion.evalQ_correct`.
* `MSat.msat_mark_discipline`: trace form of the M_SAT mark discipline
  (≤1 of each mark bit, σ⊆d co-location, non-dangerous step rows).
* `MSat.msat_sync_discharges`: the FINDA/ENDCMP/FINDB synchronisation
  facts in trace form; `MSat.msat_step_discharge`: every step's row
  satisfies the twelve read-kind/move discharge facts.

Scope boundary (stated plainly): this file does **not** prove that the
machine's sweeps reach BTAT with the correct child values, nor
halting/ACC–REJ correctness on encoded inputs. That positional
induction over concrete configurations remains with the hand proofs,
supported here by the kernel-checked table facts and by
`EMOCompletion.evalQ_correct` at the abstract level.
-/

namespace EMOTables

namespace MStar

/-- φ_M ERR-freedom, trace form: from an invariant configuration, every
    step keeps at most one mark of each kind, and the row it uses is not
    dangerous at the current abstract node. -/
theorem phiM_err_free {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c c' : Config}
    (h : stepN n c₀ = some c) (h' : step c = some c') :
    (∀ k, countMark k c'.tape ≤ 1) ∧
    ∃ r ∈ table, r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      dangerous (c.state, vecOf c.tape) r = false ∧
      c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨r, hr, hr1, hr2, hc'state, hc'tape, -, -, -, hcounts⟩ :=
    step_facts hI h'
  exact ⟨hcounts, r, hr, hr1, hr2, R2_no_dangerous_rows _ hI.1 _ hr,
    hc'state, hc'tape⟩

/-- φ_M ERR-freedom from an unmarked initial tape. -/
theorem phiM_err_free_initial {tape : List Sym} {head : Nat}
    (h : ∀ y ∈ tape, y.mark = false) {n : Nat} {c c' : Config}
    (hn : stepN n ⟨State.START, tape, head⟩ = some c)
    (h' : step c = some c') :
    (∀ k, countMark k c'.tape ≤ 1) ∧
    ∃ r ∈ table, r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      dangerous (c.state, vecOf c.tape) r = false ∧
      c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 :=
  phiM_err_free (inv_initial h) hn h'

/-- One step driven by the §3 prose rule instead of the table lookup. -/
def stepR (c : Config) : Option Config :=
  match c.tape[c.head]? with
  | none => none
  | some y =>
    match rule c.state y with
    | none => none
    | some (s', w, mv) =>
      if 0 ≤ (c.head : Int) + mv.delta ∧
          (c.head : Int) + mv.delta < c.tape.length then
        some ⟨s', c.tape.set c.head w, ((c.head : Int) + mv.delta).toNat⟩
      else none

/-- D8 at semantics level: the rule-driven step is the table-driven step. -/
theorem stepR_eq_step (c : Config) : stepR c = step c := by
  unfold stepR step
  cases h : c.tape[c.head]? with
  | none => rfl
  | some y =>
    simp only [rule_identity]
    rfl

/-- Iterated rule-driven steps. -/
def stepRN : Nat → Config → Option Config
  | 0, c => some c
  | n + 1, c => (stepRN n c).bind stepR

/-- Rule-driven and table-driven runs agree at every length. -/
theorem stepRN_eq_stepN : ∀ (n : Nat) (c : Config), stepRN n c = stepN n c := by
  intro n
  induction n with
  | zero => intro c; rfl
  | succ n ih =>
    intro c
    simp only [stepRN, stepN, ih]
    congr 1
    funext c'
    exact stepR_eq_step c'

/-- The BTAT combine: `||` under ∃, `&&` under ∀. -/
def combine (q : Q) (a v : Bool) : Bool :=
  match q with | .E => a || v | .A => a && v

/-- Map the table's quantifier tag to the abstract evaluator's. -/
def quantOf (q : Q) : EMOCompletion.Quant :=
  match q with | .E => .ex | .A => .all

/-- The abstract evaluator's cons case is the BTAT combine of its two
    child evaluations. -/
theorem evalQ_cons_combine (q : Q) (qs : List EMOCompletion.Quant)
    (ψ : (Nat → Bool) → Bool) (a : Nat → Bool) :
    EMOCompletion.evalQ (quantOf q :: qs) ψ a =
      combine q
        (EMOCompletion.evalQ qs ψ (fun i => if i = 0 then false else a (i - 1)))
        (EMOCompletion.evalQ qs ψ (fun i => if i = 0 then true else a (i - 1))) := by
  cases q <;> simp [EMOCompletion.evalQ, quantOf, combine]

/-- The BTAT combine step, stated through `combine`. -/
theorem btat_combine (v : Bool) (q : Q) (a m : Bool) :
    lookup (.BTAT v) (.V q false true a m) =
      some (.BTAT (combine q a v), .V q false true a m, .left) :=
  btat_combine_step v q a m

/-- The BTAT root step, stated through `combine`. -/
theorem btat_combine_root' (v : Bool) (q : Q) (a m : Bool) :
    lookup (.BTAT v) (.V q true true a m) =
      some ((if combine q a v then .ACC else .REJ), .V q true true a m, .stay) :=
  btat_combine_root v q a m

/-- `combine` is true exactly under the corresponding quantifier
    condition on its two child values. -/
theorem combine_true_iff (q : Q) (a v : Bool) :
    combine q a v = true ↔
      (match q with
       | .E => a = true ∨ v = true
       | .A => a = true ∧ v = true) := by
  cases q <;> cases a <;> cases v <;> simp [combine]

/-- The combine-level correctness inherited from the abstract core:
    one cons step of `evalQ` (i.e. one BTAT combine of correct child
    values) agrees with the ∀/∃ semantics. -/
theorem evalQ_combine_correct (q : Q) (qs : List EMOCompletion.Quant)
    (ψ : (Nat → Bool) → Bool) (a : Nat → Bool) :
    EMOCompletion.evalQ (quantOf q :: qs) ψ a = true ↔
      EMOCompletion.semQ (quantOf q :: qs) (fun x => ψ x = true) a :=
  EMOCompletion.evalQ_correct _ _ _

end MStar

namespace MSat

/-- M_SAT mark discipline, trace form: every step keeps at most one of
    each mark bit, preserves σ⊆d co-location, and uses a row that is
    not dangerous at the current abstract node. -/
theorem msat_mark_discipline {c₀ : Config} (h₀ : Inv c₀) {n : Nat}
    {c c' : Config} (h : stepN n c₀ = some c) (h' : step c = some c') :
    (∀ b, countBit b c'.tape ≤ 1) ∧
    (∀ y ∈ c'.tape, markBit 3 y = true → markBit 2 y = true) ∧
    ∃ r ∈ table, r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      dangerous (c.state, vecOf4 c.tape) r = false ∧
      c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨r, hr, hr1, hr2, hc'state, hc'tape, -, -, -, hcounts, hcoloc⟩ :=
    step_facts hI h'
  exact ⟨hcounts, hcoloc, r, hr, hr1, hr2, R_no_dangerous_rows _ hI.1 _ hr,
    hc'state, hc'tape⟩

/-- The synchronisation discharges in trace form: at FINDA (base 5) all
    three marks β/α/d are present; at ENDCMP (base 9) β and α are
    absent; at FINDB (base 7) β is present. -/
theorem msat_sync_discharges {c₀ : Config} (h₀ : Inv c₀) {n : Nat}
    {c : Config} (h : stepN n c₀ = some c) :
    (baseOf c.state = 5 →
      (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 0 y = true) ∧
      (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 1 y = true) ∧
      (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 2 y = true)) ∧
    (baseOf c.state = 9 →
      (∀ y ∈ c.tape, markBit 0 y = false) ∧
        ∀ y ∈ c.tape, markBit 1 y = false) ∧
    (baseOf c.state = 7 →
      ∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 0 y = true) :=
  ⟨fun hb => finda_sync_trace h₀ h hb, fun hb => endcmp_trace h₀ h hb,
   fun hb => findb_beta_trace h₀ h hb⟩

/-- Every step's row satisfies the twelve read-kind/move discharge
    facts (`discharge_all`). -/
theorem msat_step_discharge {c₀ : Config} (h₀ : Inv c₀) {n : Nat}
    {c c' : Config} (h : stepN n c₀ = some c) (h' : step c = some c') :
    ∃ r ∈ table, c.tape[c.head]? = some r.2.1 ∧
      (baseOf r.1 = 3 → r.2.1.kind = 1) ∧
      (baseOf r.1 = 13 → r.2.1.kind = 4 ∨
        (r.2.1.kind = 0 ∧ markBit 0 r.2.1 = false)) ∧
      (baseOf r.1 = 17 → r.2.1.kind = 4 ∨ r.2.1.kind = 0 ∨
        r.2.1.kind = 3) ∧
      (baseOf r.1 = 1 → r.2.1.kind = 6 ∨ r.2.1.kind = 5 ∨
        r.2.1.kind = 2) ∧
      (baseOf r.1 = 12 → r.2.1.kind = 6 ∨ r.2.1.kind = 5 ∨
        (r.2.1.kind = 2 ∧ markBit 2 r.2.1 = false)) ∧
      (baseOf r.1 = 11 → r.2.1.kind = 1 ∨ r.2.1.kind = 5 ∨
        (r.2.1.kind = 2 ∧ markBit 2 r.2.1 = false)) ∧
      (baseOf r.1 = 8 → r.2.1.kind = 0 ∧ markBit 0 r.2.1 = false) ∧
      (baseOf r.1 = 15 → r.2.1.kind = 1 ∧ markBit 1 r.2.1 = false) ∧
      (baseOf r.1 = 2 → r.2.1.kind = 2 ∧ markBit 2 r.2.1 = true) ∧
      (baseOf r.1 = 9 → r.2.1.kind = 3 ∧ r.2.2.2.2 = Move.right) ∧
      (baseOf r.1 = 13 → r.2.1.kind = 4 → r.2.2.2.2 = Move.stay) ∧
      (baseOf r.1 = 17 → r.2.1.kind = 4 → r.2.2.2.2 = Move.stay) := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨r, hr, -, hr2, -, -, -, -, -, -, -⟩ := step_facts hI h'
  exact ⟨r, hr, hr2, discharge_all r hr⟩

end MSat

end EMOTables

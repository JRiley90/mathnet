import EMO_Tables

namespace EMOTables

namespace MStar

-- ============================================================================
-- Part B: concrete semantics and the bridge to the fixpoint
-- ============================================================================

theorem find?_mem {α : Type} {p : α → Bool} :
    ∀ {l : List α} {a : α}, l.find? p = some a → a ∈ l := by
  intro l
  induction l with
  | nil => intro a h; simp at h
  | cons b l ih =>
    intro a h
    cases hpb : p b with
    | true =>
      simp [List.find?_cons, hpb] at h
      rw [← h]; exact List.Mem.head l
    | false =>
      simp [List.find?_cons, hpb] at h
      exact List.Mem.tail b (ih h)

/-- Structured table lookup. -/
def lookup (s : State) (y : Sym) : Option (State × Sym × Move) :=
  (table.find? fun r => decide (r.1 = s ∧ r.2.1 = y)).map
    fun r => (r.2.2.1, r.2.2.2.1, r.2.2.2.2)

theorem find?_eq_none_forall {α : Type} {p : α → Bool} {l : List α} :
    l.find? p = none → ∀ x ∈ l, p x = false := by
  induction l with
  | nil => intro _ x hx; simp at hx
  | cons a l ih =>
    intro h x hx
    cases hpa : p a with
    | true => simp [List.find?_cons, hpa] at h
    | false =>
      have h' : l.find? p = none := by
        simpa [List.find?_cons, hpa] using h
      cases hx with
      | head => exact hpa
      | tail _ hx => exact ih h' x hx

theorem lookup_mem {s : State} {y : Sym} {s' : State} {w : Sym} {mv : Move} :
    lookup s y = some (s', w, mv) → (s, y, s', w, mv) ∈ table := by
  intro h
  unfold lookup at h
  cases hf : table.find? (fun r => decide (r.1 = s ∧ r.2.1 = y)) with
  | none =>
    rw [hf] at h
    cases h
  | some r =>
    simp only [hf, Option.map_some, Option.some.injEq] at h
    have hmem : r ∈ table := find?_mem hf
    have hcond : r.1 = s ∧ r.2.1 = y := by
      have := List.find?_some hf
      simpa using this
    have hr_eq : r = (s, y, s', w, mv) := by
      obtain ⟨a, b, c, d, e⟩ := r
      simp only [Prod.mk.injEq] at h ⊢
      exact ⟨hcond.1, hcond.2, h.1, h.2.1, h.2.2⟩
    rwa [hr_eq] at hmem

theorem lookup_of_mem {s : State} {y : Sym} {s' : State} {w : Sym} {mv : Move} :
    (s, y, s', w, mv) ∈ table → lookup s y = some (s', w, mv) := by
  intro h
  unfold lookup
  cases hf : table.find? (fun r => decide (r.1 = s ∧ r.2.1 = y)) with
  | none =>
    have := find?_eq_none_forall hf _ h
    simp at this
  | some r =>
    have hmem : r ∈ table := find?_mem hf
    have hcond : r.1 = s ∧ r.2.1 = y := by
      have := List.find?_some hf
      simpa using this
    have hr_eq : r = (s, y, s', w, mv) :=
      table_nodup_pairs r hmem _ h hcond.1 hcond.2
    simp [hr_eq]

structure Config where
  state : State
  tape : List Sym
  head : Nat

/-- One TM step; `none` if the head is off-tape, the pair is undefined,
    or the move would leave the tape. -/
def step (c : Config) : Option Config :=
  match c.tape[c.head]? with
  | none => none
  | some y =>
    match lookup c.state y with
    | none => none
    | some (s', w, mv) =>
      if 0 ≤ (c.head : Int) + mv.delta ∧
          (c.head : Int) + mv.delta < c.tape.length then
        some ⟨s', c.tape.set c.head w, ((c.head : Int) + mv.delta).toNat⟩
      else none

def stepN : Nat → Config → Option Config
  | 0, c => some c
  | n + 1, c => (stepN n c).bind step

/-- The mark-count predicate for kind `k`. -/
def markPred (k : Nat) (y : Sym) : Bool := decide (y.kind = k) && y.mark

def countMark (k : Nat) (tape : List Sym) : Nat :=
  tape.countP (markPred k)

def vecOf (tape : List Sym) : Vec :=
  (decide (0 < countMark 0 tape), decide (0 < countMark 1 tape),
   decide (0 < countMark 2 tape))

theorem vecOf_bit (tape : List Sym) {k : Nat} (hk : k < 3) :
    Vec.bit (vecOf tape) k = decide (0 < countMark k tape) := by
  exact nat_lt_three_cases
    (P := fun k => Vec.bit (vecOf tape) k = decide (0 < countMark k tape))
    (by simp [vecOf, Vec.bit]) (by simp [vecOf, Vec.bit])
    (by simp [vecOf, Vec.bit]) k hk

theorem vec_ext {a b : Vec} (h : ∀ k, k < 3 → Vec.bit a k = Vec.bit b k) :
    a = b := by
  obtain ⟨a0, a1, a2⟩ := a
  obtain ⟨b0, b1, b2⟩ := b
  have h0 := h 0 (by omega)
  have h1 := h 1 (by omega)
  have h2 := h 2 (by omega)
  simp only [Vec.bit] at h0 h1 h2
  rw [h0, h1, h2]

theorem bit_setBit_self (v : Vec) {k : Nat} (hk : k < 3) :
    Vec.bit (Vec.setBit v k) k = true := by
  obtain ⟨a, b, c⟩ := v
  exact nat_lt_three_cases
    (P := fun k => Vec.bit (Vec.setBit (a, b, c) k) k = true) rfl rfl rfl k hk

theorem bit_clearBit_self (v : Vec) {k : Nat} (hk : k < 3) :
    Vec.bit (Vec.clearBit v k) k = false := by
  obtain ⟨a, b, c⟩ := v
  exact nat_lt_three_cases
    (P := fun k => Vec.bit (Vec.clearBit (a, b, c) k) k = false) rfl rfl rfl k hk

theorem bit_setBit_ne (v : Vec) {k j : Nat} (hk : k < 3) (hj : j < 3)
    (h : k ≠ j) : Vec.bit (Vec.setBit v j) k = Vec.bit v k := by
  obtain ⟨a, b, c⟩ := v
  exact nat_lt_three_cases
    (P := fun k => ∀ j, j < 3 → k ≠ j → Vec.bit (Vec.setBit (a, b, c) j) k
      = Vec.bit (a, b, c) k)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (0 : Nat) ≠ j → Vec.bit (Vec.setBit (a, b, c) j) 0
        = Vec.bit (a, b, c) 0)
      (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (1 : Nat) ≠ j → Vec.bit (Vec.setBit (a, b, c) j) 1
        = Vec.bit (a, b, c) 1)
      (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (2 : Nat) ≠ j → Vec.bit (Vec.setBit (a, b, c) j) 2
        = Vec.bit (a, b, c) 2)
      (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) j hj h)
    k hk j hj h

theorem bit_clearBit_ne (v : Vec) {k j : Nat} (hk : k < 3) (hj : j < 3)
    (h : k ≠ j) : Vec.bit (Vec.clearBit v j) k = Vec.bit v k := by
  obtain ⟨a, b, c⟩ := v
  exact nat_lt_three_cases
    (P := fun k => ∀ j, j < 3 → k ≠ j → Vec.bit (Vec.clearBit (a, b, c) j) k
      = Vec.bit (a, b, c) k)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (0 : Nat) ≠ j → Vec.bit (Vec.clearBit (a, b, c) j) 0
        = Vec.bit (a, b, c) 0)
      (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (1 : Nat) ≠ j → Vec.bit (Vec.clearBit (a, b, c) j) 1
        = Vec.bit (a, b, c) 1)
      (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_three_cases
      (P := fun j => (2 : Nat) ≠ j → Vec.bit (Vec.clearBit (a, b, c) j) 2
        = Vec.bit (a, b, c) 2)
      (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) j hj h)
    k hk j hj h

/-- The bridge invariant: abstract node in R2 and at most one mark per kind. -/
def Inv (c : Config) : Prop :=
  (c.state, vecOf c.tape) ∈ R2 ∧ ∀ k, countMark k c.tape ≤ 1

theorem step_facts {c c' : Config} (hI : Inv c) (h : step c = some c') :
    ∃ r ∈ table, r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 ∧
      enabled (c.state, vecOf c.tape) r = true ∧
      vecOf c'.tape = updateVec (vecOf c.tape) r ∧
      (∀ k, countMark k c'.tape + (markPred k r.2.1).toNat
        = countMark k c.tape + (markPred k r.2.2.2.1).toNat) ∧
      ∀ k, countMark k c'.tape ≤ 1 := by
  obtain ⟨hstate, hcounts⟩ := hI
  unfold step at h
  cases hy : c.tape[c.head]? with
  | none => simp [hy] at h
  | some y =>
    cases hl : lookup c.state y with
    | none => simp [hy, hl] at h
    | some t =>
      obtain ⟨s', w, mv⟩ := t
      simp only [hy, hl] at h
      split at h
      · rename_i hb
        simp only [Option.some.injEq] at h
        have hr : (c.state, y, s', w, mv) ∈ table := lookup_mem hl
        have hc'state : c'.state = s' := by rw [← h]
        have hc'tape : c'.tape = c.tape.set c.head w := by rw [← h]
        refine ⟨(c.state, y, s', w, mv), hr, rfl, rfl, hc'state, hc'tape, ?_, ?_, ?_, ?_⟩
        · -- enabled
          have hkind : w.kind = y.kind := kind_preserved _ hr
          have hdang : dangerous (c.state, vecOf c.tape) (c.state, y, s', w, mv)
              = false := R2_no_dangerous_rows _ hstate _ hr
          simp only [dangerous] at hdang
          have hbit : Vec.bit (vecOf c.tape) y.kind = decide (0 < countMark y.kind c.tape) :=
            vecOf_bit c.tape (Sym.kind_lt_three y)
          simp only [enabled]
          rw [Bool.and_eq_true, Bool.and_eq_true]
          refine ⟨⟨by simp, ?_⟩, ?_⟩
          · cases hym : y.mark with
            | false => simp
            | true =>
              have hpos : 0 < countMark y.kind c.tape := by
                have := countP_pos_of_getElem? (markPred y.kind) c.tape c.head y hy
                  (by simp [markPred, hym])
                exact this
              simp [hbit, hpos]
          · -- from hdang: (decide (c.state = c.state) && !y.mark && w.mark && bit) = false
            cases hym : y.mark with
            | true => simp
            | false =>
              cases hwm : w.mark with
              | false => simp
              | true =>
                simp [hym, hwm] at hdang
                simp [hdang]
        · -- vecOf update
          have hkind : w.kind = y.kind := kind_preserved _ hr
          have hdang : dangerous (c.state, vecOf c.tape) (c.state, y, s', w, mv)
              = false := R2_no_dangerous_rows _ hstate _ hr
          simp only [dangerous] at hdang
          rw [hc'tape]
          apply vec_ext
          intro k hk
          have hcount := countP_set_add (markPred k) c.tape c.head y w hy
          have hcountM : countMark k (c.tape.set c.head w)
              + (markPred k y).toNat
              = countMark k c.tape + (markPred k w).toNat := hcount
          have hbit_set : Vec.bit (vecOf (c.tape.set c.head w)) k
              = decide (0 < countMark k (c.tape.set c.head w)) := vecOf_bit _ hk
          have hbit_old : Vec.bit (vecOf c.tape) k
              = decide (0 < countMark k c.tape) := vecOf_bit _ hk
          rw [hbit_set]
          by_cases hky : k = y.kind
          · subst hky
            cases hym : y.mark with
            | true =>
              cases hwm : w.mark with
              | true =>
                have hpy : markPred y.kind y = true := by simp [markPred, hym]
                have hpw : markPred y.kind w = true := by
                  simp [markPred, hkind, hwm]
                rw [hpy, hpw] at hcountM
                simp only [Bool.toNat_true] at hcountM
                have hceq : countMark y.kind (c.tape.set c.head w)
                    = countMark y.kind c.tape := by omega
                rw [hceq, ← hbit_old]
                simp [updateVec, hym, hwm]
              | false =>
                have hpy : markPred y.kind y = true := by simp [markPred, hym]
                have hpw : markPred y.kind w = false := by
                  simp [markPred, hwm]
                rw [hpy, hpw] at hcountM
                simp only [Bool.toNat_true, Bool.toNat_false] at hcountM
                have hle := hcounts y.kind
                have hpos : 0 < countMark y.kind c.tape :=
                  countP_pos_of_getElem? (markPred y.kind) c.tape c.head y hy hpy
                have hc0 : countMark y.kind (c.tape.set c.head w) = 0 := by omega
                rw [hc0]
                simp [updateVec, hym, hwm, bit_clearBit_self _ (Sym.kind_lt_three y)]
            | false =>
              cases hwm : w.mark with
              | false =>
                have hpy : markPred y.kind y = false := by simp [markPred, hym]
                have hpw : markPred y.kind w = false := by simp [markPred, hwm]
                rw [hpy, hpw] at hcountM
                simp only [Bool.toNat_false] at hcountM
                have hceq : countMark y.kind (c.tape.set c.head w)
                    = countMark y.kind c.tape := by omega
                rw [hceq, ← hbit_old]
                simp [updateVec, hym, hwm]
              | true =>
                have hpy : markPred y.kind y = false := by simp [markPred, hym]
                have hpw : markPred y.kind w = true := by
                  simp [markPred, hkind, hwm]
                rw [hpy, hpw] at hcountM
                simp only [Bool.toNat_false, Bool.toNat_true] at hcountM
                have hbit0 : Vec.bit (vecOf c.tape) y.kind = false := by
                  simp [hym, hwm] at hdang
                  exact hdang
                have hc0 : countMark y.kind c.tape = 0 := by
                  rw [hbit_old] at hbit0
                  simp only [decide_eq_false_iff_not] at hbit0
                  omega
                have hc1 : countMark y.kind (c.tape.set c.head w) = 1 := by omega
                rw [hc1]
                simp [updateVec, hym, hwm, bit_setBit_self _ (Sym.kind_lt_three y)]
          · have hpy : markPred k y = false := by
              simp [markPred, Ne.symm hky]
            have hpw : markPred k w = false := by
              simp [markPred, hkind, Ne.symm hky]
            rw [hpy, hpw] at hcountM
            simp only [Bool.toNat_false] at hcountM
            have hceq : countMark k (c.tape.set c.head w) = countMark k c.tape := by
              omega
            rw [hceq, ← hbit_old]
            unfold updateVec
            split
            · exact (bit_clearBit_ne _ hk (Sym.kind_lt_three y) hky).symm
            · split
              · exact (bit_setBit_ne _ hk (Sym.kind_lt_three y) hky).symm
              · rfl
        · intro k
          rw [hc'tape]
          exact countP_set_add (markPred k) c.tape c.head y w hy
        · intro k
          have hkind : w.kind = y.kind := kind_preserved _ hr
          have hdang : dangerous (c.state, vecOf c.tape) (c.state, y, s', w, mv)
              = false := R2_no_dangerous_rows _ hstate _ hr
          simp only [dangerous] at hdang
          rw [hc'tape]
          have hcount := countP_set_add (markPred k) c.tape c.head y w hy
          have hcountM : countMark k (c.tape.set c.head w)
              + (markPred k y).toNat
              = countMark k c.tape + (markPred k w).toNat := hcount
          have hle := hcounts k
          cases hpw : markPred k w with
          | false =>
            rw [hpw] at hcountM
            simp only [Bool.toNat_false] at hcountM
            omega
          | true =>
            have hwm : w.mark = true := by
              simp only [markPred, Bool.and_eq_true] at hpw
              exact hpw.2
            have hwk : w.kind = k := by
              simp only [markPred, Bool.and_eq_true, decide_eq_true_eq] at hpw
              exact hpw.1
            cases hym : y.mark with
            | true =>
              have hpy : markPred k y = true := by
                simp [markPred, hym, hkind.symm.trans hwk]
              rw [hpw, hpy] at hcountM
              simp only [Bool.toNat_true] at hcountM
              omega
            | false =>
              have hpy : markPred k y = false := by simp [markPred, hym]
              rw [hpw, hpy] at hcountM
              simp only [Bool.toNat_true, Bool.toNat_false] at hcountM
              have hbit0 : Vec.bit (vecOf c.tape) k = false := by
                have hky : k = y.kind := by rw [← hwk, hkind]
                subst hky
                simp [hym, hwm] at hdang
                exact hdang
              have hc0 : countMark k c.tape = 0 := by
                have hbit := vecOf_bit c.tape (k := k)
                  (by rw [← hwk]; exact Sym.kind_lt_three w)
                rw [hbit0] at hbit
                have hbit' := hbit.symm
                simp only [decide_eq_false_iff_not] at hbit'
                omega
              omega
      · simp at h

theorem inv_step {c c' : Config} (hI : Inv c) (h : step c = some c') :
    Inv c' := by
  obtain ⟨r, hr, -, -, hc'state, -, henabled, hvec, -, hcounts⟩ :=
    step_facts hI h
  constructor
  · have hsucc : succ (c.state, vecOf c.tape) r ∈ R2 :=
      R2_closed_rows _ hI.1 _ hr henabled
    have heq : (c'.state, vecOf c'.tape) = succ (c.state, vecOf c.tape) r := by
      simp only [succ]
      exact Prod.ext hc'state hvec
    rwa [heq]
  · exact hcounts

theorem inv_stepN {c₀ : Config} (h₀ : Inv c₀) :
    ∀ (n : Nat) (c : Config), stepN n c₀ = some c → Inv c := by
  intro n
  induction n with
  | zero => intro c h; simp [stepN] at h; subst h; exact h₀
  | succ n ih =>
    intro c h
    cases h₁ : stepN n c₀ with
    | none =>
      have : (stepN n c₀).bind step = some c := h
      rw [h₁] at this
      cases this
    | some c₁ =>
      have h₂ : step c₁ = some c := by
        have hh : (stepN n c₀).bind step = some c := h
        rw [h₁] at hh
        exact hh
      exact inv_step (ih c₁ h₁) h₂

theorem inv_initial {tape : List Sym} {head : Nat}
    (h : ∀ y ∈ tape, y.mark = false) :
    Inv ⟨State.START, tape, head⟩ := by
  have hcount0 : ∀ k, countMark k tape = 0 := by
    intro k
    exact countP_eq_zero_of_forall (markPred k) tape (fun y hy => by
      simp [markPred, h y hy])
  constructor
  · have hvec : vecOf tape = (false, false, false) := by
      apply vec_ext
      intro k hk
      rw [vecOf_bit tape hk, hcount0 k]
      exact nat_lt_three_cases
        (P := fun k => decide (0 < (0 : Nat)) = Vec.bit (false, false, false) k)
        rfl rfl rfl k hk
    show (State.START, vecOf tape) ∈ R2
    rw [hvec]
    exact R2_init
  · intro k; rw [hcount0 k]; exact Nat.zero_le 1

/-- Corollary: at most one mark of each kind on every reachable tape. -/
theorem at_most_one_mark {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) (k : Nat) : countMark k c.tape ≤ 1 :=
  (inv_stepN h₀ n c h).2 k

/-- Corollary: entry vectors are unique on traces. -/
theorem entry_vector {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) {v : Vec} (hv : (c.state, v) ∈ R2) :
    vecOf c.tape = v :=
  R2_entry_unique _ (inv_stepN h₀ n c h).1 _ hv rfl

/-- Corollary: every step from a reachable configuration uses a firing row;
    hence the 316 never-fire rows are never used. -/
theorem step_uses_firing_row {c₀ : Config} (h₀ : Inv c₀) {n : Nat}
    {c c' : Config} (h : stepN n c₀ = some c) (h' : step c = some c') :
    ∃ r ∈ table, fires r = true ∧ c'.state = r.2.2.1 ∧
      c'.tape = c.tape.set c.head r.2.2.2.1 := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨r, hr, -, -, hc'state, hc'tape, henabled, -, -, -⟩ :=
    step_facts hI h'
  refine ⟨r, hr, ?_, hc'state, hc'tape⟩
  simp only [fires]
  exact List.any_eq_true.mpr ⟨(c.state, vecOf c.tape), hI.1, henabled⟩

-- Alternation: between two sets of kind k there is a clear of kind k.

def isSetK (k : Nat) (r : Row) : Prop :=
  r.2.1.kind = k ∧ r.2.1.mark = false ∧ r.2.2.2.1.mark = true

def isClearK (k : Nat) (r : Row) : Prop :=
  r.2.1.kind = k ∧ r.2.1.mark = true ∧ r.2.2.2.1.mark = false

theorem step_row_unique {c c' : Config} (h : step c = some c') {r : Row}
    (hr : r ∈ table) (hs : r.1 = c.state)
    (hy : c.tape[c.head]? = some r.2.1) :
    c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 := by
  have hl : lookup c.state r.2.1 = some (r.2.2.1, r.2.2.2.1, r.2.2.2.2) := by
    have hmem : (c.state, r.2.1, r.2.2.1, r.2.2.2.1, r.2.2.2.2) ∈ table := by
      have : r = (c.state, r.2.1, r.2.2.1, r.2.2.2.1, r.2.2.2.2) := by
        obtain ⟨a, b, cc, d, e⟩ := r
        exact Prod.ext hs (Prod.ext rfl (Prod.ext rfl (Prod.ext rfl rfl)))
      rwa [this] at hr
    exact lookup_of_mem hmem
  unfold step at h
  simp only [hy, hl] at h
  split at h
  · simp only [Option.some.injEq] at h
    constructor <;> rw [← h]
  · simp at h

theorem stepN_prefix {c₀ : Config} {j : Nat} {c : Config}
    (h : stepN j c₀ = some c) : ∀ m ≤ j, ∃ c', stepN m c₀ = some c' := by
  induction j generalizing c with
  | zero =>
    intro m hm
    have : m = 0 := by omega
    subst this
    exact ⟨c₀, rfl⟩
  | succ j ih =>
    intro m hm
    cases Nat.lt_or_ge m (j + 1) with
    | inl hlt =>
      cases h₁ : stepN j c₀ with
      | none =>
        have hh : (stepN j c₀).bind step = some c := h
        rw [h₁] at hh
        cases hh
      | some c₁ =>
        exact ih h₁ m (by omega)
    | inr hge =>
      have : m = j + 1 := by omega
      subst this
      exact ⟨c, h⟩

theorem least_exists {P : Nat → Prop} [DecidablePred P] :
    ∀ j, (∃ m ≤ j, P m) → ∃ l, P l ∧ l ≤ j ∧ ∀ m < l, ¬P m := by
  intro j
  induction j with
  | zero =>
    rintro ⟨m, hm, hPm⟩
    have hm0 : m = 0 := by omega
    subst hm0
    exact ⟨0, hPm, Nat.le_refl 0, fun m hm => by omega⟩
  | succ j ih =>
    rintro ⟨m, hm, hPm⟩
    by_cases hno : ∀ m' < j + 1, ¬P m'
    · have hm' : m = j + 1 := by
        by_cases hlt : m < j + 1
        · exact absurd hPm (hno m hlt)
        · omega
      subst hm'
      exact ⟨j + 1, hPm, Nat.le_refl _, fun m' hm' => hno m' hm'⟩
    · have hex : ∃ m ≤ j, P m := by
        by_cases hex : ∃ m ≤ j, P m
        · exact hex
        · exfalso
          apply hno
          intro m' hm' hPm'
          exact hex ⟨m', by omega, hPm'⟩
      obtain ⟨l, hlP, hlj, hlmin⟩ := ih hex
      exact ⟨l, hlP, by omega, hlmin⟩

theorem alternation {c₀ : Config} (h₀ : Inv c₀) {k i j : Nat} (hij : i < j)
    (hset_i : ∃ c c' r, stepN i c₀ = some c ∧ step c = some c' ∧ r ∈ table ∧
      r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧ isSetK k r)
    (hset_j : ∃ c c' r, stepN j c₀ = some c ∧ step c = some c' ∧ r ∈ table ∧
      r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧ isSetK k r) :
    ∃ l c c' r, i < l ∧ l < j ∧ stepN l c₀ = some c ∧ step c = some c' ∧
      r ∈ table ∧ r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      isClearK k r := by
  have hcount_set : ∀ (m : Nat) (c c' : Config) (r : Row),
      stepN m c₀ = some c → step c = some c' → r ∈ table → r.1 = c.state →
      c.tape[c.head]? = some r.2.1 → isSetK k r →
      countMark k c.tape = 0 ∧ countMark k c'.tape = 1 := by
    intro m c c' r hm hstep hr hs hy hset
    obtain ⟨hk1, hk2, hk3⟩ := hset
    have hI := inv_stepN h₀ m c hm
    obtain ⟨r', hr', hrs', hry', -, -, -, -, hcount, hcounts'⟩ :=
      step_facts hI hstep
    have hrr : r' = r := by
      have hread : r'.2.1 = r.2.1 := Option.some.inj (hry'.symm.trans hy)
      exact table_nodup_pairs r' hr' r hr (by rw [hrs', hs]) hread
    rw [hrr] at hcount
    have hkind : r.2.2.2.1.kind = r.2.1.kind := kind_preserved r hr
    have hpy : markPred k r.2.1 = false := by simp [markPred, hk2]
    have hpw : markPred k r.2.2.2.1 = true := by
      simp [markPred, hkind, hk1, hk3]
    have hc := hcount k
    rw [hpy, hpw] at hc
    simp only [Bool.toNat_false, Bool.toNat_true] at hc
    have hle := hcounts' k
    constructor <;> omega
  obtain ⟨ci, ci', ri, hi, histep, hri, his, hiy, hiset⟩ := hset_i
  obtain ⟨cj, cj', rj, hj, hjstep, hrj, hjs, hjy, hjset⟩ := hset_j
  have hci1 : countMark k ci'.tape = 1 :=
    (hcount_set i ci ci' ri hi histep hri his hiy hiset).2
  have hcj0 : countMark k cj.tape = 0 :=
    (hcount_set j cj cj' rj hj hjstep hrj hjs hjy hjset).1
  have hi1 : stepN (i + 1) c₀ = some ci' := by
    show (stepN i c₀).bind step = some ci'
    rw [hi]
    exact histep
  -- least l > i with count 0
  have hex : ∃ l, i < l ∧ (stepN l c₀).map (fun c => countMark k c.tape)
      = some 0 := ⟨j, hij, by simp [hj, hcj0]⟩
  obtain ⟨l, hlP, hlle, hlmin⟩ := least_exists (P := fun l => i < l ∧
    (stepN l c₀).map (fun c => countMark k c.tape) = some 0) j
    ⟨j, Nat.le_refl j, hij, by simp [hj, hcj0]⟩
  obtain ⟨hlgt, hlcount⟩ := hlP
  obtain ⟨cl, hcl, hcl0⟩ :
      ∃ cl, stepN l c₀ = some cl ∧ countMark k cl.tape = 0 := by
    cases hcl' : stepN l c₀ with
    | none => simp [hcl'] at hlcount
    | some cl =>
      refine ⟨cl, rfl, ?_⟩
      rw [hcl'] at hlcount
      simpa using hlcount
  have hli1 : i + 1 < l := by
    by_cases hcon : i + 1 < l
    · exact hcon
    · have hleq : l = i + 1 := by omega
      subst hleq
      rw [hi1] at hlcount
      simp [hci1] at hlcount
  have hlm1_gt : i < l - 1 := by omega
  have hlm1_lt : l - 1 < j := by omega
  obtain ⟨c₁, hc₁⟩ := stepN_prefix hcl (l - 1) (by omega)
  have hc1count : countMark k c₁.tape = 1 := by
    have hle := (inv_stepN h₀ (l - 1) c₁ hc₁).2 k
    have hne : countMark k c₁.tape ≠ 0 := by
      intro h0
      exact hlmin (l - 1) (by omega) ⟨hlm1_gt, by simp [hc₁, h0]⟩
    omega
  have hstep : step c₁ = some cl := by
    have hll : stepN l c₀ = (stepN (l - 1) c₀).bind step := by
      have hl : l = (l - 1) + 1 := by omega
      rw [hl]
      simp [stepN]
    rw [hll, hc₁] at hcl
    simpa using hcl
  have hI1 := inv_stepN h₀ (l - 1) c₁ hc₁
  obtain ⟨r, hr, hrs, hry, -, -, -, -, hcount, -⟩ := step_facts hI1 hstep
  have hc := hcount k
  rw [hcl0, hc1count] at hc
  have hpy : markPred k r.2.1 = true := by
    cases h1 : markPred k r.2.1 <;> cases h2 : markPred k r.2.2.2.1 <;>
      simp_all
  have hpw : markPred k r.2.2.2.1 = false := by
    cases h1 : markPred k r.2.1 <;> cases h2 : markPred k r.2.2.2.1 <;>
      simp_all
  have hclear : isClearK k r := by
    have hkind : r.2.2.2.1.kind = r.2.1.kind := kind_preserved r hr
    simp only [markPred, Bool.and_eq_true, decide_eq_true_eq] at hpy
    refine ⟨hpy.1, hpy.2, ?_⟩
    simp [markPred, hkind, hpy.1] at hpw
    exact hpw
  exact ⟨l - 1, c₁, cl, r, hlm1_gt, hlm1_lt, hc₁, hstep, hr, hrs, hry, hclear⟩

-- ============================================================================
-- Part D: static audits of the M* table
-- ============================================================================

theorem table_all_of_code {P : Row → Bool} {Pc : RowC → Bool}
    (hcorr : ∀ r, Pc (rowCode r) = P r) (h : tableC.all Pc = true) :
    ∀ r ∈ table, P r = true := by
  intro r hr
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have := (List.all_eq_true.mp h) _ hrC
  rwa [hcorr] at this

theorem table_count_of_code {P : Row → Bool} {Pc : RowC → Bool} {n : Nat}
    (hcorr : ∀ r, Pc (rowCode r) = P r)
    (h : (tableC.filter Pc).length = n) : (table.filter P).length = n := by
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter (Pc ∘ rowCode) = table.filter P :=
    filter_congr' table (fun r _ => hcorr r)
  rwa [hcong] at h

/-- Base-state index (17 bases). -/
def baseOf : State → Nat
  | .START => 0
  | .FINDSEP _ => 1
  | .ROWS _ => 2
  | .ROWMARK _ => 3
  | .FINDV0 _ => 4
  | .READX _ _ => 5
  | .GOC _ _ _ => 6
  | .NEXTC _ _ => 7
  | .FINDVM _ _ => 8
  | .MARKNEXTV _ _ => 9
  | .FINDVMEND _ => 10
  | .BTLEFT _ => 11
  | .BTAT _ => 12
  | .RESET => 13
  | .RETURN => 14
  | .ACC => 15
  | .REJ => 16

def baseOfCode (c : Nat) : Nat :=
  if c == 0 then 0
  else if c < 3 then 1
  else if c < 5 then 2
  else if c < 7 then 3
  else if c < 9 then 4
  else if c < 13 then 5
  else if c < 21 then 6
  else if c < 25 then 7
  else if c < 29 then 8
  else if c < 33 then 9
  else if c < 35 then 10
  else if c < 37 then 11
  else if c < 39 then 12
  else if c == 39 then 13
  else if c == 40 then 14
  else if c == 41 then 15
  else 16

theorem baseOfCode_stateCode (s : State) :
    baseOfCode (stateCode s) = baseOf s := by
  have h : ∀ s ∈ allStates, baseOfCode (stateCode s) = baseOf s := by decide
  exact h s (mem_allStates s)

-- Field accessors (structured) and code extractors.

def Sym.qA : Sym → Bool
  | .V .A _ _ _ _ => true
  | _ => false

def Sym.fBit : Sym → Bool
  | .V _ f _ _ _ => f
  | _ => false

def Sym.xBit : Sym → Bool
  | .V _ _ x _ _ => x
  | _ => false

def Sym.aBit : Sym → Bool
  | .V _ _ _ a _ => a
  | _ => false

def Sym.cVal : Sym → Nat
  | .C .zero _ => 0
  | .C .P _ => 1
  | .C .N _ => 2
  | _ => 0

def Sym.sKind : Sym → Nat
  | .S .hash _ => 0
  | .S .bar _ => 1
  | .S .dollar _ => 2
  | _ => 0

def qAOf (c : Nat) : Bool := (c / 8) % 2 == 1
def fOf (c : Nat) : Bool := (c / 4) % 2 == 1
def xOf (c : Nat) : Bool := (c / 2) % 2 == 1
def aOf (c : Nat) : Bool := c % 2 == 1
def payloadOf (c : Nat) : Nat := c % 4

theorem qAOf_symCode (y : Sym) (h : y.kind = 1) :
    qAOf (symCode y) = y.qA := by
  have hh : ∀ y ∈ allSyms, y.kind = 1 → qAOf (symCode y) = y.qA := by decide
  exact hh y (mem_allSyms y) h

theorem fOf_symCode (y : Sym) (h : y.kind = 1) :
    fOf (symCode y) = y.fBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 1 → fOf (symCode y) = y.fBit := by decide
  exact hh y (mem_allSyms y) h

theorem xOf_symCode (y : Sym) (h : y.kind = 1) :
    xOf (symCode y) = y.xBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 1 → xOf (symCode y) = y.xBit := by decide
  exact hh y (mem_allSyms y) h

theorem aOf_symCode (y : Sym) (h : y.kind = 1) :
    aOf (symCode y) = y.aBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 1 → aOf (symCode y) = y.aBit := by decide
  exact hh y (mem_allSyms y) h

theorem payloadOf_symCode_C (y : Sym) (h : y.kind = 2) :
    payloadOf (symCode y) = y.cVal := by
  have hh : ∀ y ∈ allSyms, y.kind = 2 → payloadOf (symCode y) = y.cVal := by
    decide
  exact hh y (mem_allSyms y) h

theorem payloadOf_symCode_S (y : Sym) (h : y.kind = 0) :
    payloadOf (symCode y) = y.sKind := by
  have hh : ∀ y ∈ allSyms, y.kind = 0 → payloadOf (symCode y) = y.sKind := by
    decide
  exact hh y (mem_allSyms y) h

theorem xBit_eq_false_of_kind_ne {y : Sym} (h : y.kind ≠ 1) :
    y.xBit = false := by
  cases y with
  | V q f x a m => simp [Sym.kind] at h
  | C c m => rfl
  | S k m => rfl

theorem aBit_eq_false_of_kind_ne {y : Sym} (h : y.kind ≠ 1) :
    y.aBit = false := by
  cases y with
  | V q f x a m => simp [Sym.kind] at h
  | C c m => rfl
  | S k m => rfl

-- Field-preservation audits.

def fPreservedC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 1) || (fOf r.2.2.2.1 == fOf r.2.1)

def qPreservedC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 1) || (qAOf r.2.2.2.1 == qAOf r.2.1)

def cPreservedC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 2) ||
    (payloadOf r.2.2.2.1 == payloadOf r.2.1)

def kPreservedC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 0) ||
    (payloadOf r.2.2.2.1 == payloadOf r.2.1)

def xChangeC : Bool :=
  tableC.all fun r => (xOf r.2.2.2.1 == xOf r.2.1) ||
    baseOfCode r.1 == 12 || baseOfCode r.1 == 13

def aChangeC : Bool :=
  tableC.all fun r => (aOf r.2.2.2.1 == aOf r.2.1) || baseOfCode r.1 == 12

def settersC : Bool :=
  tableC.all fun r => !(!markOf r.2.1 && markOf r.2.2.2.1) ||
    (baseOfCode r.1 == 0 || baseOfCode r.1 == 3 || baseOfCode r.1 == 4 ||
     baseOfCode r.1 == 9 || baseOfCode r.1 == 7)

def clearersC : Bool :=
  tableC.all fun r => !(markOf r.2.1 && !markOf r.2.2.2.1) ||
    (baseOfCode r.1 == 2 || baseOfCode r.1 == 6 || baseOfCode r.1 == 8 ||
     baseOfCode r.1 == 10 || baseOfCode r.1 == 12 || baseOfCode r.1 == 13)

set_option maxRecDepth 100000 in
theorem fPreservedC_true : fPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem qPreservedC_true : qPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem cPreservedC_true : cPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem kPreservedC_true : kPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem xChangeC_true : xChangeC = true := by decide

set_option maxRecDepth 100000 in
theorem aChangeC_true : aChangeC = true := by decide

set_option maxRecDepth 100000 in
theorem settersC_true : settersC = true := by decide

set_option maxRecDepth 100000 in
theorem clearersC_true : clearersC = true := by decide

theorem f_preserved :
    ∀ r ∈ table, r.2.1.kind = 1 → r.2.2.2.1.fBit = r.2.1.fBit := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 1 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 1) ||
    (fOf r.2.2.2.1 == fOf r.2.1)) (fun r => rfl) fPreservedC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 1 := by
    rw [kind_preserved r hr]; exact hk
  rw [← fOf_symCode _ hkw, ← fOf_symCode _ hk]
  exact h

theorem q_preserved :
    ∀ r ∈ table, r.2.1.kind = 1 → r.2.2.2.1.qA = r.2.1.qA := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 1 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 1) ||
    (qAOf r.2.2.2.1 == qAOf r.2.1)) (fun r => rfl) qPreservedC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 1 := by
    rw [kind_preserved r hr]; exact hk
  rw [← qAOf_symCode _ hkw, ← qAOf_symCode _ hk]
  exact h

theorem c_preserved :
    ∀ r ∈ table, r.2.1.kind = 2 → r.2.2.2.1.cVal = r.2.1.cVal := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 2 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 2) ||
    (payloadOf r.2.2.2.1 == payloadOf r.2.1)) (fun r => rfl)
    cPreservedC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 2 := by
    rw [kind_preserved r hr]; exact hk
  rw [← payloadOf_symCode_C _ hkw, ← payloadOf_symCode_C _ hk]
  exact h

theorem k_preserved :
    ∀ r ∈ table, r.2.1.kind = 0 → r.2.2.2.1.sKind = r.2.1.sKind := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 0 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 0) ||
    (payloadOf r.2.2.2.1 == payloadOf r.2.1)) (fun r => rfl)
    kPreservedC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 0 := by
    rw [kind_preserved r hr]; exact hk
  rw [← payloadOf_symCode_S _ hkw, ← payloadOf_symCode_S _ hk]
  exact h

theorem x_change_bases :
    ∀ r ∈ table, r.2.2.2.1.xBit ≠ r.2.1.xBit →
      baseOf r.1 = 12 ∨ baseOf r.1 = 13 := by
  intro r hr hx
  have h := table_all_of_code (Pc := fun r => (xOf r.2.2.2.1 == xOf r.2.1) ||
    baseOfCode r.1 == 12 || baseOfCode r.1 == 13) (fun r => rfl)
    xChangeC_true r hr
  simp only [rowCode, baseOfCode_stateCode] at h
  by_cases hk : r.2.1.kind = 1
  · have hkw : r.2.2.2.1.kind = 1 := by
      rw [kind_preserved r hr]; exact hk
    rw [xOf_symCode _ hkw, xOf_symCode _ hk] at h
    simp only [Bool.or_eq_true, beq_iff_eq] at h
    cases h with
    | inl h =>
      cases h with
      | inl h => exact absurd h hx
      | inr h => exact Or.inl h
    | inr h => exact Or.inr h
  · have h1 : r.2.1.xBit = false := xBit_eq_false_of_kind_ne hk
    have h2 : r.2.2.2.1.xBit = false := by
      apply xBit_eq_false_of_kind_ne
      rw [kind_preserved r hr]; exact hk
    rw [h1, h2] at hx
    exact absurd rfl hx

theorem a_change_btat :
    ∀ r ∈ table, r.2.2.2.1.aBit ≠ r.2.1.aBit → baseOf r.1 = 12 := by
  intro r hr ha
  have h := table_all_of_code (Pc := fun r => (aOf r.2.2.2.1 == aOf r.2.1) ||
    baseOfCode r.1 == 12) (fun r => rfl) aChangeC_true r hr
  simp only [rowCode, baseOfCode_stateCode] at h
  by_cases hk : r.2.1.kind = 1
  · have hkw : r.2.2.2.1.kind = 1 := by
      rw [kind_preserved r hr]; exact hk
    rw [aOf_symCode _ hkw, aOf_symCode _ hk] at h
    simp only [Bool.or_eq_true, beq_iff_eq] at h
    cases h with
    | inl h => exact absurd h ha
    | inr h => exact h
  · have h1 : r.2.1.aBit = false := aBit_eq_false_of_kind_ne hk
    have h2 : r.2.2.2.1.aBit = false := by
      apply aBit_eq_false_of_kind_ne
      rw [kind_preserved r hr]; exact hk
    rw [h1, h2] at ha
    exact absurd rfl ha

-- Marker census and move census (kernel-counted).

set_option maxRecDepth 100000 in
theorem set_countC :
    (tableC.filter (fun r => !markOf r.2.1 && markOf r.2.2.2.1)).length
      = 111 := by decide

set_option maxRecDepth 100000 in
theorem clear_countC :
    (tableC.filter (fun r => markOf r.2.1 && !markOf r.2.2.2.1)).length
      = 158 := by decide

set_option maxRecDepth 100000 in
theorem preserve_m1_countC :
    (tableC.filter (fun r => markOf r.2.1 && markOf r.2.2.2.1)).length
      = 506 := by decide

set_option maxRecDepth 100000 in
theorem preserve_m0_countC :
    (tableC.filter (fun r => !markOf r.2.1 && !markOf r.2.2.2.1)).length
      = 549 := by decide

theorem set_count :
    (table.filter (fun r => !r.2.1.mark && r.2.2.2.1.mark)).length = 111 :=
  table_count_of_code (fun r => by simp [rowCode, markOf_symCode]) set_countC

theorem clear_count :
    (table.filter (fun r => r.2.1.mark && !r.2.2.2.1.mark)).length = 158 :=
  table_count_of_code (fun r => by simp [rowCode, markOf_symCode]) clear_countC

theorem preserve_m1_count :
    (table.filter (fun r => r.2.1.mark && r.2.2.2.1.mark)).length = 506 :=
  table_count_of_code (fun r => by simp [rowCode, markOf_symCode])
    preserve_m1_countC

theorem preserve_m0_count :
    (table.filter (fun r => !r.2.1.mark && !r.2.2.2.1.mark)).length = 549 :=
  table_count_of_code (fun r => by simp [rowCode, markOf_symCode])
    preserve_m0_countC

set_option maxRecDepth 100000 in
theorem move_right_countC :
    (tableC.filter (fun r => r.2.2.2.2 == 2)).length = 694 := by decide

set_option maxRecDepth 100000 in
theorem move_left_countC :
    (tableC.filter (fun r => r.2.2.2.2 == 0)).length = 343 := by decide

set_option maxRecDepth 100000 in
theorem move_stay_countC :
    (tableC.filter (fun r => r.2.2.2.2 == 1)).length = 287 := by decide

theorem move_right_count :
    (table.filter (fun r => decide (r.2.2.2.2 = Move.right))).length = 694 :=
  table_count_of_code (fun r => by
    cases h : r.2.2.2.2 <;> simp [rowCode, mvCode, h]) move_right_countC

theorem move_left_count :
    (table.filter (fun r => decide (r.2.2.2.2 = Move.left))).length = 343 :=
  table_count_of_code (fun r => by
    cases h : r.2.2.2.2 <;> simp [rowCode, mvCode, h]) move_left_countC

theorem move_stay_count :
    (table.filter (fun r => decide (r.2.2.2.2 = Move.stay))).length = 287 :=
  table_count_of_code (fun r => by
    cases h : r.2.2.2.2 <;> simp [rowCode, mvCode, h]) move_stay_countC

-- Undefined-pair census.

-- Chunked undefined-pair counts (one decide per concrete state).
set_option maxRecDepth 100000 in
theorem undefined_countC_0 :
    (allSymsC.filter (fun y => (lookupC 0 y).isNone)).length
      = 11 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_1 :
    (allSymsC.filter (fun y => (lookupC 1 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_2 :
    (allSymsC.filter (fun y => (lookupC 2 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_3 :
    (allSymsC.filter (fun y => (lookupC 3 y).isNone)).length
      = 41 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_4 :
    (allSymsC.filter (fun y => (lookupC 4 y).isNone)).length
      = 41 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_5 :
    (allSymsC.filter (fun y => (lookupC 5 y).isNone)).length
      = 38 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_6 :
    (allSymsC.filter (fun y => (lookupC 6 y).isNone)).length
      = 38 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_7 :
    (allSymsC.filter (fun y => (lookupC 7 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_8 :
    (allSymsC.filter (fun y => (lookupC 8 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_9 :
    (allSymsC.filter (fun y => (lookupC 9 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_10 :
    (allSymsC.filter (fun y => (lookupC 10 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_11 :
    (allSymsC.filter (fun y => (lookupC 11 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_12 :
    (allSymsC.filter (fun y => (lookupC 12 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_13 :
    (allSymsC.filter (fun y => (lookupC 13 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_14 :
    (allSymsC.filter (fun y => (lookupC 14 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_15 :
    (allSymsC.filter (fun y => (lookupC 15 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_16 :
    (allSymsC.filter (fun y => (lookupC 16 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_17 :
    (allSymsC.filter (fun y => (lookupC 17 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_18 :
    (allSymsC.filter (fun y => (lookupC 18 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_19 :
    (allSymsC.filter (fun y => (lookupC 19 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_20 :
    (allSymsC.filter (fun y => (lookupC 20 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_21 :
    (allSymsC.filter (fun y => (lookupC 21 y).isNone)).length
      = 32 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_22 :
    (allSymsC.filter (fun y => (lookupC 22 y).isNone)).length
      = 32 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_23 :
    (allSymsC.filter (fun y => (lookupC 23 y).isNone)).length
      = 32 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_24 :
    (allSymsC.filter (fun y => (lookupC 24 y).isNone)).length
      = 32 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_25 :
    (allSymsC.filter (fun y => (lookupC 25 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_26 :
    (allSymsC.filter (fun y => (lookupC 26 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_27 :
    (allSymsC.filter (fun y => (lookupC 27 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_28 :
    (allSymsC.filter (fun y => (lookupC 28 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_29 :
    (allSymsC.filter (fun y => (lookupC 29 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_30 :
    (allSymsC.filter (fun y => (lookupC 30 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_31 :
    (allSymsC.filter (fun y => (lookupC 31 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_32 :
    (allSymsC.filter (fun y => (lookupC 32 y).isNone)).length
      = 28 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_33 :
    (allSymsC.filter (fun y => (lookupC 33 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_34 :
    (allSymsC.filter (fun y => (lookupC 34 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_35 :
    (allSymsC.filter (fun y => (lookupC 35 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_36 :
    (allSymsC.filter (fun y => (lookupC 36 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_37 :
    (allSymsC.filter (fun y => (lookupC 37 y).isNone)).length
      = 12 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_38 :
    (allSymsC.filter (fun y => (lookupC 38 y).isNone)).length
      = 12 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_39 :
    (allSymsC.filter (fun y => (lookupC 39 y).isNone)).length
      = 11 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_40 :
    (allSymsC.filter (fun y => (lookupC 40 y).isNone)).length
      = 12 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_41 :
    (allSymsC.filter (fun y => (lookupC 41 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_42 :
    (allSymsC.filter (fun y => (lookupC 42 y).isNone)).length
      = 0 := by decide

def undefOf : Nat → Nat
  | 0 => 11
  | 1 => 0
  | 2 => 0
  | 3 => 41
  | 4 => 41
  | 5 => 38
  | 6 => 38
  | 7 => 0
  | 8 => 0
  | 9 => 28
  | 10 => 28
  | 11 => 28
  | 12 => 28
  | 13 => 0
  | 14 => 0
  | 15 => 0
  | 16 => 0
  | 17 => 0
  | 18 => 0
  | 19 => 0
  | 20 => 0
  | 21 => 32
  | 22 => 32
  | 23 => 32
  | 24 => 32
  | 25 => 0
  | 26 => 0
  | 27 => 0
  | 28 => 0
  | 29 => 28
  | 30 => 28
  | 31 => 28
  | 32 => 28
  | 33 => 0
  | 34 => 0
  | 35 => 0
  | 36 => 0
  | 37 => 12
  | 38 => 12
  | 39 => 11
  | 40 => 12
  | 41 => 0
  | 42 => 0
  | _ => 0

theorem undefined_countC_all : ∀ s ∈ allStatesC,
    (allSymsC.filter (fun y => (lookupC s y).isNone)).length
      = undefOf s := by
  intro s hs
  rw [allStatesC_eq] at hs
  obtain ⟨s', -, rfl⟩ := List.mem_map.mp hs
  cases s' with
  | START => exact undefined_countC_0
  | FINDSEP v =>
    cases v with
    | false =>
      exact undefined_countC_1
    | true =>
      exact undefined_countC_2
  | ROWS v =>
    cases v with
    | false =>
      exact undefined_countC_3
    | true =>
      exact undefined_countC_4
  | ROWMARK v =>
    cases v with
    | false =>
      exact undefined_countC_5
    | true =>
      exact undefined_countC_6
  | FINDV0 v =>
    cases v with
    | false =>
      exact undefined_countC_7
    | true =>
      exact undefined_countC_8
  | READX v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact undefined_countC_9
      | true =>
        exact undefined_countC_10
    | true =>
      cases s with
      | false =>
        exact undefined_countC_11
      | true =>
        exact undefined_countC_12
  | GOC v s x =>
    cases v with
    | false =>
      cases s with
      | false =>
        cases x with
        | false =>
          exact undefined_countC_13
        | true =>
          exact undefined_countC_14
      | true =>
        cases x with
        | false =>
          exact undefined_countC_15
        | true =>
          exact undefined_countC_16
    | true =>
      cases s with
      | false =>
        cases x with
        | false =>
          exact undefined_countC_17
        | true =>
          exact undefined_countC_18
      | true =>
        cases x with
        | false =>
          exact undefined_countC_19
        | true =>
          exact undefined_countC_20
  | NEXTC v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact undefined_countC_21
      | true =>
        exact undefined_countC_22
    | true =>
      cases s with
      | false =>
        exact undefined_countC_23
      | true =>
        exact undefined_countC_24
  | FINDVM v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact undefined_countC_25
      | true =>
        exact undefined_countC_26
    | true =>
      cases s with
      | false =>
        exact undefined_countC_27
      | true =>
        exact undefined_countC_28
  | MARKNEXTV v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact undefined_countC_29
      | true =>
        exact undefined_countC_30
    | true =>
      cases s with
      | false =>
        exact undefined_countC_31
      | true =>
        exact undefined_countC_32
  | FINDVMEND v =>
    cases v with
    | false =>
      exact undefined_countC_33
    | true =>
      exact undefined_countC_34
  | BTLEFT v =>
    cases v with
    | false =>
      exact undefined_countC_35
    | true =>
      exact undefined_countC_36
  | BTAT v =>
    cases v with
    | false =>
      exact undefined_countC_37
    | true =>
      exact undefined_countC_38
  | RESET => exact undefined_countC_39
  | RETURN => exact undefined_countC_40
  | ACC => exact undefined_countC_41
  | REJ => exact undefined_countC_42

theorem map_congr' {α β : Type} {f g : α → β} (l : List α)
    (h : ∀ x ∈ l, f x = g x) : l.map f = l.map g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp [h a (by simp), ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem filter_length_listProduct {α β : Type} (p : α × β → Bool) :
    ∀ (l₁ : List α) (l₂ : List β),
      ((listProduct l₁ l₂).filter p).length
        = (l₁.map (fun a => (l₂.filter (fun b => p (a, b))).length)).sum := by
  intro l₁
  induction l₁ with
  | nil => intro l₂; rfl
  | cons a l₁ ih =>
    intro l₂
    have h1 : listProduct (a :: l₁) l₂
        = (l₂.map fun b => (a, b)) ++ listProduct l₁ l₂ := rfl
    rw [h1, List.filter_append, List.length_append, ih l₂,
      List.filter_map, List.length_map]
    simp only [List.map_cons, List.sum_cons]
    congr 2

theorem undefined_countC :
    ((listProduct allStatesC allSymsC).filter
      (fun p => (lookupC p.1 p.2).isNone)).length = 568 := by
  rw [filter_length_listProduct]
  have hmap : allStatesC.map
        (fun s => (allSymsC.filter (fun y => (lookupC s y).isNone)).length)
      = allStatesC.map undefOf :=
    map_congr' _ (fun s hs => undefined_countC_all s hs)
  rw [hmap]
  decide

theorem undefined_halting_countC :
    ((listProduct allStatesC allSymsC).filter
      (fun p => (baseOfCode p.1 == 15 || baseOfCode p.1 == 16) &&
        (lookupC p.1 p.2).isNone)).length = 0 := by
  have h41 : (allSymsC.filter (fun y => (lookupC 41 y).isNone)).length = 0 :=
    undefined_countC_41
  have h42 : (allSymsC.filter (fun y => (lookupC 42 y).isNone)).length = 0 :=
    undefined_countC_42
  rw [List.length_eq_zero_iff, List.filter_eq_nil_iff]
  intro p hp
  rw [mem_listProduct] at hp
  obtain ⟨hp1, hp2⟩ := hp
  cases hcond : ((baseOfCode p.1 == 15 || baseOfCode p.1 == 16) &&
      (lookupC p.1 p.2).isNone) with
  | false => simp
  | true =>
    exfalso
    simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hcond
    obtain ⟨hbase, hnone⟩ := hcond
    have hlen : ∀ s : Nat, s = 41 ∨ s = 42 →
        (allSymsC.filter (fun y => (lookupC s y).isNone)).length = 0 := by
      intro s hs
      cases hs with
      | inl h => rw [h]; exact h41
      | inr h => rw [h]; exact h42
    have hmem : p.2 ∈ allSymsC.filter (fun y => (lookupC p.1 y).isNone) := by
      rw [List.mem_filter]
      exact ⟨hp2, hnone⟩
    have hpos : (allSymsC.filter (fun y => (lookupC p.1 y).isNone)).length
        ≠ 0 := by
      intro hz
      rw [List.length_eq_zero_iff] at hz
      rw [hz] at hmem
      cases hmem
    have hs41 : p.1 = 41 ∨ p.1 = 42 := by
      have hle : p.1 < 43 := by
        rw [allStatesC_eq] at hp1
        obtain ⟨s', -, hs'⟩ := List.mem_map.mp hp1
        have hlt : ∀ s ∈ allStates, stateCode s < 43 := by decide
        rw [← hs']
        exact hlt s' (mem_allStates s')
      have h41of : ∀ s ∈ List.range 43, baseOfCode s = 15 → s = 41 := by
        decide
      have h42of : ∀ s ∈ List.range 43, baseOfCode s = 16 → s = 42 := by
        decide
      cases hbase with
      | inl h => left; exact h41of p.1 (List.mem_range.mpr hle) h
      | inr h => right; exact h42of p.1 (List.mem_range.mpr hle) h
    rw [hlen p.1 hs41] at hpos
    exact hpos rfl

theorem setters_bases :
    ∀ r ∈ table, r.2.1.mark = false → r.2.2.2.1.mark = true →
      baseOf r.1 = 0 ∨ baseOf r.1 = 3 ∨ baseOf r.1 = 4 ∨ baseOf r.1 = 9 ∨
        baseOf r.1 = 7 := by
  intro r hr h1 h2
  have h := table_all_of_code (Pc := fun r => !(!markOf r.2.1 &&
    markOf r.2.2.2.1) || (baseOfCode r.1 == 0 || baseOfCode r.1 == 3 ||
     baseOfCode r.1 == 4 || baseOfCode r.1 == 9 || baseOfCode r.1 == 7))
    (fun r => rfl) settersC_true r hr
  simp only [rowCode, markOf_symCode, baseOfCode_stateCode, h1, h2] at h
  simp only [Bool.not_false, Bool.true_and, Bool.and_true, Bool.not_true,
    Bool.false_eq_true, false_or, Bool.or_eq_true, beq_iff_eq, or_assoc] at h
  exact h

theorem clearers_bases :
    ∀ r ∈ table, r.2.1.mark = true → r.2.2.2.1.mark = false →
      baseOf r.1 = 2 ∨ baseOf r.1 = 6 ∨ baseOf r.1 = 8 ∨ baseOf r.1 = 10 ∨
        baseOf r.1 = 12 ∨ baseOf r.1 = 13 := by
  intro r hr h1 h2
  have h := table_all_of_code (Pc := fun r => !(markOf r.2.1 &&
    !markOf r.2.2.2.1) || (baseOfCode r.1 == 2 || baseOfCode r.1 == 6 ||
     baseOfCode r.1 == 8 || baseOfCode r.1 == 10 || baseOfCode r.1 == 12 ||
     baseOfCode r.1 == 13)) (fun r => rfl) clearersC_true r hr
  simp only [rowCode, markOf_symCode, baseOfCode_stateCode, h1, h2] at h
  simp only [Bool.not_false, Bool.true_and, Bool.and_true, Bool.not_true,
    Bool.false_eq_true, false_or, Bool.or_eq_true, beq_iff_eq, or_assoc] at h
  exact h

-- ============================================================================
-- Part E: the §3 rule identity (1,892 pairs) and L3
-- ============================================================================

theorem symCode_eq {a b : Sym} : symCode a = symCode b ↔ a = b :=
  ⟨fun h => symCode_inj h, congrArg symCode⟩

theorem symCode_beq (a b : Sym) :
    (symCode a == symCode b) = decide (a = b) := by
  cases h : decide (a = b) with
  | false =>
    simp only [decide_eq_false_iff_not] at h
    simp [symCode_eq, h]
  | true =>
    simp only [decide_eq_true_eq] at h
    simp [h]

def encodeOut (t : State × Sym × Move) : Nat × Nat × Nat :=
  (stateCode t.1, symCode t.2.1, mvCode t.2.2)

theorem encodeOut_inj : Function.Injective encodeOut := by
  intro a b h
  simp only [encodeOut, Prod.mk.injEq] at h
  obtain ⟨h1, h2, h3⟩ := h
  have e3 : a.2.2 = b.2.2 := by
    cases ha : a.2.2 <;> cases hb : b.2.2 <;> simp_all [mvCode]
  exact Prod.ext (stateCode_inj h1) (Prod.ext (symCode_inj h2) e3)

theorem find?_map_eq {α β : Type} (f : α → β) (p : β → Bool) :
    ∀ l : List α, (l.map f).find? p = (l.find? (fun x => p (f x))).map f := by
  intro l
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons, List.find?_cons]
    cases hpa : p (f a) <;> simp [hpa, ih]

theorem find?_congr {α : Type} {p q : α → Bool} :
    ∀ (l : List α), (∀ x ∈ l, p x = q x) → l.find? p = l.find? q := by
  intro l
  induction l with
  | nil => intro _; rfl
  | cons a l ih =>
    intro h
    simp only [List.find?_cons]
    rw [h a (by simp), ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem lookupC_eq (s : State) (y : Sym) :
    lookupC (stateCode s) (symCode y) = (lookup s y).map encodeOut := by
  simp only [lookupC, lookup, tableC_eq, find?_map_eq, Option.map_map]
  congr 1
  · apply find?_congr
    intro r _
    simp only [rowCode, stateCode_beq, symCode_beq]
    cases hp : decide (r.1 = s) <;> cases hq : decide (r.2.1 = y) <;>
      simp [hp, hq]

/-- The §3 prose rule of S1, encoded directly from the text. -/
def rule : State → Sym → Option (State × Sym × Move)
  | .START, .V q f x a m => some (.START, .V q f x a m, .right)
  | .START, .S .hash false => some (.ROWS true, .S .hash true, .stay)
  | .START, _ => none
  | .FINDSEP v, .S k true => some (.ROWS v, .S k true, .stay)
  | .FINDSEP v, y => some (.FINDSEP v, y, .right)
  | .ROWS v, .S .dollar true => some (.BTLEFT v, .S .dollar false, .left)
  | .ROWS v, .S .hash true => some (.ROWMARK v, .S .hash false, .right)
  | .ROWS v, .S .bar true => some (.ROWMARK v, .S .bar false, .right)
  | .ROWS _, _ => none
  | .ROWMARK v, .C c _ => some (.FINDV0 v, .C c true, .left)
  | .ROWMARK _, _ => none
  | .FINDV0 v, .V q true x a _ => some (.READX v false, .V q true x a true, .stay)
  | .FINDV0 v, y => some (.FINDV0 v, y, .left)
  | .READX v s, .V q f x a true => some (.GOC v s x, .V q f x a true, .right)
  | .READX _ _, _ => none
  | .GOC v s x, .C c true =>
      some (.NEXTC v (s || (match c with | .P => x | .N => !x | .zero => false)),
        .C c false, .right)
  | .GOC v s x, y => some (.GOC v s x, y, .right)
  | .NEXTC v s, .C c _ => some (.FINDVM v s, .C c true, .left)
  | .NEXTC v s, .S k _ => some (.FINDVMEND (v && s), .S k true, .left)
  | .NEXTC _ _, _ => none
  | .FINDVM v s, .V q f x a true =>
      some (.MARKNEXTV v s, .V q f x a false, .right)
  | .FINDVM v s, y => some (.FINDVM v s, y, .left)
  | .MARKNEXTV v s, .V q f x a false =>
      some (.READX v s, .V q f x a true, .stay)
  | .MARKNEXTV _ _, _ => none
  | .FINDVMEND v, .V q f x a true =>
      some (.FINDSEP v, .V q f x a false, .right)
  | .FINDVMEND v, y => some (.FINDVMEND v, y, .left)
  | .BTLEFT v, .V q f x a m => some (.BTAT v, .V q f x a m, .stay)
  | .BTLEFT v, y => some (.BTLEFT v, y, .left)
  | .BTAT v, .V q f false a _ => some (.RESET, .V q f true v false, .right)
  | .BTAT v, .V q true true a m =>
      some ((if (match q with | .E => a || v | .A => a && v) then .ACC
        else .REJ), .V q true true a m, .stay)
  | .BTAT v, .V q false true a m =>
      some (.BTAT (match q with | .E => a || v | .A => a && v),
        .V q false true a m, .left)
  | .BTAT _, _ => none
  | .RESET, .V q f _ a _ => some (.RESET, .V q f false a false, .right)
  | .RESET, .S .hash false => some (.RETURN, .S .hash false, .left)
  | .RESET, _ => none
  | .RETURN, .V q true x a m => some (.START, .V q true x a m, .stay)
  | .RETURN, .V q false x a m => some (.RETURN, .V q false x a m, .left)
  | .RETURN, _ => none
  | .ACC, y => some (.ACC, y, .stay)
  | .REJ, y => some (.REJ, y, .stay)

def ruleC (s y : Nat) : Option (Nat × Nat × Nat) :=
  (rule (stateOfCode s) (symOfCode y)).map encodeOut

-- Chunked §3 rule checks (one decide per concrete state; each is a
-- small kernel evaluation: 44 lookupC scans).
set_option maxRecDepth 100000 in
theorem ruleC_check_0 :
    (allSymsC.all fun y => lookupC 0 y == ruleC 0 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_1 :
    (allSymsC.all fun y => lookupC 1 y == ruleC 1 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_2 :
    (allSymsC.all fun y => lookupC 2 y == ruleC 2 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_3 :
    (allSymsC.all fun y => lookupC 3 y == ruleC 3 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_4 :
    (allSymsC.all fun y => lookupC 4 y == ruleC 4 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_5 :
    (allSymsC.all fun y => lookupC 5 y == ruleC 5 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_6 :
    (allSymsC.all fun y => lookupC 6 y == ruleC 6 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_7 :
    (allSymsC.all fun y => lookupC 7 y == ruleC 7 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_8 :
    (allSymsC.all fun y => lookupC 8 y == ruleC 8 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_9 :
    (allSymsC.all fun y => lookupC 9 y == ruleC 9 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_10 :
    (allSymsC.all fun y => lookupC 10 y == ruleC 10 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_11 :
    (allSymsC.all fun y => lookupC 11 y == ruleC 11 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_12 :
    (allSymsC.all fun y => lookupC 12 y == ruleC 12 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_13 :
    (allSymsC.all fun y => lookupC 13 y == ruleC 13 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_14 :
    (allSymsC.all fun y => lookupC 14 y == ruleC 14 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_15 :
    (allSymsC.all fun y => lookupC 15 y == ruleC 15 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_16 :
    (allSymsC.all fun y => lookupC 16 y == ruleC 16 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_17 :
    (allSymsC.all fun y => lookupC 17 y == ruleC 17 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_18 :
    (allSymsC.all fun y => lookupC 18 y == ruleC 18 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_19 :
    (allSymsC.all fun y => lookupC 19 y == ruleC 19 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_20 :
    (allSymsC.all fun y => lookupC 20 y == ruleC 20 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_21 :
    (allSymsC.all fun y => lookupC 21 y == ruleC 21 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_22 :
    (allSymsC.all fun y => lookupC 22 y == ruleC 22 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_23 :
    (allSymsC.all fun y => lookupC 23 y == ruleC 23 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_24 :
    (allSymsC.all fun y => lookupC 24 y == ruleC 24 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_25 :
    (allSymsC.all fun y => lookupC 25 y == ruleC 25 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_26 :
    (allSymsC.all fun y => lookupC 26 y == ruleC 26 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_27 :
    (allSymsC.all fun y => lookupC 27 y == ruleC 27 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_28 :
    (allSymsC.all fun y => lookupC 28 y == ruleC 28 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_29 :
    (allSymsC.all fun y => lookupC 29 y == ruleC 29 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_30 :
    (allSymsC.all fun y => lookupC 30 y == ruleC 30 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_31 :
    (allSymsC.all fun y => lookupC 31 y == ruleC 31 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_32 :
    (allSymsC.all fun y => lookupC 32 y == ruleC 32 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_33 :
    (allSymsC.all fun y => lookupC 33 y == ruleC 33 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_34 :
    (allSymsC.all fun y => lookupC 34 y == ruleC 34 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_35 :
    (allSymsC.all fun y => lookupC 35 y == ruleC 35 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_36 :
    (allSymsC.all fun y => lookupC 36 y == ruleC 36 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_37 :
    (allSymsC.all fun y => lookupC 37 y == ruleC 37 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_38 :
    (allSymsC.all fun y => lookupC 38 y == ruleC 38 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_39 :
    (allSymsC.all fun y => lookupC 39 y == ruleC 39 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_40 :
    (allSymsC.all fun y => lookupC 40 y == ruleC 40 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_41 :
    (allSymsC.all fun y => lookupC 41 y == ruleC 41 y) = true := by decide

set_option maxRecDepth 100000 in
theorem ruleC_check_42 :
    (allSymsC.all fun y => lookupC 42 y == ruleC 42 y) = true := by decide

theorem ruleC_check_all : ∀ s ∈ allStatesC, ∀ y ∈ allSymsC,
    lookupC s y == ruleC s y := by
  intro s hs
  rw [allStatesC_eq] at hs
  obtain ⟨s', -, rfl⟩ := List.mem_map.mp hs
  cases s' with
  | START => exact fun y hy => (List.all_eq_true.mp ruleC_check_0) y hy
  | FINDSEP v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_1) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_2) y hy
  | ROWS v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_3) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_4) y hy
  | ROWMARK v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_5) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_6) y hy
  | FINDV0 v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_7) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_8) y hy
  | READX v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_9) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_10) y hy
    | true =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_11) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_12) y hy
  | GOC v s x =>
    cases v with
    | false =>
      cases s with
      | false =>
        cases x with
        | false =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_13) y hy
        | true =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_14) y hy
      | true =>
        cases x with
        | false =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_15) y hy
        | true =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_16) y hy
    | true =>
      cases s with
      | false =>
        cases x with
        | false =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_17) y hy
        | true =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_18) y hy
      | true =>
        cases x with
        | false =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_19) y hy
        | true =>
          exact fun y hy => (List.all_eq_true.mp ruleC_check_20) y hy
  | NEXTC v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_21) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_22) y hy
    | true =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_23) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_24) y hy
  | FINDVM v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_25) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_26) y hy
    | true =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_27) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_28) y hy
  | MARKNEXTV v s =>
    cases v with
    | false =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_29) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_30) y hy
    | true =>
      cases s with
      | false =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_31) y hy
      | true =>
        exact fun y hy => (List.all_eq_true.mp ruleC_check_32) y hy
  | FINDVMEND v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_33) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_34) y hy
  | BTLEFT v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_35) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_36) y hy
  | BTAT v =>
    cases v with
    | false =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_37) y hy
    | true =>
      exact fun y hy => (List.all_eq_true.mp ruleC_check_38) y hy
  | RESET => exact fun y hy => (List.all_eq_true.mp ruleC_check_39) y hy
  | RETURN => exact fun y hy => (List.all_eq_true.mp ruleC_check_40) y hy
  | ACC => exact fun y hy => (List.all_eq_true.mp ruleC_check_41) y hy
  | REJ => exact fun y hy => (List.all_eq_true.mp ruleC_check_42) y hy

theorem rule_identity : ∀ s y, lookup s y = rule s y := by
  intro s y
  have hsC : stateCode s ∈ allStatesC := by
    rw [allStatesC_eq]; exact List.mem_map_of_mem (f := stateCode) (mem_allStates s)
  have hyC : symCode y ∈ allSymsC := by
    rw [allSymsC_eq]; exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
  have h2 := ruleC_check_all _ hsC _ hyC
  rw [beq_iff_eq] at h2
  rw [lookupC_eq] at h2
  have hrule : ruleC (stateCode s) (symCode y) = (rule s y).map encodeOut := by
    simp [ruleC, stateOfCode_stateCode, symOfCode_symCode]
  rw [hrule] at h2
  cases hl : lookup s y with
  | none =>
    cases hr : rule s y with
    | none => rfl
    | some t => simp [hl, hr] at h2
  | some t₁ =>
    cases hr : rule s y with
    | none => simp [hl, hr] at h2
    | some t₂ =>
      simp only [hl, hr, Option.map_some, Option.some.injEq] at h2
      rw [encodeOut_inj h2]

-- Rule corollaries: the per-case patterns of §3, now kernel-checked.

theorem goc_always_right (v s x : Bool) (y : Sym) :
    ∃ s' w, lookup (.GOC v s x) y = some (s', w, .right) := by
  rw [rule_identity]
  cases y with
  | C c m => cases m <;> exact ⟨_, _, rfl⟩
  | V q f x' a m => exact ⟨_, _, rfl⟩
  | S k m => exact ⟨_, _, rfl⟩

theorem goc_formula (v s x : Bool) (c : CVal) :
    lookup (.GOC v s x) (.C c true) =
      some (.NEXTC v (s || (match c with | .P => x | .N => !x | .zero => false)),
        .C c false, .right) := by
  rw [rule_identity]
  rfl

theorem nextc_pattern (v s : Bool) (y : Sym) (s' : State) (w : Sym)
    (mv : Move) (h : lookup (.NEXTC v s) y = some (s', w, mv)) :
    mv = .left ∧ (y.kind = 2 ∨ y.kind = 0) := by
  rw [rule_identity] at h
  cases y with
  | C c m =>
    have hr : rule (.NEXTC v s) (.C c m) =
        some (.FINDVM v s, .C c true, .left) := rfl
    rw [hr] at h
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    exact ⟨h.2.2.symm, Or.inl rfl⟩
  | S k m =>
    have hr : rule (.NEXTC v s) (.S k m) =
        some (.FINDVMEND (v && s), .S k true, .left) := rfl
    rw [hr] at h
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    exact ⟨h.2.2.symm, Or.inr rfl⟩
  | V q f x a m =>
    have hr : rule (.NEXTC v s) (.V q f x a m) = none := rfl
    rw [hr] at h
    cases h

theorem readx_pattern (v s : Bool) (y : Sym) (s' : State) (w : Sym)
    (mv : Move) (h : lookup (.READX v s) y = some (s', w, mv)) :
    mv = .right ∧ y.kind = 1 ∧ y.mark = true := by
  rw [rule_identity] at h
  cases y with
  | V q f x a m =>
    cases m with
    | true =>
      have hr : rule (.READX v s) (.V q f x a true) =
          some (.GOC v s x, .V q f x a true, .right) := rfl
      rw [hr] at h
      simp only [Option.some.injEq, Prod.mk.injEq] at h
      exact ⟨h.2.2.symm, rfl, rfl⟩
    | false =>
      have hr : rule (.READX v s) (.V q f x a false) = none := rfl
      rw [hr] at h
      cases h
  | C c m =>
    have hr : rule (.READX v s) (.C c m) = none := rfl
    rw [hr] at h
    cases h
  | S k m =>
    have hr : rule (.READX v s) (.S k m) = none := rfl
    rw [hr] at h
    cases h

theorem btat_store (v : Bool) (q : Q) (f a m : Bool) :
    lookup (.BTAT v) (.V q f false a m) =
      some (.RESET, .V q f true v false, .right) := by
  rw [rule_identity]
  rfl

theorem btat_combine_root (v : Bool) (q : Q) (a m : Bool) :
    lookup (.BTAT v) (.V q true true a m) =
      some ((if (match q with | .E => a || v | .A => a && v) then .ACC
        else .REJ), .V q true true a m, .stay) := by
  rw [rule_identity]
  rfl

theorem btat_combine_step (v : Bool) (q : Q) (a m : Bool) :
    lookup (.BTAT v) (.V q false true a m) =
      some (.BTAT (match q with | .E => a || v | .A => a && v),
        .V q false true a m, .left) := by
  rw [rule_identity]
  rfl

theorem rowmark_marked_C (v : Bool) (c : CVal) :
    lookup (.ROWMARK v) (.C c true) =
      some (.FINDV0 v, .C c true, .left) := by
  rw [rule_identity]
  rfl

-- Definedness is parameter-uniform: it depends only on the base state.
set_option maxRecDepth 100000 in
theorem defined_uniformC :
    (allStatesC.all fun s₁ => allStatesC.all fun s₂ =>
      !(baseOfCode s₁ == baseOfCode s₂) ||
        allSymsC.all fun y =>
          (ruleC s₁ y).isSome == (ruleC s₂ y).isSome) = true := by decide

theorem defined_uniform (s₁ s₂ : State) (h : baseOf s₁ = baseOf s₂)
    (y : Sym) : (lookup s₁ y = none ↔ lookup s₂ y = none) := by
  have h1C : stateCode s₁ ∈ allStatesC := by
    rw [allStatesC_eq]; exact List.mem_map_of_mem (f := stateCode) (mem_allStates s₁)
  have h2C : stateCode s₂ ∈ allStatesC := by
    rw [allStatesC_eq]; exact List.mem_map_of_mem (f := stateCode) (mem_allStates s₂)
  have hyC : symCode y ∈ allSymsC := by
    rw [allSymsC_eq]; exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
  have ha := (List.all_eq_true.mp defined_uniformC) _ h1C
  have hb := (List.all_eq_true.mp ha) _ h2C
  have hbase : baseOfCode (stateCode s₁) == baseOfCode (stateCode s₂) := by
    simp [baseOfCode_stateCode, h]
  rw [hbase] at hb
  simp only [Bool.not_true, Bool.false_or] at hb
  have hc := (List.all_eq_true.mp hb) _ hyC
  have hr1 : ruleC (stateCode s₁) (symCode y) = (rule s₁ y).map encodeOut := by
    simp [ruleC, stateOfCode_stateCode, symOfCode_symCode]
  have hr2 : ruleC (stateCode s₂) (symCode y) = (rule s₂ y).map encodeOut := by
    simp [ruleC, stateOfCode_stateCode, symOfCode_symCode]
  rw [hr1, hr2] at hc
  simp only [Option.isSome_map] at hc
  rw [rule_identity, rule_identity]
  cases h₁ : rule s₁ y <;> cases h₂ : rule s₂ y <;> simp_all

-- L3: allowed reads (from §3 regions + layout) are always defined.

def allowed : State → Sym → Bool
  | .START, .V _ _ _ _ _ => true
  | .START, .S .hash false => true
  | .START, _ => false
  | .ROWS _, .S _ true => true
  | .ROWS _, _ => false
  | .ROWMARK _, .C _ false => true
  | .ROWMARK _, _ => false
  | .READX _ _, .V _ _ _ _ true => true
  | .READX _ _, _ => false
  | .NEXTC _ _, .C _ _ => true
  | .NEXTC _ _, .S _ _ => true
  | .NEXTC _ _, _ => false
  | .MARKNEXTV _ _, .V _ _ _ _ false => true
  | .MARKNEXTV _ _, _ => false
  | .BTAT _, .V _ _ _ _ _ => true
  | .BTAT _, _ => false
  | .RESET, .V _ _ _ _ _ => true
  | .RESET, .S .hash false => true
  | .RESET, _ => false
  | .RETURN, .V _ _ _ _ _ => true
  | .RETURN, _ => false
  | _, _ => true

def allowedC (s y : Nat) : Bool := allowed (stateOfCode s) (symOfCode y)

set_option maxRecDepth 100000 in
theorem allowedC_check :
    (allStatesC.all fun s => allSymsC.all fun y =>
      !allowedC s y || (ruleC s y).isSome) = true := by decide

theorem allowed_defined : ∀ s y, allowed s y = true → lookup s y ≠ none := by
  intro s y h
  have hsC : stateCode s ∈ allStatesC := by
    rw [allStatesC_eq]; exact List.mem_map_of_mem (f := stateCode) (mem_allStates s)
  have hyC : symCode y ∈ allSymsC := by
    rw [allSymsC_eq]; exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
  have h1 := (List.all_eq_true.mp allowedC_check) _ hsC
  have h2 := (List.all_eq_true.mp h1) _ hyC
  have hallowed : allowedC (stateCode s) (symCode y) = true := by
    simp [allowedC, stateOfCode_stateCode, symOfCode_symCode, h]
  rw [hallowed] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  have hrule : ruleC (stateCode s) (symCode y) = (rule s y).map encodeOut := by
    simp [ruleC, stateOfCode_stateCode, symOfCode_symCode]
  rw [hrule, Option.isSome_map] at h2
  rw [rule_identity]
  cases hr : rule s y with
  | none => simp [hr] at h2
  | some t => simp


set_option maxRecDepth 100000 in
theorem productC_eq :
    listProduct allStatesC allSymsC =
      (listProduct allStates allSyms).map
        (fun p => (stateCode p.1, symCode p.2)) := by decide

theorem undefined_count :
    ((listProduct allStates allSyms).filter
      (fun p => (lookup p.1 p.2).isNone)).length = 568 := by
  have h := undefined_countC
  rw [productC_eq, List.filter_map, List.length_map] at h
  have hcong : (listProduct allStates allSyms).filter
        ((fun p => (lookupC p.1 p.2).isNone) ∘
          (fun p => (stateCode p.1, symCode p.2)))
      = (listProduct allStates allSyms).filter
          (fun p => (lookup p.1 p.2).isNone) :=
    filter_congr' _ (fun p _ => by simp [lookupC_eq])
  rwa [hcong] at h

theorem no_undefined_halting (y : Sym) :
    lookup .ACC y ≠ none ∧ lookup .REJ y ≠ none := by
  constructor <;> intro hnone
  · have hmem : (stateCode .ACC, symCode y) ∈
        (listProduct allStatesC allSymsC).filter
          (fun p => (baseOfCode p.1 == 15 || baseOfCode p.1 == 16) &&
            (lookupC p.1 p.2).isNone) := by
      simp only [List.mem_filter, mem_listProduct]
      refine ⟨⟨?_, ?_⟩, ?_⟩
      · rw [allStatesC_eq]
        exact List.mem_map_of_mem (f := stateCode) (mem_allStates .ACC)
      · rw [allSymsC_eq]
        exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
      · simp [lookupC_eq, hnone, baseOfCode_stateCode, baseOf]
    have h0 := undefined_halting_countC
    rw [List.length_eq_zero_iff] at h0
    rw [h0] at hmem
    cases hmem
  · have hmem : (stateCode .REJ, symCode y) ∈
        (listProduct allStatesC allSymsC).filter
          (fun p => (baseOfCode p.1 == 15 || baseOfCode p.1 == 16) &&
            (lookupC p.1 p.2).isNone) := by
      simp only [List.mem_filter, mem_listProduct]
      refine ⟨⟨?_, ?_⟩, ?_⟩
      · rw [allStatesC_eq]
        exact List.mem_map_of_mem (f := stateCode) (mem_allStates .REJ)
      · rw [allSymsC_eq]
        exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
      · simp [lookupC_eq, hnone, baseOfCode_stateCode, baseOf]
    have h0 := undefined_halting_countC
    rw [List.length_eq_zero_iff] at h0
    rw [h0] at hmem
    cases hmem

end MStar

end EMOTables

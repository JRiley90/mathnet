/-
  EMO_Tables.lean — kernel-checked formalisation of the M* (1,324-row) and
  M_SAT (999-row) transition tables.

  Method: reflection over Nat-coded tables. The structured tables live in
  EMO_Tables_Data.lean (generated from the filed CSVs by gen_tables.py).
  Finite checks are Bool functions over Nat codes, proved `= true` by
  `decide` (kernel reduction; Nat arithmetic is kernel-accelerated).
  Structured ∀-forms are derived from the code-level checks via
  correspondence lemmas. No `native_decide` anywhere: the trust boundary
  is the Lean kernel plus the standard axioms only.

  Part A: M* codes, correspondence, fixpoint checks (D2 + D1).
-/
import EMO_Tables_Data
import EMO_Tables_Codes

namespace EMOTables

-- Generic helpers (shared by both machines).

theorem nat_lt_three_cases {P : Nat → Prop} (h0 : P 0) (h1 : P 1) (h2 : P 2) :
    ∀ k, k < 3 → P k := by
  intro k hk
  cases k with
  | zero => exact h0
  | succ k =>
    cases k with
    | zero => exact h1
    | succ k =>
      cases k with
      | zero => exact h2
      | succ k => exact absurd hk (by omega)

theorem nat_lt_four_cases {P : Nat → Prop} (h0 : P 0) (h1 : P 1) (h2 : P 2)
    (h3 : P 3) : ∀ k, k < 4 → P k := by
  intro k hk
  cases k with
  | zero => exact h0
  | succ k =>
    cases k with
    | zero => exact h1
    | succ k =>
      cases k with
      | zero => exact h2
      | succ k =>
        cases k with
        | zero => exact h3
        | succ k => exact absurd hk (by omega)

theorem countP_set_add {α : Type} (p : α → Bool) :
    ∀ (tape : List α) (h : Nat) (y w : α), tape[h]? = some y →
      (tape.set h w).countP p + (p y).toNat = tape.countP p + (p w).toNat := by
  intro tape
  induction tape with
  | nil => intro h y w hy; simp at hy
  | cons z zs ih =>
    intro h y w hy
    cases h with
    | zero =>
      simp only [List.getElem?_cons_zero, Option.some.injEq] at hy
      subst hy
      simp only [List.set, List.countP_cons]
      cases hpw : p w <;> cases hpz : p z <;> simp [hpw, hpz, Bool.toNat] <;> omega
    | succ h =>
      simp only [List.getElem?_cons_succ] at hy
      have hih := ih h y w hy
      simp only [List.set_cons_succ, List.countP_cons]
      cases hpz : p z <;> simp [hpz] at hih ⊢ <;> omega

theorem countP_pos_of_getElem? {α : Type} (p : α → Bool) :
    ∀ (tape : List α) (h : Nat) (y : α), tape[h]? = some y → p y = true →
      0 < tape.countP p := by
  intro tape
  induction tape with
  | nil => intro h y hy; simp at hy
  | cons z zs ih =>
    intro h y hy hp
    cases h with
    | zero =>
      simp only [List.getElem?_cons_zero, Option.some.injEq] at hy
      subst hy
      simp [List.countP_cons, hp]
    | succ h =>
      simp only [List.getElem?_cons_succ] at hy
      have := ih h y hy hp
      simp only [List.countP_cons]
      split <;> omega

theorem countP_eq_zero_of_forall {α : Type} (p : α → Bool) :
    ∀ (tape : List α), (∀ x ∈ tape, p x = false) → tape.countP p = 0 := by
  intro tape
  induction tape with
  | nil => intro _; rfl
  | cons z zs ih =>
    intro h
    simp only [List.countP_cons, h z (by simp),
      ih (fun x hx => h x (List.mem_cons_of_mem z hx))]
    rfl

theorem countP_le_one_unique {α : Type} (p : α → Bool) :
    ∀ (tape : List α) (i j : Nat) (a b : α),
      tape.countP p ≤ 1 → tape[i]? = some a → tape[j]? = some b →
      p a = true → p b = true → i = j := by
  intro tape
  induction tape with
  | nil => intro i j a b _ hi; simp at hi
  | cons z zs ih =>
    intro i j a b hle hi hj ha hb
    cases i with
    | zero =>
      simp only [List.getElem?_cons_zero, Option.some.injEq] at hi
      subst hi
      cases j with
      | zero => rfl
      | succ j =>
        simp only [List.getElem?_cons_succ] at hj
        have hpos := countP_pos_of_getElem? p zs j b hj hb
        have hle2 : zs.countP p + 1 ≤ 1 := by
          simpa [List.countP_cons, ha] using hle
        omega
    | succ i =>
      cases j with
      | zero =>
        simp only [List.getElem?_cons_zero, Option.some.injEq] at hj
        subst hj
        simp only [List.getElem?_cons_succ] at hi
        have hpos := countP_pos_of_getElem? p zs i a hi ha
        have hle2 : zs.countP p + 1 ≤ 1 := by
          simpa [List.countP_cons, hb] using hle
        omega
      | succ j =>
        simp only [List.getElem?_cons_succ] at hi hj
        simp only [List.countP_cons] at hle
        have hle' : zs.countP p ≤ 1 := by split at hle <;> omega
        have := ih i j a b hle' hi hj ha hb
        omega

theorem countP_eq_length_filter {α : Type} (p : α → Bool) (l : List α) :
    l.countP p = (l.filter p).length := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    cases hpa : p a <;> simp [List.countP_cons, List.filter, hpa, ih]

theorem mem_getElem?_exists {α : Type} {l : List α} {x : α} :
    x ∈ l → ∃ i : Nat, l[i]? = some x := by
  induction l with
  | nil => intro h; simp at h
  | cons a l ih =>
    intro h
    cases h with
    | head => exact ⟨0, rfl⟩
    | tail _ h =>
      obtain ⟨i, hi⟩ := ih h
      refine ⟨i + 1, ?_⟩
      rw [List.getElem?_cons_succ]
      exact hi

theorem mem_of_getElem? {α : Type} {l : List α} {i : Nat} {x : α} :
    l[i]? = some x → x ∈ l := by
  induction l generalizing i with
  | nil => intro h; simp at h
  | cons a l ih =>
    intro h
    cases i with
    | zero =>
      simp only [List.getElem?_cons_zero, Option.some.injEq] at h
      rw [← h]; exact List.Mem.head l
    | succ i =>
      simp only [List.getElem?_cons_succ] at h
      exact List.Mem.tail a (ih h)


namespace MStar

abbrev Row := State × Sym × State × Sym × Move

/-- Symbol kind: S = 0, V = 1, C = 2. -/
def Sym.kind : Sym → Nat
  | .S _ _ => 0
  | .V _ _ _ _ _ => 1
  | .C _ _ => 2

/-- The marker bit of a symbol. -/
def Sym.mark : Sym → Bool
  | .S _ m => m
  | .V _ _ _ _ m => m
  | .C _ m => m

abbrev Vec := Bool × Bool × Bool

/-- Vec bit order: (S, V, C) = kinds (0, 1, 2). -/
def Vec.bit (v : Vec) : Nat → Bool
  | 0 => v.1
  | 1 => v.2.1
  | _ => v.2.2

def Vec.setBit (v : Vec) : Nat → Vec
  | 0 => (true, v.2.1, v.2.2)
  | 1 => (v.1, true, v.2.2)
  | _ => (v.1, v.2.1, true)

def Vec.clearBit (v : Vec) : Nat → Vec
  | 0 => (false, v.2.1, v.2.2)
  | 1 => (v.1, false, v.2.2)
  | _ => (v.1, v.2.1, false)

theorem Sym.kind_lt_three (y : Sym) : y.kind < 3 := by
  cases y <;> simp [Sym.kind]

-- ============================================================================
-- Nat codes
-- ============================================================================

def stateCode : State → Nat
  | .START => 0
  | .FINDSEP v => 1 + (if v then 1 else 0)
  | .ROWS v => 3 + (if v then 1 else 0)
  | .ROWMARK v => 5 + (if v then 1 else 0)
  | .FINDV0 v => 7 + (if v then 1 else 0)
  | .READX v s => 9 + 2 * (if v then 1 else 0) + (if s then 1 else 0)
  | .GOC v s x => 13 + 4 * (if v then 1 else 0) + 2 * (if s then 1 else 0)
      + (if x then 1 else 0)
  | .NEXTC v s => 21 + 2 * (if v then 1 else 0) + (if s then 1 else 0)
  | .FINDVM v s => 25 + 2 * (if v then 1 else 0) + (if s then 1 else 0)
  | .MARKNEXTV v s => 29 + 2 * (if v then 1 else 0) + (if s then 1 else 0)
  | .FINDVMEND v => 33 + (if v then 1 else 0)
  | .BTLEFT v => 35 + (if v then 1 else 0)
  | .BTAT v => 37 + (if v then 1 else 0)
  | .RESET => 39
  | .RETURN => 40
  | .ACC => 41
  | .REJ => 42

def stateOfCode : Nat → State
  | 0 => .START
  | 1 => .FINDSEP false | 2 => .FINDSEP true
  | 3 => .ROWS false | 4 => .ROWS true
  | 5 => .ROWMARK false | 6 => .ROWMARK true
  | 7 => .FINDV0 false | 8 => .FINDV0 true
  | 9 => .READX false false | 10 => .READX false true
  | 11 => .READX true false | 12 => .READX true true
  | 13 => .GOC false false false | 14 => .GOC false false true
  | 15 => .GOC false true false | 16 => .GOC false true true
  | 17 => .GOC true false false | 18 => .GOC true false true
  | 19 => .GOC true true false | 20 => .GOC true true true
  | 21 => .NEXTC false false | 22 => .NEXTC false true
  | 23 => .NEXTC true false | 24 => .NEXTC true true
  | 25 => .FINDVM false false | 26 => .FINDVM false true
  | 27 => .FINDVM true false | 28 => .FINDVM true true
  | 29 => .MARKNEXTV false false | 30 => .MARKNEXTV false true
  | 31 => .MARKNEXTV true false | 32 => .MARKNEXTV true true
  | 33 => .FINDVMEND false | 34 => .FINDVMEND true
  | 35 => .BTLEFT false | 36 => .BTLEFT true
  | 37 => .BTAT false | 38 => .BTAT true
  | 39 => .RESET
  | 40 => .RETURN
  | 41 => .ACC
  | _ => .REJ

theorem mem_allStates (s : State) : s ∈ allStates := by
  cases s with
  | START => simp [allStates]
  | FINDSEP v => cases v <;> simp [allStates]
  | ROWS v => cases v <;> simp [allStates]
  | ROWMARK v => cases v <;> simp [allStates]
  | FINDV0 v => cases v <;> simp [allStates]
  | READX v s => cases v <;> cases s <;> simp [allStates]
  | GOC v s x => cases v <;> cases s <;> cases x <;> simp [allStates]
  | NEXTC v s => cases v <;> cases s <;> simp [allStates]
  | FINDVM v s => cases v <;> cases s <;> simp [allStates]
  | MARKNEXTV v s => cases v <;> cases s <;> simp [allStates]
  | FINDVMEND v => cases v <;> simp [allStates]
  | BTLEFT v => cases v <;> simp [allStates]
  | BTAT v => cases v <;> simp [allStates]
  | RESET => simp [allStates]
  | RETURN => simp [allStates]
  | ACC => simp [allStates]
  | REJ => simp [allStates]

theorem stateOfCode_stateCode (s : State) : stateOfCode (stateCode s) = s := by
  have h : ∀ s ∈ allStates, stateOfCode (stateCode s) = s := by decide
  exact h s (mem_allStates s)

theorem stateCode_inj : Function.Injective stateCode := by
  intro a b h
  have := congrArg stateOfCode h
  rwa [stateOfCode_stateCode, stateOfCode_stateCode] at this

theorem stateCode_eq {a b : State} : stateCode a = stateCode b ↔ a = b :=
  ⟨fun h => stateCode_inj h, congrArg stateCode⟩

theorem stateCode_beq (a b : State) :
    (stateCode a == stateCode b) = decide (a = b) := by
  cases h : decide (a = b) with
  | false =>
    simp only [decide_eq_false_iff_not] at h
    simp [stateCode_eq, h]
  | true =>
    simp only [decide_eq_true_eq] at h
    simp [h]

/-- Symbol code: kind * 64 + mark * 32 + payload. -/
def symCode : Sym → Nat
  | .S k m => (match k with | .hash => 0 | .bar => 1 | .dollar => 2)
      + (if m then 32 else 0)
  | .V q f x a m => 64 + (match q with | .E => 0 | .A => 8)
      + (if f then 4 else 0) + (if x then 2 else 0) + (if a then 1 else 0)
      + (if m then 32 else 0)
  | .C c m => 128 + (match c with | .zero => 0 | .P => 1 | .N => 2)
      + (if m then 32 else 0)

def kindOf (c : Nat) : Nat := c / 64
def markOf (c : Nat) : Bool := (c / 32) % 2 == 1

def symOfCode (c : Nat) : Sym :=
  let m : Bool := (c / 32) % 2 == 1
  let sub := c % 32
  match c / 64 with
  | 0 => .S (match sub with | 0 => .hash | 1 => .bar | _ => .dollar) m
  | 1 => .V (if (sub / 8) % 2 == 1 then .A else .E)
      ((sub / 4) % 2 == 1) ((sub / 2) % 2 == 1) (sub % 2 == 1) m
  | _ => .C (match sub with | 0 => .zero | 1 => .P | _ => .N) m

theorem mem_allSyms (y : Sym) : y ∈ allSyms := by
  cases y with
  | V q f x a m => cases q <;> cases f <;> cases x <;> cases a <;> cases m <;>
      simp [allSyms]
  | C c m => cases c <;> cases m <;> simp [allSyms]
  | S k m => cases k <;> cases m <;> simp [allSyms]

theorem symOfCode_symCode (y : Sym) : symOfCode (symCode y) = y := by
  have h : ∀ y ∈ allSyms, symOfCode (symCode y) = y := by decide
  exact h y (mem_allSyms y)

theorem symCode_inj : Function.Injective symCode := by
  intro a b h
  have := congrArg symOfCode h
  rwa [symOfCode_symCode, symOfCode_symCode] at this

theorem kindOf_symCode (y : Sym) : kindOf (symCode y) = y.kind := by
  have h : ∀ y ∈ allSyms, kindOf (symCode y) = y.kind := by decide
  exact h y (mem_allSyms y)

theorem markOf_symCode (y : Sym) : markOf (symCode y) = y.mark := by
  have h : ∀ y ∈ allSyms, markOf (symCode y) = y.mark := by decide
  exact h y (mem_allSyms y)

def mvCode : Move → Nat
  | .left => 0
  | .stay => 1
  | .right => 2

def vecCode (v : Vec) : Nat :=
  (if v.1 then 1 else 0) + (if v.2.1 then 2 else 0) + (if v.2.2 then 4 else 0)

def vecOfCode (n : Nat) : Vec :=
  (decide (n % 2 = 1), decide ((n / 2) % 2 = 1), decide ((n / 4) % 2 = 1))

def allVecs : List Vec :=
  [(false, false, false), (true, false, false), (false, true, false),
   (true, true, false), (false, false, true), (true, false, true),
   (false, true, true), (true, true, true)]

theorem mem_allVecs (v : Vec) : v ∈ allVecs := by
  obtain ⟨a, b, c⟩ := v
  cases a <;> cases b <;> cases c <;> simp [allVecs]

theorem vecOfCode_vecCode (v : Vec) : vecOfCode (vecCode v) = v := by
  have h : ∀ v ∈ allVecs, vecOfCode (vecCode v) = v := by decide
  exact h v (mem_allVecs v)

theorem vecCode_inj : Function.Injective vecCode := by
  intro a b h
  have := congrArg vecOfCode h
  rwa [vecOfCode_vecCode, vecOfCode_vecCode] at this

def bitOf (v k : Nat) : Bool := (v / 2 ^ k) % 2 == 1

theorem bitOf_vecCode (v : Vec) {k : Nat} (hk : k < 3) :
    bitOf (vecCode v) k = Vec.bit v k := by
  have h : ∀ v ∈ allVecs, ∀ k ∈ [0, 1, 2], bitOf (vecCode v) k = Vec.bit v k := by
    decide
  exact nat_lt_three_cases (P := fun k => bitOf (vecCode v) k = Vec.bit v k)
    (h v (mem_allVecs v) 0 (by simp)) (h v (mem_allVecs v) 1 (by simp))
    (h v (mem_allVecs v) 2 (by simp)) k hk

def setBitC (v k : Nat) : Nat := if bitOf v k then v else v + 2 ^ k
def clearBitC (v k : Nat) : Nat := if bitOf v k then v - 2 ^ k else v

theorem setBitC_vecCode (v : Vec) {k : Nat} (hk : k < 3) :
    setBitC (vecCode v) k = vecCode (Vec.setBit v k) := by
  have h : ∀ v ∈ allVecs, ∀ k ∈ [0, 1, 2],
      setBitC (vecCode v) k = vecCode (Vec.setBit v k) := by decide
  exact nat_lt_three_cases
    (P := fun k => setBitC (vecCode v) k = vecCode (Vec.setBit v k))
    (h v (mem_allVecs v) 0 (by simp)) (h v (mem_allVecs v) 1 (by simp))
    (h v (mem_allVecs v) 2 (by simp)) k hk

theorem clearBitC_vecCode (v : Vec) {k : Nat} (hk : k < 3) :
    clearBitC (vecCode v) k = vecCode (Vec.clearBit v k) := by
  have h : ∀ v ∈ allVecs, ∀ k ∈ [0, 1, 2],
      clearBitC (vecCode v) k = vecCode (Vec.clearBit v k) := by decide
  exact nat_lt_three_cases
    (P := fun k => clearBitC (vecCode v) k = vecCode (Vec.clearBit v k))
    (h v (mem_allVecs v) 0 (by simp)) (h v (mem_allVecs v) 1 (by simp))
    (h v (mem_allVecs v) 2 (by simp)) k hk

-- ============================================================================
-- Coded tables and row-level abstract semantics
-- ============================================================================

abbrev RowC := Nat × Nat × Nat × Nat × Nat

def rowCode (r : Row) : RowC :=
  (stateCode r.1, symCode r.2.1, stateCode r.2.2.1, symCode r.2.2.2.1,
   mvCode r.2.2.2.2)

theorem rowCode_inj : Function.Injective rowCode := by
  intro a b h
  simp only [rowCode, Prod.mk.injEq] at h
  obtain ⟨h1, h2, h3, h4, h5⟩ := h
  have e1 := stateCode_inj h1
  have e2 := symCode_inj h2
  have e3 := stateCode_inj h3
  have e4 := symCode_inj h4
  have e5 : a.2.2.2.2 = b.2.2.2.2 := by
    cases ha : a.2.2.2.2 <;> cases hb : b.2.2.2.2 <;> simp_all [mvCode]
  exact Prod.ext e1 (Prod.ext e2 (Prod.ext e3 (Prod.ext e4 e5)))

def codeNode (n : State × Vec) : Nat × Nat := (stateCode n.1, vecCode n.2)

theorem codeNode_inj : Function.Injective codeNode := by
  intro a b h
  simp only [codeNode, Prod.mk.injEq] at h
  exact Prod.ext (stateCode_inj h.1) (vecCode_inj h.2)

/- The literal code tables (EMO_Tables_Codes.lean) agree with the code
    functions applied to the structured tables. Kernel-checked. -/
set_option maxRecDepth 100000 in
theorem tableC_eq : tableC = table.map rowCode := by decide

theorem R2C_eq : R2C = R2.map codeNode := by decide

theorem allStatesC_eq : allStatesC = allStates.map stateCode := by decide

theorem allSymsC_eq : allSymsC = allSyms.map symCode := by decide

/-- Structured enabledness of row `r` at abstract node `n` (D2). -/
def enabled (n : State × Vec) (r : Row) : Bool :=
  decide (r.1 = n.1) &&
  !(r.2.1.mark && !Vec.bit n.2 r.2.1.kind) &&
  !(!r.2.1.mark && r.2.2.2.1.mark && Vec.bit n.2 r.2.1.kind)

/-- Structured abstract successor vector. -/
def updateVec (v : Vec) (r : Row) : Vec :=
  if r.2.1.mark && !r.2.2.2.1.mark then Vec.clearBit v r.2.1.kind
  else if !r.2.1.mark && r.2.2.2.1.mark then Vec.setBit v r.2.1.kind
  else v

def succ (n : State × Vec) (r : Row) : State × Vec :=
  (r.2.2.1, updateVec n.2 r)

/-- Structured dangerousness (set while present) at node `n`. -/
def dangerous (n : State × Vec) (r : Row) : Bool :=
  decide (r.1 = n.1) && !r.2.1.mark && r.2.2.2.1.mark &&
    Vec.bit n.2 r.2.1.kind

def enabledC (n : Nat × Nat) (r : RowC) : Bool :=
  (r.1 == n.1) &&
  !(markOf r.2.1 && !bitOf n.2 (kindOf r.2.1)) &&
  !(!markOf r.2.1 && markOf r.2.2.2.1 && bitOf n.2 (kindOf r.2.1))

def updateVecC (v : Nat) (r : RowC) : Nat :=
  if markOf r.2.1 && !markOf r.2.2.2.1 then clearBitC v (kindOf r.2.1)
  else if !markOf r.2.1 && markOf r.2.2.2.1 then setBitC v (kindOf r.2.1)
  else v

def succC (n : Nat × Nat) (r : RowC) : Nat × Nat :=
  (r.2.2.1, updateVecC n.2 r)

def dangerousC (n : Nat × Nat) (r : RowC) : Bool :=
  (r.1 == n.1) && !markOf r.2.1 && markOf r.2.2.2.1 &&
    bitOf n.2 (kindOf r.2.1)

theorem enabledC_code (n : State × Vec) (r : Row) :
    enabledC (codeNode n) (rowCode r) = enabled n r := by
  simp only [enabledC, enabled, codeNode, rowCode, markOf_symCode,
    kindOf_symCode, bitOf_vecCode _ (Sym.kind_lt_three r.2.1), stateCode_beq]

theorem dangerousC_code (n : State × Vec) (r : Row) :
    dangerousC (codeNode n) (rowCode r) = dangerous n r := by
  simp only [dangerousC, dangerous, codeNode, rowCode, markOf_symCode,
    kindOf_symCode, bitOf_vecCode _ (Sym.kind_lt_three r.2.1), stateCode_beq]

theorem updateVecC_code (v : Vec) (r : Row) :
    updateVecC (vecCode v) (rowCode r) = vecCode (updateVec v r) := by
  by_cases h1 : r.2.1.mark && !r.2.2.2.1.mark <;>
    by_cases h2 : !r.2.1.mark && r.2.2.2.1.mark <;>
    simp [updateVecC, updateVec, rowCode, markOf_symCode, kindOf_symCode, h1, h2,
      clearBitC_vecCode _ (Sym.kind_lt_three r.2.1),
      setBitC_vecCode _ (Sym.kind_lt_three r.2.1)]

theorem succC_code (n : State × Vec) (r : Row) :
    succC (codeNode n) (rowCode r) = codeNode (succ n r) := by
  exact Prod.ext rfl (updateVecC_code n.2 r)

-- ============================================================================
-- Part A2: D2 fixpoint checks (43 nodes) by kernel-checked reflection
-- ============================================================================

def lookupC (s y : Nat) : Option (Nat × Nat × Nat) :=
  (tableC.find? fun r => r.1 == s && r.2.1 == y).map
    fun r => (r.2.2.1, r.2.2.2.1, r.2.2.2.2)

def closedC : Bool :=
  R2C.all fun n => tableC.all fun r =>
    !enabledC n r ||
      R2C.any fun m => m.1 == (succC n r).1 && m.2 == (succC n r).2

def noDangerousC : Bool :=
  R2C.all fun n => tableC.all fun r => !dangerousC n r

def entryUniqueC : Bool :=
  R2C.all fun n₁ => R2C.all fun n₂ => !(n₁.1 == n₂.1) || (n₁.2 == n₂.2)

def firesC (r : RowC) : Bool := R2C.any fun n => enabledC n r

def keyC (r : RowC) : Nat := r.1 * 256 + r.2.1

theorem keysC_eq : keysC = tableC.map keyC := by decide

/-- No duplicate (state, read) keys: each packed key occurs exactly once. -/
def nodupC : Bool :=
  keysC.all fun k => (keysC.filter (· == k)).length == 1

def kindPreservedC : Bool :=
  tableC.all fun r => kindOf r.2.2.2.1 == kindOf r.2.1

def impossibleC (n : Nat × Nat) (y : Nat) : Bool :=
  match lookupC n.1 y with
  | none => false
  | some _ => markOf y && !bitOf n.2 (kindOf y)

/-- Row-based form of impossibility (cheaper to check; equal counts by
    the no-duplicate-pairs theorem). -/
def impossibleRowC (n : Nat × Nat) (r : RowC) : Bool :=
  (r.1 == n.1) && markOf r.2.1 && !bitOf n.2 (kindOf r.2.1)

set_option maxRecDepth 100000 in
theorem closedC_true : closedC = true := by decide

set_option maxRecDepth 100000 in
theorem noDangerousC_true : noDangerousC = true := by decide

set_option maxRecDepth 100000 in
theorem entryUniqueC_true : entryUniqueC = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
theorem nodupC_true : nodupC = true := by decide

set_option maxRecDepth 100000 in
theorem kindPreservedC_true : kindPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem firesC_count : (tableC.filter firesC).length = 1008 := by decide

set_option maxRecDepth 100000 in
theorem firesC_never_count :
    (tableC.filter (fun r => !firesC r)).length = 316 := by decide

set_option maxRecDepth 100000 in
theorem impossibleC_count :
    ((R2C.product tableC).filter (fun p => impossibleRowC p.1 p.2)).length
      = 316 := by decide

set_option maxRecDepth 100000 in
theorem firingsC_count :
    ((R2C.product tableC).filter (fun p => enabledC p.1 p.2)).length
      = 1008 := by decide

set_option maxRecDepth 100000 in
theorem table_length : table.length = 1324 := by decide
theorem allStates_length : allStates.length = 43 := by decide
theorem allSyms_length : allSyms.length = 44 := by decide
theorem R2_length : R2.length = 43 := by decide

set_option maxRecDepth 100000 in
theorem R2_init : (State.START, (false, false, false)) ∈ R2 := by decide

-- Structured ∀-forms derived from the code-level checks.

theorem R2_closed_rows :
    ∀ n ∈ R2, ∀ r ∈ table, enabled n r = true → succ n r ∈ R2 := by
  intro n hn r hr hen
  have hnC : codeNode n ∈ R2C := by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp closedC_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  rw [enabledC_code, hen] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  obtain ⟨m, hm, hmeq⟩ := List.any_eq_true.mp h2
  rw [Bool.and_eq_true, beq_iff_eq, beq_iff_eq] at hmeq
  rw [R2C_eq] at hm
  obtain ⟨n', hn', hcode⟩ := List.mem_map.mp hm
  have heq : codeNode n' = codeNode (succ n r) := by
    rw [hcode, ← succC_code]
    exact Prod.ext hmeq.1 hmeq.2
  have : n' = succ n r := codeNode_inj heq
  rwa [this] at hn'

theorem R2_no_dangerous_rows :
    ∀ n ∈ R2, ∀ r ∈ table, dangerous n r = false := by
  intro n hn r hr
  have hnC : codeNode n ∈ R2C := by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp noDangerousC_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  rw [dangerousC_code] at h2
  cases hd : dangerous n r with
  | false => rfl
  | true => simp [hd] at h2

theorem R2_entry_unique :
    ∀ n₁ ∈ R2, ∀ n₂ ∈ R2, n₁.1 = n₂.1 → n₁.2 = n₂.2 := by
  intro n₁ hn₁ n₂ hn₂ hst
  have h1C : codeNode n₁ ∈ R2C := by rw [R2C_eq]; exact by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn₁
  have h2C : codeNode n₂ ∈ R2C := by rw [R2C_eq]; exact by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn₂
  have h1 := (List.all_eq_true.mp entryUniqueC_true) _ h1C
  have h2 := (List.all_eq_true.mp h1) _ h2C
  have hbeq : (codeNode n₁).1 == (codeNode n₂).1 := by
    simp [codeNode, hst]
  rw [hbeq] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  rw [beq_iff_eq] at h2
  exact vecCode_inj h2

def fires (r : Row) : Bool := R2.any fun n => enabled n r

theorem any_map_eq {α β : Type} (f : α → β) (p : β → Bool) (l : List α) :
    (l.map f).any p = l.any (fun x => p (f x)) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [List.any_cons, ih]

theorem firesC_code (r : Row) : firesC (rowCode r) = fires r := by
  simp only [firesC, fires, R2C_eq, any_map_eq, enabledC_code]

theorem filter_congr' {α : Type} {p q : α → Bool} (l : List α)
    (h : ∀ x ∈ l, p x = q x) : l.filter p = l.filter q := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    have hih := ih (fun x hx => h x (List.mem_cons_of_mem a hx))
    have ha : p a = q a := h a (by simp)
    cases hpa : p a <;> cases hqa : q a <;> simp_all [List.filter]

theorem R2_enabled_rows : (table.filter fires).length = 1008 := by
  have h := firesC_count
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter (firesC ∘ rowCode) = table.filter fires :=
    filter_congr' table (fun r _ => firesC_code r)
  rwa [hcong] at h

theorem R2_never_fire_rows :
    (table.filter (fun r => !fires r)).length = 316 := by
  have h := firesC_never_count
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter ((fun r => !firesC r) ∘ rowCode)
      = table.filter (fun r => !fires r) :=
    filter_congr' table (fun r _ => by simp [firesC_code r])
  rwa [hcong] at h

theorem table_nodup_pairs :
    ∀ r₁ ∈ table, ∀ r₂ ∈ table, r₁.1 = r₂.1 → r₁.2.1 = r₂.2.1 → r₁ = r₂ := by
  intro r₁ hr₁ r₂ hr₂ hs hy
  have h1C : rowCode r₁ ∈ tableC := by rw [tableC_eq]; exact by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₁
  have h2C : rowCode r₂ ∈ tableC := by rw [tableC_eq]; exact by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₂
  have hkeyeq : keyC (rowCode r₁) = keyC (rowCode r₂) := by
    simp only [keyC, rowCode, hs, hy]
  have hk_mem : keyC (rowCode r₁) ∈ keysC :=
    by rw [keysC_eq]; exact List.mem_map_of_mem (f := keyC) h1C
  have hlen : (keysC.filter (· == keyC (rowCode r₁))).length = 1 := by
    have h := (List.all_eq_true.mp nodupC_true) _ hk_mem
    rwa [beq_iff_eq] at h
  obtain ⟨i, hi⟩ := mem_getElem?_exists h1C
  obtain ⟨j, hj⟩ := mem_getElem?_exists h2C
  have hki : keysC[i]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hi]
  have hkj : keysC[j]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hj, hkeyeq]
  have hcount : keysC.countP (· == keyC (rowCode r₁)) ≤ 1 := by
    rw [countP_eq_length_filter, hlen]
  have hij : i = j :=
    countP_le_one_unique _ keysC i j _ _ hcount hki hkj (by simp) (by simp)
  have hcode : rowCode r₁ = rowCode r₂ := by
    rw [← hi, ← hj, hij]
  exact rowCode_inj hcode

theorem kind_preserved :
    ∀ r ∈ table, r.2.2.2.1.kind = r.2.1.kind := by
  intro r hr
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h := (List.all_eq_true.mp kindPreservedC_true) _ hrC
  simp only [rowCode, kindOf_symCode, beq_iff_eq] at h
  exact h

-- ============================================================================
-- Part A3: D1 fixpoint checks (55 nodes, with has-set flags)
-- ============================================================================

def codeNode1 (n : State × Vec × Vec) : Nat × Nat × Nat :=
  (stateCode n.1, vecCode n.2.1, vecCode n.2.2)

theorem codeNode1_inj : Function.Injective codeNode1 := by
  intro a b h
  simp only [codeNode1, Prod.mk.injEq] at h
  exact Prod.ext (stateCode_inj h.1)
    (Prod.ext (vecCode_inj h.2.1) (vecCode_inj h.2.2))

theorem R1C_eq : R1C = R1.map codeNode1 := by decide

def enabled1 (n : State × Vec × Vec) (r : Row) : Bool :=
  enabled (n.1, n.2.1) r

def succ1 (n : State × Vec × Vec) (r : Row) : State × Vec × Vec :=
  (r.2.2.1, updateVec n.2.1 r,
   if !r.2.1.mark && r.2.2.2.1.mark then Vec.setBit n.2.2 r.2.1.kind
   else n.2.2)

def clearRow (r : Row) : Bool := r.2.1.mark && !r.2.2.2.1.mark

def succC1 (n : Nat × Nat × Nat) (r : RowC) : Nat × Nat × Nat :=
  (r.2.2.1, updateVecC n.2.1 r,
   if !markOf r.2.1 && markOf r.2.2.2.1 then setBitC n.2.2 (kindOf r.2.1)
   else n.2.2)

theorem succC1_code (n : State × Vec × Vec) (r : Row) :
    succC1 (codeNode1 n) (rowCode r) = codeNode1 (succ1 n r) := by
  refine Prod.ext rfl (Prod.ext (updateVecC_code n.2.1 r) ?_)
  by_cases h : !r.2.1.mark && r.2.2.2.1.mark <;>
    simp [succC1, succ1, codeNode1, rowCode, markOf_symCode, kindOf_symCode, h,
      setBitC_vecCode _ (Sym.kind_lt_three r.2.1)]

def closedC1 : Bool :=
  R1C.all fun n => tableC.all fun r =>
    !enabledC (n.1, n.2.1) r ||
      R1C.any fun m => m.1 == (succC1 n r).1 && m.2.1 == (succC1 n r).2.1 &&
        m.2.2 == (succC1 n r).2.2

def noDangerousC1 : Bool :=
  R1C.all fun n => tableC.all fun r => !dangerousC (n.1, n.2.1) r

def l2C1 : Bool :=
  R1C.all fun n => tableC.all fun r =>
    !(enabledC (n.1, n.2.1) r && markOf r.2.1 && !markOf r.2.2.2.1) ||
      bitOf n.2.2 (kindOf r.2.1)

def projC1 : Bool :=
  R1C.all fun n => R2C.any fun m => m.1 == n.1 && m.2 == n.2.1

set_option maxRecDepth 100000 in
theorem closedC1_true : closedC1 = true := by decide

set_option maxRecDepth 100000 in
theorem noDangerousC1_true : noDangerousC1 = true := by decide

set_option maxRecDepth 100000 in
theorem l2C1_true : l2C1 = true := by decide

set_option maxRecDepth 100000 in
theorem projC1_true : projC1 = true := by decide

theorem R1_length : R1.length = 55 := by decide

set_option maxRecDepth 100000 in
theorem R1_init :
    (State.START, (false, false, false), (false, false, false)) ∈ R1 := by
  decide

set_option maxRecDepth 100000 in
theorem firingsC1_count :
    ((R1C.product tableC).filter
      (fun p => enabledC (p.1.1, p.1.2.1) p.2)).length = 1204 := by decide

end MStar

end EMOTables

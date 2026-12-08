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

theorem beq_nat_decide (a b : Nat) : (a == b) = decide (a = b) := by
  cases h : decide (a = b) with
  | false =>
    simp only [decide_eq_false_iff_not] at h
    simp [beq_iff_eq, h]
  | true =>
    simp only [decide_eq_true_eq] at h
    simp [h]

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

theorem countP_pos_exists {α : Type} (p : α → Bool) :
    ∀ (l : List α), 0 < l.countP p → ∃ x ∈ l, p x = true := by
  intro l
  induction l with
  | nil => intro h; simp at h
  | cons a l ih =>
    intro h
    rw [List.countP_cons] at h
    cases hpa : p a with
    | true => exact ⟨a, by simp, hpa⟩
    | false =>
      simp [hpa] at h
      obtain ⟨x, hx, hpx⟩ := h
      exact ⟨x, List.mem_cons_of_mem a hx, hpx⟩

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


def listProduct {α β : Type} (l₁ : List α) (l₂ : List β) : List (α × β) :=
  l₁.flatMap (fun a => l₂.map (fun b => (a, b)))

theorem mem_listProduct {α β : Type} {l₁ : List α} {l₂ : List β}
    {p : α × β} : p ∈ listProduct l₁ l₂ ↔ p.1 ∈ l₁ ∧ p.2 ∈ l₂ := by
  obtain ⟨p1, p2⟩ := p
  simp only [listProduct, List.mem_flatMap, List.mem_map, Prod.mk.injEq]
  constructor
  · rintro ⟨a, ha, b, hb, rfl, rfl⟩
    exact ⟨ha, hb⟩
  · rintro ⟨h1, h2⟩
    exact ⟨p1, h1, p2, h2, rfl, rfl⟩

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

set_option maxRecDepth 100000 in
theorem keysC_eq : keysC = tableC.map keyC := by decide

/-- Structural pairwise-distinctness check (Bool-valued, kernel-friendly
    on the small per-state key groups). -/
def pairwiseB : List Nat → Bool
  | [] => true
  | a :: l => l.all (fun b => !(a == b)) && pairwiseB l

def groupState (g : List Nat) : Nat := (g.head?.getD 0) / 256

set_option maxRecDepth 100000 in
theorem keysByStateC_flatten : keysByStateC.flatten = keysC := by decide

set_option maxRecDepth 100000 in
theorem keysByStateC_pairwise :
    keysByStateC.all pairwiseB = true := by decide

set_option maxRecDepth 100000 in
theorem keysByStateC_single :
    keysByStateC.all (fun g => g.all (fun k => k / 256 == groupState g))
      = true := by decide

set_option maxRecDepth 100000 in
theorem groupStates_pairwise :
    pairwiseB (keysByStateC.map groupState) = true := by decide

theorem countP_le_one_of_pairwiseB :
    ∀ (l : List Nat), pairwiseB l = true → ∀ k, l.countP (· == k) ≤ 1 := by
  intro l
  induction l with
  | nil => intro _ k; simp
  | cons a l ih =>
    intro h k
    simp only [pairwiseB, Bool.and_eq_true] at h
    obtain ⟨hall, hpair⟩ := h
    have hih := ih hpair k
    rw [List.countP_cons]
    cases hak : a == k with
    | true =>
      rw [beq_iff_eq] at hak
      have h0 : l.countP (· == k) = 0 := by
        apply countP_eq_zero_of_forall
        intro x hx
        have hxne : !(a == x) = true := (List.all_eq_true.mp hall) x hx
        cases hxk : x == k with
        | false => rfl
        | true =>
          rw [beq_iff_eq] at hxk
          subst hxk
          rw [← hak] at hxne
          simp at hxne
      simp [hak, h0]
    | false => simp [hak, hih]

theorem countP_append_of {α : Type} (p : α → Bool) :
    ∀ (l₁ l₂ : List α), (l₁ ++ l₂).countP p
      = l₁.countP p + l₂.countP p := by
  intro l₁
  induction l₁ with
  | nil => intro l₂; simp
  | cons a l₁ ih =>
    intro l₂
    simp only [List.cons_append, List.countP_cons]
    cases hpa : p a <;> simp [hpa, ih l₂] <;> omega

theorem countP_flatten (p : Nat → Bool) :
    ∀ (l : List (List Nat)), l.flatten.countP p
      = (l.map (fun g => g.countP p)).sum := by
  intro l
  induction l with
  | nil => rfl
  | cons g gs ih =>
    simp only [List.flatten_cons, countP_append_of, List.map_cons,
      List.sum_cons, ih]

theorem sum_eq_zero_of_countP_one :
    ∀ (l : List Nat), (∀ x ∈ l, x ≤ 1) → l.countP (· == 1) = 0 →
      l.sum = 0 := by
  intro l
  induction l with
  | nil => intro _ _; rfl
  | cons a l ih =>
    intro hle h0
    have ha : a ≤ 1 := hle a (by simp)
    have hle' : ∀ x ∈ l, x ≤ 1 :=
      fun x hx => hle x (List.mem_cons_of_mem a hx)
    have hcount : l.countP (· == 1) = 0 := by
      rw [List.countP_cons] at h0
      cases ha1 : a == 1 with
      | true => simp [ha1] at h0
      | false => simpa [ha1] using h0
    have ha0 : a = 0 := by
      cases ha1 : a == 1 with
      | true =>
        rw [beq_iff_eq] at ha1
        rw [List.countP_cons, ha1] at h0
        simp at h0
      | false =>
        have hne : a ≠ 1 := by
          intro h; rw [h] at ha1; simp at ha1
        omega
    simp [ha0, ih hle' hcount]

theorem sum_le_one :
    ∀ (l : List Nat), (∀ x ∈ l, x ≤ 1) → l.countP (· == 1) ≤ 1 →
      l.sum ≤ 1 := by
  intro l
  induction l with
  | nil => intro _ _; simp
  | cons a l ih =>
    intro hle h1
    have ha : a ≤ 1 := hle a (by simp)
    have hle' : ∀ x ∈ l, x ≤ 1 :=
      fun x hx => hle x (List.mem_cons_of_mem a hx)
    cases ha1 : a == 1 with
    | true =>
      rw [beq_iff_eq] at ha1
      have h0 : l.countP (· == 1) = 0 := by
        have h2 : (a :: l).countP (· == 1) = l.countP (· == 1) + 1 := by
          rw [List.countP_cons, ha1]
          simp
        omega
      have hsum0 : l.sum = 0 := sum_eq_zero_of_countP_one l hle' h0
      simp [ha1, hsum0]
    | false =>
      have ha0 : a = 0 := by
        have hne : a ≠ 1 := by
          intro h; rw [h] at ha1; simp at ha1
        omega
      have h1' : l.countP (· == 1) ≤ 1 := by
        rw [List.countP_cons] at h1
        simpa [ha1] using h1
      simp [ha0, ih hle' h1']

theorem countP_map_le_gen (gstate : List Nat → Nat) (d : Nat) :
    ∀ (groups : List (List Nat)) (k : Nat),
      (∀ g ∈ groups, g.countP (· == k) = 1 → gstate g = k / d) →
      (groups.map (fun g => g.countP (· == k))).countP (· == 1)
        ≤ (groups.map gstate).countP (· == k / d) := by
  intro groups
  induction groups with
  | nil => intro k _; simp
  | cons g gs ih =>
    intro k h
    have hih := ih k (fun g' hg' => h g' (List.mem_cons_of_mem g hg'))
    rw [List.countP_map, List.countP_map] at hih
    simp only [List.map_cons, List.countP_cons, List.countP_map]
    cases hg1 : g.countP (· == k) == 1 with
    | true =>
      rw [beq_iff_eq] at hg1
      have hgs : gstate g = k / d := h g (by simp) hg1
      simp [hg1, hgs] <;> omega
    | false =>
      cases hgs : gstate g == k / d <;> simp [hg1, hgs] <;> omega

theorem keysC_countP_le_one (k : Nat) : keysC.countP (· == k) ≤ 1 := by
  have hflat : keysC.countP (· == k)
      = (keysByStateC.map (fun g => g.countP (· == k))).sum := by
    rw [← keysByStateC_flatten, countP_flatten]
  rw [hflat]
  apply sum_le_one
  · intro x hx
    obtain ⟨g, hg, hgx⟩ := List.mem_map.mp hx
    rw [← hgx]
    exact countP_le_one_of_pairwiseB g
      ((List.all_eq_true.mp keysByStateC_pairwise) g hg) k
  · calc (keysByStateC.map (fun g => g.countP (· == k))).countP (· == 1)
        ≤ (keysByStateC.map groupState).countP (· == k / 256) := by
          apply countP_map_le_gen
          intro g hg hg1
          have hpos : 0 < g.countP (· == k) := by rw [hg1]; exact Nat.one_pos
          obtain ⟨x, hx, hxk⟩ := countP_pos_exists _ g hpos
          rw [beq_iff_eq] at hxk
          have hsingle := (List.all_eq_true.mp keysByStateC_single) g hg
          have hk := (List.all_eq_true.mp hsingle) x hx
          rw [beq_iff_eq] at hk
          rw [hxk] at hk
          exact hk.symm
      _ ≤ 1 := countP_le_one_of_pairwiseB _ groupStates_pairwise _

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
theorem kindPreservedC_true : kindPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem firesC_count : (tableC.filter firesC).length = 1008 := by decide

set_option maxRecDepth 100000 in
theorem firesC_never_count :
    (tableC.filter (fun r => !firesC r)).length = 316 := by decide

set_option maxRecDepth 100000 in
theorem impossibleC_count :
    ((listProduct R2C tableC).filter (fun p => impossibleRowC p.1 p.2)).length
      = 316 := by decide

set_option maxRecDepth 100000 in
theorem firingsC_count :
    ((listProduct R2C tableC).filter (fun p => enabledC p.1 p.2)).length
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
  have h1C : codeNode n₁ ∈ R2C := by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn₁
  have h2C : codeNode n₂ ∈ R2C := by rw [R2C_eq]; exact List.mem_map_of_mem (f := codeNode) hn₂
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
  have h1C : rowCode r₁ ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₁
  have h2C : rowCode r₂ ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₂
  have hkeyeq : keyC (rowCode r₁) = keyC (rowCode r₂) := by
    simp only [keyC, rowCode, hs, hy]
  obtain ⟨i, hi⟩ := mem_getElem?_exists h1C
  obtain ⟨j, hj⟩ := mem_getElem?_exists h2C
  have hki : keysC[i]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hi]
  have hkj : keysC[j]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hj, hkeyeq]
  have hcount : keysC.countP (· == keyC (rowCode r₁)) ≤ 1 :=
    keysC_countP_le_one _
  have hij : i = j :=
    countP_le_one_unique _ keysC i j _ _ hcount hki hkj (by simp) (by simp)
  have hcode : rowCode r₁ = rowCode r₂ := by
    rw [← Option.some.injEq, ← hi, ← hj, hij]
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
    ((listProduct R1C tableC).filter
      (fun p => enabledC (p.1.1, p.1.2.1) p.2)).length = 1204 := by decide

set_option maxRecDepth 100000 in
theorem impossibleC1_count :
    ((listProduct R1C tableC).filter
      (fun p => impossibleRowC (p.1.1, p.1.2.1) p.2)).length = 500 := by decide

theorem R1_closed_rows :
    ∀ n ∈ R1, ∀ r ∈ table, enabled1 n r = true → succ1 n r ∈ R1 := by
  intro n hn r hr hen
  have hnC : codeNode1 n ∈ R1C := by rw [R1C_eq]; exact List.mem_map_of_mem (f := codeNode1) hn
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp closedC1_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  have henC : enabledC ((codeNode1 n).1, (codeNode1 n).2.1) (rowCode r)
      = true := by
    have := enabledC_code (n.1, n.2.1) r
    simp only [codeNode, codeNode1] at this ⊢
    rw [this]; exact hen
  rw [henC] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  obtain ⟨m, hm, hmeq⟩ := List.any_eq_true.mp h2
  rw [Bool.and_eq_true, Bool.and_eq_true, beq_iff_eq, beq_iff_eq,
    beq_iff_eq] at hmeq
  rw [R1C_eq] at hm
  obtain ⟨n', hn', hcode⟩ := List.mem_map.mp hm
  have heq : codeNode1 n' = codeNode1 (succ1 n r) := by
    rw [hcode, ← succC1_code]
    exact Prod.ext hmeq.1.1 (Prod.ext hmeq.1.2 hmeq.2)
  have : n' = succ1 n r := codeNode1_inj heq
  rwa [this] at hn'

theorem R1_no_dangerous_rows :
    ∀ n ∈ R1, ∀ r ∈ table, dangerous (n.1, n.2.1) r = false := by
  intro n hn r hr
  have hnC : codeNode1 n ∈ R1C := by rw [R1C_eq]; exact List.mem_map_of_mem (f := codeNode1) hn
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp noDangerousC1_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  have hdc : dangerousC ((codeNode1 n).1, (codeNode1 n).2.1) (rowCode r)
      = dangerous (n.1, n.2.1) r := by
    have := dangerousC_code (n.1, n.2.1) r
    simp only [codeNode, codeNode1] at this ⊢
    exact this
  rw [hdc] at h2
  cases hd : dangerous (n.1, n.2.1) r with
  | false => rfl
  | true => simp [hd] at h2

theorem R1_L2 :
    ∀ n ∈ R1, ∀ r ∈ table, enabled1 n r = true → clearRow r = true →
      Vec.bit n.2.2 r.2.1.kind = true := by
  intro n hn r hr hen hclear
  have hnC : codeNode1 n ∈ R1C := by rw [R1C_eq]; exact List.mem_map_of_mem (f := codeNode1) hn
  have hrC : rowCode r ∈ tableC := by rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp l2C1_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  have henC : enabledC ((codeNode1 n).1, (codeNode1 n).2.1) (rowCode r)
      = true := by
    have := enabledC_code (n.1, n.2.1) r
    simp only [codeNode, codeNode1] at this ⊢
    rw [this]; exact hen
  have hclearC : (markOf (rowCode r).2.1 && !markOf (rowCode r).2.2.2.1)
      = true := by
    simp only [rowCode, markOf_symCode]
    exact hclear
  rw [henC] at h2
  simp only [Bool.true_and] at h2
  rw [hclearC] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  simp only [codeNode1, rowCode, kindOf_symCode,
    bitOf_vecCode _ (Sym.kind_lt_three r.2.1)] at h2
  exact h2

theorem R1_proj : ∀ n ∈ R1, (n.1, n.2.1) ∈ R2 := by
  intro n hn
  have hnC : codeNode1 n ∈ R1C := by rw [R1C_eq]; exact List.mem_map_of_mem (f := codeNode1) hn
  have h := (List.all_eq_true.mp projC1_true) _ hnC
  obtain ⟨m, hm, hmeq⟩ := List.any_eq_true.mp h
  rw [Bool.and_eq_true, beq_iff_eq, beq_iff_eq] at hmeq
  rw [R2C_eq] at hm
  obtain ⟨n', hn', hcode⟩ := List.mem_map.mp hm
  have heq : codeNode n' = codeNode (n.1, n.2.1) := by
    rw [hcode]
    exact Prod.ext hmeq.1 hmeq.2
  have : n' = (n.1, n.2.1) := codeNode_inj heq
  rwa [this] at hn'



end MStar

namespace MSat

abbrev Row := State × Sym × State × Sym × Move

/-- Symbol kind: B = 0, L = 1, S = 2, V = 3, hash = 4, bar = 5, dollar = 6. -/
def Sym.kind : Sym → Nat
  | .B _ _ _ => 0
  | .L _ _ => 1
  | .S _ _ _ => 2
  | .V _ => 3
  | .hash => 4
  | .bar => 5
  | .dollar => 6

/-- The four mark bits: 0 = β (on B), 1 = α (on L), 2 = d (on S), 3 = σ (on S). -/
def markBit : Nat → Sym → Bool
  | 0, .B _ beta _ => beta
  | 1, .L _ alpha => alpha
  | 2, .S _ d _ => d
  | 3, .S _ _ sigma => sigma
  | _, _ => false

abbrev Vec4 := Bool × Bool × Bool × Bool

/-- Vec4 bit order: (β, α, d, σ). -/
def Vec4.bit (v : Vec4) : Nat → Bool
  | 0 => v.1
  | 1 => v.2.1
  | 2 => v.2.2.1
  | _ => v.2.2.2

def Vec4.setBit (v : Vec4) : Nat → Vec4
  | 0 => (true, v.2.1, v.2.2.1, v.2.2.2)
  | 1 => (v.1, true, v.2.2.1, v.2.2.2)
  | 2 => (v.1, v.2.1, true, v.2.2.2)
  | _ => (v.1, v.2.1, v.2.2.1, true)

def Vec4.clearBit (v : Vec4) : Nat → Vec4
  | 0 => (false, v.2.1, v.2.2.1, v.2.2.2)
  | 1 => (v.1, false, v.2.2.1, v.2.2.2)
  | 2 => (v.1, v.2.1, false, v.2.2.2)
  | _ => (v.1, v.2.1, v.2.2.1, false)

-- ============================================================================
-- Nat codes
-- ============================================================================

def stateCode : State → Nat
  | .START => 0
  | .AFTERHASH => 1
  | .LITSTART neg => 2 + (if neg then 1 else 0)
  | .LIT1 neg => 4 + (if neg then 1 else 0)
  | .TOFIRST neg => 6 + (if neg then 1 else 0)
  | .FINDA neg eq => 8 + 2 * (if neg then 1 else 0) + (if eq then 1 else 0)
  | .PEEK neg x eq => 12 + 4 * (if neg then 1 else 0) + 2 * (if x then 1 else 0)
      + (if eq then 1 else 0)
  | .FINDB neg x more eq => 20 + 8 * (if neg then 1 else 0)
      + 4 * (if x then 1 else 0) + 2 * (if more then 1 else 0)
      + (if eq then 1 else 0)
  | .SETB neg eq => 36 + 2 * (if neg then 1 else 0) + (if eq then 1 else 0)
  | .ENDCMP neg eq => 40 + 2 * (if neg then 1 else 0) + (if eq then 1 else 0)
  | .TOLIT t => 44 + (if t then 1 else 0)
  | .SKIPLB sat => 46 + (if sat then 1 else 0)
  | .NEXTCL => 48
  | .NEXTBLK neg => 49 + (if neg then 1 else 0)
  | .RETRY neg => 51 + (if neg then 1 else 0)
  | .RETRY1 neg => 53 + (if neg then 1 else 0)
  | .FAILLEFT => 55
  | .INC => 56
  | .ACC => 57
  | .REJ => 58

def stateOfCode : Nat → State
  | 0 => .START
  | 1 => .AFTERHASH
  | 2 => .LITSTART false | 3 => .LITSTART true
  | 4 => .LIT1 false | 5 => .LIT1 true
  | 6 => .TOFIRST false | 7 => .TOFIRST true
  | 8 => .FINDA false false | 9 => .FINDA false true
  | 10 => .FINDA true false | 11 => .FINDA true true
  | 12 => .PEEK false false false | 13 => .PEEK false false true
  | 14 => .PEEK false true false | 15 => .PEEK false true true
  | 16 => .PEEK true false false | 17 => .PEEK true false true
  | 18 => .PEEK true true false | 19 => .PEEK true true true
  | 20 => .FINDB false false false false | 21 => .FINDB false false false true
  | 22 => .FINDB false false true false | 23 => .FINDB false false true true
  | 24 => .FINDB false true false false | 25 => .FINDB false true false true
  | 26 => .FINDB false true true false | 27 => .FINDB false true true true
  | 28 => .FINDB true false false false | 29 => .FINDB true false false true
  | 30 => .FINDB true false true false | 31 => .FINDB true false true true
  | 32 => .FINDB true true false false | 33 => .FINDB true true false true
  | 34 => .FINDB true true true false | 35 => .FINDB true true true true
  | 36 => .SETB false false | 37 => .SETB false true
  | 38 => .SETB true false | 39 => .SETB true true
  | 40 => .ENDCMP false false | 41 => .ENDCMP false true
  | 42 => .ENDCMP true false | 43 => .ENDCMP true true
  | 44 => .TOLIT false | 45 => .TOLIT true
  | 46 => .SKIPLB false | 47 => .SKIPLB true
  | 48 => .NEXTCL
  | 49 => .NEXTBLK false | 50 => .NEXTBLK true
  | 51 => .RETRY false | 52 => .RETRY true
  | 53 => .RETRY1 false | 54 => .RETRY1 true
  | 55 => .FAILLEFT
  | 56 => .INC
  | 57 => .ACC
  | _ => .REJ

theorem mem_allStates (s : State) : s ∈ allStates := by
  cases s with
  | START => simp [allStates]
  | AFTERHASH => simp [allStates]
  | LITSTART neg => cases neg <;> simp [allStates]
  | LIT1 neg => cases neg <;> simp [allStates]
  | TOFIRST neg => cases neg <;> simp [allStates]
  | FINDA neg eq => cases neg <;> cases eq <;> simp [allStates]
  | PEEK neg x eq => cases neg <;> cases x <;> cases eq <;> simp [allStates]
  | FINDB neg x more eq => cases neg <;> cases x <;> cases more <;> cases eq <;>
      simp [allStates]
  | SETB neg eq => cases neg <;> cases eq <;> simp [allStates]
  | ENDCMP neg eq => cases neg <;> cases eq <;> simp [allStates]
  | TOLIT t => cases t <;> simp [allStates]
  | SKIPLB sat => cases sat <;> simp [allStates]
  | NEXTCL => simp [allStates]
  | NEXTBLK neg => cases neg <;> simp [allStates]
  | RETRY neg => cases neg <;> simp [allStates]
  | RETRY1 neg => cases neg <;> simp [allStates]
  | FAILLEFT => simp [allStates]
  | INC => simp [allStates]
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

/-- Base-state index (20 bases). -/
def baseOf : State → Nat
  | .START => 0
  | .AFTERHASH => 1
  | .LITSTART _ => 2
  | .LIT1 _ => 3
  | .TOFIRST _ => 4
  | .FINDA _ _ => 5
  | .PEEK _ _ _ => 6
  | .FINDB _ _ _ _ => 7
  | .SETB _ _ => 8
  | .ENDCMP _ _ => 9
  | .TOLIT _ => 10
  | .SKIPLB _ => 11
  | .NEXTCL => 12
  | .NEXTBLK _ => 13
  | .RETRY _ => 14
  | .RETRY1 _ => 15
  | .FAILLEFT => 16
  | .INC => 17
  | .ACC => 18
  | .REJ => 19

def baseOfCode (c : Nat) : Nat :=
  if c < 2 then c
  else if c < 4 then 2
  else if c < 6 then 3
  else if c < 8 then 4
  else if c < 12 then 5
  else if c < 20 then 6
  else if c < 36 then 7
  else if c < 40 then 8
  else if c < 44 then 9
  else if c < 46 then 10
  else if c < 48 then 11
  else if c == 48 then 12
  else if c < 51 then 13
  else if c < 53 then 14
  else if c < 55 then 15
  else if c == 55 then 16
  else if c == 56 then 17
  else if c == 57 then 18
  else 19

theorem baseOfCode_stateCode (s : State) :
    baseOfCode (stateCode s) = baseOf s := by
  have h : ∀ s ∈ allStates, baseOfCode (stateCode s) = baseOf s := by decide
  exact h s (mem_allStates s)

/-- Symbol code: kind * 64 + payload. -/
def symCode : Sym → Nat
  | .B bit beta f => (if bit then 4 else 0) + (if beta then 2 else 0)
      + (if f then 1 else 0)
  | .L bit alpha => 64 + (if bit then 2 else 0) + (if alpha then 1 else 0)
  | .S neg d sigma => 128 + (if neg then 4 else 0) + (if d then 2 else 0)
      + (if sigma then 1 else 0)
  | .V v => 192 + (if v then 1 else 0)
  | .hash => 256
  | .bar => 320
  | .dollar => 384

def kindOf (c : Nat) : Nat := c / 64
def betaOf (c : Nat) : Bool := kindOf c == 0 && (c / 2) % 2 == 1
def alphaOf (c : Nat) : Bool := kindOf c == 1 && c % 2 == 1
def dOf (c : Nat) : Bool := kindOf c == 2 && (c / 2) % 2 == 1
def sigmaOf (c : Nat) : Bool := kindOf c == 2 && c % 2 == 1

def markBitC : Nat → Nat → Bool
  | 0, c => betaOf c
  | 1, c => alphaOf c
  | 2, c => dOf c
  | _, c => sigmaOf c

def symOfCode (c : Nat) : Sym :=
  match c / 64 with
  | 0 => .B ((c / 4) % 2 == 1) ((c / 2) % 2 == 1) (c % 2 == 1)
  | 1 => .L ((c / 2) % 2 == 1) (c % 2 == 1)
  | 2 => .S ((c / 4) % 2 == 1) ((c / 2) % 2 == 1) (c % 2 == 1)
  | 3 => .V (c % 2 == 1)
  | 4 => .hash
  | 5 => .bar
  | _ => .dollar

theorem mem_allSyms (y : Sym) : y ∈ allSyms := by
  cases y with
  | B bit beta f => cases bit <;> cases beta <;> cases f <;> simp [allSyms]
  | L bit alpha => cases bit <;> cases alpha <;> simp [allSyms]
  | S neg d sigma => cases neg <;> cases d <;> cases sigma <;> simp [allSyms]
  | V v => cases v <;> simp [allSyms]
  | hash => simp [allSyms]
  | bar => simp [allSyms]
  | dollar => simp [allSyms]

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

theorem markBitC_symCode (b : Nat) (hb : b < 4) (y : Sym) :
    markBitC b (symCode y) = markBit b y := by
  have h : ∀ y ∈ allSyms, ∀ b ∈ [0, 1, 2, 3],
      markBitC b (symCode y) = markBit b y := by decide
  exact nat_lt_four_cases (P := fun b => markBitC b (symCode y) = markBit b y)
    (h y (mem_allSyms y) 0 (by simp)) (h y (mem_allSyms y) 1 (by simp))
    (h y (mem_allSyms y) 2 (by simp)) (h y (mem_allSyms y) 3 (by simp)) b hb

/-- The S co-location read constraint, structured form. -/
def colocRead (y : Sym) (vecSigma : Bool) : Bool :=
  match y with
  | .S _ d sigma => (sigma && !d) || (d && !sigma && vecSigma)
  | _ => false

def colocReadC (c : Nat) (vecSigma : Bool) : Bool :=
  kindOf c == 2 && ((sigmaOf c && !dOf c) || (dOf c && !sigmaOf c && vecSigma))

theorem colocReadC_symCode (y : Sym) (s : Bool) :
    colocReadC (symCode y) s = colocRead y s := by
  have h : ∀ y ∈ allSyms, ∀ s ∈ [false, true],
      colocReadC (symCode y) s = colocRead y s := by decide
  exact h y (mem_allSyms y) s (by cases s <;> simp)

def mvCode : Move → Nat := MStar.mvCode

def vecCode4 (v : Vec4) : Nat :=
  (if v.1 then 1 else 0) + (if v.2.1 then 2 else 0)
    + (if v.2.2.1 then 4 else 0) + (if v.2.2.2 then 8 else 0)

def vecOfCode4 (n : Nat) : Vec4 :=
  (decide (n % 2 = 1), decide ((n / 2) % 2 = 1), decide ((n / 4) % 2 = 1),
   decide ((n / 8) % 2 = 1))

def allVecs4 : List Vec4 :=
  [(false, false, false, false), (true, false, false, false),
   (false, true, false, false), (true, true, false, false),
   (false, false, true, false), (true, false, true, false),
   (false, true, true, false), (true, true, true, false),
   (false, false, false, true), (true, false, false, true),
   (false, true, false, true), (true, true, false, true),
   (false, false, true, true), (true, false, true, true),
   (false, true, true, true), (true, true, true, true)]

theorem mem_allVecs4 (v : Vec4) : v ∈ allVecs4 := by
  obtain ⟨a, b, c, d⟩ := v
  cases a <;> cases b <;> cases c <;> cases d <;> simp [allVecs4]

theorem vecOfCode4_vecCode4 (v : Vec4) : vecOfCode4 (vecCode4 v) = v := by
  have h : ∀ v ∈ allVecs4, vecOfCode4 (vecCode4 v) = v := by decide
  exact h v (mem_allVecs4 v)

theorem vecCode4_inj : Function.Injective vecCode4 := by
  intro a b h
  have := congrArg vecOfCode4 h
  rwa [vecOfCode4_vecCode4, vecOfCode4_vecCode4] at this

theorem bitOf_vecCode4 (v : Vec4) {k : Nat} (hk : k < 4) :
    MStar.bitOf (vecCode4 v) k = Vec4.bit v k := by
  have h : ∀ v ∈ allVecs4, ∀ k ∈ [0, 1, 2, 3],
      MStar.bitOf (vecCode4 v) k = Vec4.bit v k := by decide
  exact nat_lt_four_cases
    (P := fun k => MStar.bitOf (vecCode4 v) k = Vec4.bit v k)
    (h v (mem_allVecs4 v) 0 (by simp)) (h v (mem_allVecs4 v) 1 (by simp))
    (h v (mem_allVecs4 v) 2 (by simp)) (h v (mem_allVecs4 v) 3 (by simp)) k hk

theorem setBitC_vecCode4 (v : Vec4) {k : Nat} (hk : k < 4) :
    MStar.setBitC (vecCode4 v) k = vecCode4 (Vec4.setBit v k) := by
  have h : ∀ v ∈ allVecs4, ∀ k ∈ [0, 1, 2, 3],
      MStar.setBitC (vecCode4 v) k = vecCode4 (Vec4.setBit v k) := by decide
  exact nat_lt_four_cases
    (P := fun k => MStar.setBitC (vecCode4 v) k = vecCode4 (Vec4.setBit v k))
    (h v (mem_allVecs4 v) 0 (by simp)) (h v (mem_allVecs4 v) 1 (by simp))
    (h v (mem_allVecs4 v) 2 (by simp)) (h v (mem_allVecs4 v) 3 (by simp)) k hk

theorem clearBitC_vecCode4 (v : Vec4) {k : Nat} (hk : k < 4) :
    MStar.clearBitC (vecCode4 v) k = vecCode4 (Vec4.clearBit v k) := by
  have h : ∀ v ∈ allVecs4, ∀ k ∈ [0, 1, 2, 3],
      MStar.clearBitC (vecCode4 v) k = vecCode4 (Vec4.clearBit v k) := by decide
  exact nat_lt_four_cases
    (P := fun k => MStar.clearBitC (vecCode4 v) k = vecCode4 (Vec4.clearBit v k))
    (h v (mem_allVecs4 v) 0 (by simp)) (h v (mem_allVecs4 v) 1 (by simp))
    (h v (mem_allVecs4 v) 2 (by simp)) (h v (mem_allVecs4 v) 3 (by simp)) k hk

-- ============================================================================
-- Coded tables and abstract semantics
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
    cases ha : a.2.2.2.2 <;> cases hb : b.2.2.2.2 <;> simp_all [mvCode, MStar.mvCode]
  exact Prod.ext e1 (Prod.ext e2 (Prod.ext e3 (Prod.ext e4 e5)))

def codeNode (n : State × Vec4) : Nat × Nat := (stateCode n.1, vecCode4 n.2)

theorem codeNode_inj : Function.Injective codeNode := by
  intro a b h
  simp only [codeNode, Prod.mk.injEq] at h
  exact Prod.ext (stateCode_inj h.1) (vecCode4_inj h.2)

set_option maxRecDepth 100000 in
theorem tableC_eq : tableC = table.map rowCode := by decide

theorem RC_eq : RC = R.map codeNode := by decide

theorem allStatesC_eq : allStatesC = allStates.map stateCode := by decide

theorem allSymsC_eq : allSymsC = allSyms.map symCode := by decide

def keyC (r : RowC) : Nat := r.1 * 512 + r.2.1

set_option maxRecDepth 100000 in
theorem keysC_eq : keysC = tableC.map keyC := by decide

/-- Structured impossibility of row `r` at node `n`: a marked bit absent,
    or an S read violating σ ⊆ d co-location. -/
def impossible (n : State × Vec4) (r : Row) : Bool :=
  (markBit 0 r.2.1 && !Vec4.bit n.2 0) ||
  (markBit 1 r.2.1 && !Vec4.bit n.2 1) ||
  (markBit 2 r.2.1 && !Vec4.bit n.2 2) ||
  (markBit 3 r.2.1 && !Vec4.bit n.2 3) ||
  colocRead r.2.1 (Vec4.bit n.2 3)

/-- Structured dangerousness: some bit set while present. -/
def dangerous (n : State × Vec4) (r : Row) : Bool :=
  decide (r.1 = n.1) &&
  ((!markBit 0 r.2.1 && markBit 0 r.2.2.2.1 && Vec4.bit n.2 0) ||
   (!markBit 1 r.2.1 && markBit 1 r.2.2.2.1 && Vec4.bit n.2 1) ||
   (!markBit 2 r.2.1 && markBit 2 r.2.2.2.1 && Vec4.bit n.2 2) ||
   (!markBit 3 r.2.1 && markBit 3 r.2.2.2.1 && Vec4.bit n.2 3))

def enabled (n : State × Vec4) (r : Row) : Bool :=
  decide (r.1 = n.1) && !impossible n r && !dangerous n r

def updateBit (v : Vec4) (b : Nat) (rd wr : Bool) : Vec4 :=
  if rd && !wr then Vec4.clearBit v b
  else if !rd && wr then Vec4.setBit v b
  else v

def updateVec4 (v : Vec4) (r : Row) : Vec4 :=
  updateBit (updateBit (updateBit (updateBit v 0
    (markBit 0 r.2.1) (markBit 0 r.2.2.2.1)) 1
    (markBit 1 r.2.1) (markBit 1 r.2.2.2.1)) 2
    (markBit 2 r.2.1) (markBit 2 r.2.2.2.1)) 3
    (markBit 3 r.2.1) (markBit 3 r.2.2.2.1)

def succ (n : State × Vec4) (r : Row) : State × Vec4 :=
  (r.2.2.1, updateVec4 n.2 r)

def impossibleC (n : Nat × Nat) (r : RowC) : Bool :=
  (markBitC 0 r.2.1 && !MStar.bitOf n.2 0) ||
  (markBitC 1 r.2.1 && !MStar.bitOf n.2 1) ||
  (markBitC 2 r.2.1 && !MStar.bitOf n.2 2) ||
  (markBitC 3 r.2.1 && !MStar.bitOf n.2 3) ||
  colocReadC r.2.1 (MStar.bitOf n.2 3)

def dangerousC (n : Nat × Nat) (r : RowC) : Bool :=
  (r.1 == n.1) &&
  ((!markBitC 0 r.2.1 && markBitC 0 r.2.2.2.1 && MStar.bitOf n.2 0) ||
   (!markBitC 1 r.2.1 && markBitC 1 r.2.2.2.1 && MStar.bitOf n.2 1) ||
   (!markBitC 2 r.2.1 && markBitC 2 r.2.2.2.1 && MStar.bitOf n.2 2) ||
   (!markBitC 3 r.2.1 && markBitC 3 r.2.2.2.1 && MStar.bitOf n.2 3))

def enabledC (n : Nat × Nat) (r : RowC) : Bool :=
  (r.1 == n.1) && !impossibleC n r && !dangerousC n r

def updateBitC (v : Nat) (b : Nat) (rd wr : Bool) : Nat :=
  if rd && !wr then MStar.clearBitC v b
  else if !rd && wr then MStar.setBitC v b
  else v

def updateVec4C (v : Nat) (r : RowC) : Nat :=
  updateBitC (updateBitC (updateBitC (updateBitC v 0
    (markBitC 0 r.2.1) (markBitC 0 r.2.2.2.1)) 1
    (markBitC 1 r.2.1) (markBitC 1 r.2.2.2.1)) 2
    (markBitC 2 r.2.1) (markBitC 2 r.2.2.2.1)) 3
    (markBitC 3 r.2.1) (markBitC 3 r.2.2.2.1)

def succC (n : Nat × Nat) (r : RowC) : Nat × Nat :=
  (r.2.2.1, updateVec4C n.2 r)

theorem impossibleC_code (n : State × Vec4) (r : Row) :
    impossibleC (codeNode n) (rowCode r) = impossible n r := by
  simp only [impossibleC, impossible, codeNode, rowCode,
    markBitC_symCode 0 (by omega), markBitC_symCode 1 (by omega),
    markBitC_symCode 2 (by omega), markBitC_symCode 3 (by omega),
    bitOf_vecCode4 _ (by omega : (0:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (1:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (2:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (3:Nat) < 4),
    colocReadC_symCode]

theorem dangerousC_code (n : State × Vec4) (r : Row) :
    dangerousC (codeNode n) (rowCode r) = dangerous n r := by
  simp only [dangerousC, dangerous, codeNode, rowCode, stateCode_beq,
    markBitC_symCode 0 (by omega), markBitC_symCode 1 (by omega),
    markBitC_symCode 2 (by omega), markBitC_symCode 3 (by omega),
    bitOf_vecCode4 _ (by omega : (0:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (1:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (2:Nat) < 4),
    bitOf_vecCode4 _ (by omega : (3:Nat) < 4)]

theorem enabledC_code (n : State × Vec4) (r : Row) :
    enabledC (codeNode n) (rowCode r) = enabled n r := by
  unfold enabledC enabled
  rw [impossibleC_code, dangerousC_code]
  simp [codeNode, rowCode, stateCode_beq]

theorem updateBitC_code (v : Vec4) {b : Nat} (hb : b < 4) (rd wr : Bool) :
    updateBitC (vecCode4 v) b rd wr = vecCode4 (updateBit v b rd wr) := by
  unfold updateBitC updateBit
  split
  · exact clearBitC_vecCode4 v hb
  · split
    · exact setBitC_vecCode4 v hb
    · rfl

theorem updateVec4C_code (v : Vec4) (r : Row) :
    updateVec4C (vecCode4 v) (rowCode r) = vecCode4 (updateVec4 v r) := by
  simp only [updateVec4C, updateVec4, rowCode,
    markBitC_symCode 0 (by omega), markBitC_symCode 1 (by omega),
    markBitC_symCode 2 (by omega), markBitC_symCode 3 (by omega),
    updateBitC_code _ (by omega : (0:Nat) < 4),
    updateBitC_code _ (by omega : (1:Nat) < 4),
    updateBitC_code _ (by omega : (2:Nat) < 4),
    updateBitC_code _ (by omega : (3:Nat) < 4)]

theorem succC_code (n : State × Vec4) (r : Row) :
    succC (codeNode n) (rowCode r) = codeNode (succ n r) := by
  exact Prod.ext rfl (updateVec4C_code n.2 r)

-- Checkers

def closedC : Bool :=
  RC.all fun n => tableC.all fun r =>
    !enabledC n r ||
      RC.any fun m => m.1 == (succC n r).1 && m.2 == (succC n r).2

def noDangerousC : Bool :=
  RC.all fun n => tableC.all fun r => !dangerousC n r

/-- (β, α, d) entry uniqueness: σ may vary. REJ (base 19) is exempt:
    it is halting (no rows) and is entered with d both 0 and 1, which
    is immaterial since no step reads the vector after REJ. -/
def entryUnique3C : Bool :=
  RC.all fun n₁ => RC.all fun n₂ =>
    !(n₁.1 == n₂.1) || baseOfCode n₁.1 == 19 || (n₁.2 % 8 == n₂.2 % 8)

def firesC (r : RowC) : Bool := RC.any fun n => enabledC n r

def pairwiseB : List Nat → Bool := MStar.pairwiseB

def groupState (g : List Nat) : Nat := (g.head?.getD 0) / 512

set_option maxRecDepth 100000 in
theorem keysByStateC_flatten : keysByStateC.flatten = keysC := by decide

set_option maxRecDepth 100000 in
theorem keysByStateC_pairwise :
    keysByStateC.all pairwiseB = true := by decide

set_option maxRecDepth 100000 in
theorem keysByStateC_single :
    keysByStateC.all (fun g => g.all (fun k => k / 512 == groupState g))
      = true := by decide

set_option maxRecDepth 100000 in
theorem groupStates_pairwise :
    pairwiseB (keysByStateC.map groupState) = true := by decide

theorem keysC_countP_le_one (k : Nat) : keysC.countP (· == k) ≤ 1 := by
  have hflat : keysC.countP (· == k)
      = (keysByStateC.map (fun g => g.countP (· == k))).sum := by
    rw [← keysByStateC_flatten, MStar.countP_flatten]
  rw [hflat]
  apply MStar.sum_le_one
  · intro x hx
    obtain ⟨g, hg, hgx⟩ := List.mem_map.mp hx
    rw [← hgx]
    exact MStar.countP_le_one_of_pairwiseB g
      ((List.all_eq_true.mp keysByStateC_pairwise) g hg) k
  · calc (keysByStateC.map (fun g => g.countP (· == k))).countP (· == 1)
        ≤ (keysByStateC.map groupState).countP (· == k / 512) := by
          apply MStar.countP_map_le_gen
          intro g hg hg1
          have hpos : 0 < g.countP (· == k) := by rw [hg1]; exact Nat.one_pos
          obtain ⟨x, hx, hxk⟩ := countP_pos_exists _ g hpos
          rw [beq_iff_eq] at hxk
          have hsingle := (List.all_eq_true.mp keysByStateC_single) g hg
          have hk := (List.all_eq_true.mp hsingle) x hx
          rw [beq_iff_eq] at hk
          rw [hxk] at hk
          exact hk.symm
      _ ≤ 1 := MStar.countP_le_one_of_pairwiseB _ groupStates_pairwise _

def kindPreservedC : Bool :=
  tableC.all fun r => kindOf r.2.2.2.1 == kindOf r.2.1

/-- σ-write discipline: a row writing σ = 1 with d = 0 only does so
    when reading σ = 1 with d = 0 (identity writes on such cells,
    which never occur on an invariant tape by σ ⊆ d co-location).
    No row sets σ from 0 without also writing d = 1. -/
def sigmaWriteC : Bool :=
  tableC.all fun r => !sigmaOf r.2.2.2.1 || dOf r.2.2.2.1 ||
    (sigmaOf r.2.1 && !dOf r.2.1)

def findbBetaC : Bool :=
  RC.all fun n => !(baseOfCode n.1 == 7) || MStar.bitOf n.2 0

def findaSyncC : Bool :=
  RC.all fun n => !(baseOfCode n.1 == 5) ||
    (MStar.bitOf n.2 0 && MStar.bitOf n.2 1 && MStar.bitOf n.2 2)

def endcmpC : Bool :=
  RC.all fun n => !(baseOfCode n.1 == 9) ||
    (!MStar.bitOf n.2 0 && !MStar.bitOf n.2 1)

def setbC : Bool :=
  RC.all fun n => !(baseOfCode n.1 == 8) ||
    (!MStar.bitOf n.2 0 && MStar.bitOf n.2 1)

def nextblkC : Bool :=
  RC.all fun n => !(baseOfCode n.1 == 13) ||
    (!MStar.bitOf n.2 0 && !MStar.bitOf n.2 1)

def sigmaDC : Bool :=
  RC.all fun n => !MStar.bitOf n.2 3 || MStar.bitOf n.2 2

def zeroVecC : Bool :=
  RC.all fun n =>
    !(baseOfCode n.1 == 1 || baseOfCode n.1 == 11 || baseOfCode n.1 == 12 ||
      baseOfCode n.1 == 17) || n.2 == 0

set_option maxRecDepth 100000 in
theorem closedC_true : closedC = true := by decide

set_option maxRecDepth 100000 in
theorem noDangerousC_true : noDangerousC = true := by decide

set_option maxRecDepth 100000 in
theorem entryUnique3C_true : entryUnique3C = true := by decide

set_option maxRecDepth 100000 in
theorem kindPreservedC_true : kindPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem sigmaWriteC_true : sigmaWriteC = true := by decide

set_option maxRecDepth 100000 in
theorem findbBetaC_true : findbBetaC = true := by decide

set_option maxRecDepth 100000 in
theorem findaSyncC_true : findaSyncC = true := by decide

set_option maxRecDepth 100000 in
theorem endcmpC_true : endcmpC = true := by decide

set_option maxRecDepth 100000 in
theorem setbC_true : setbC = true := by decide

set_option maxRecDepth 100000 in
theorem nextblkC_true : nextblkC = true := by decide

set_option maxRecDepth 100000 in
theorem sigmaDC_true : sigmaDC = true := by decide

set_option maxRecDepth 100000 in
theorem zeroVecC_true : zeroVecC = true := by decide

set_option maxRecDepth 100000 in
theorem firesC_count : (tableC.filter firesC).length = 827 := by decide

set_option maxRecDepth 100000 in
theorem firesC_never_count :
    (tableC.filter (fun r => !firesC r)).length = 172 := by decide

set_option maxRecDepth 100000 in
theorem table_length : table.length = 999 := by decide

theorem allStates_length : allStates.length = 59 := by decide
theorem allSyms_length : allSyms.length = 25 := by decide
theorem R_length : R.length = 111 := by decide

set_option maxRecDepth 100000 in
theorem R_init : (State.START, (false, false, false, false)) ∈ R := by decide



theorem table_all_of_code {P : Row → Bool} {Pc : RowC → Bool}
    (hcorr : ∀ r, Pc (rowCode r) = P r) (h : tableC.all Pc = true) :
    ∀ r ∈ table, P r = true := by
  intro r hr
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have := (List.all_eq_true.mp h) _ hrC
  rwa [hcorr] at this

theorem table_count_of_code {P : Row → Bool} {Pc : RowC → Bool} {n : Nat}
    (hcorr : ∀ r ∈ table, Pc (rowCode r) = P r)
    (h : (tableC.filter Pc).length = n) : (table.filter P).length = n := by
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter (Pc ∘ rowCode) = table.filter P :=
    MStar.filter_congr' table (fun r hr => hcorr r hr)
  rwa [hcong] at h

theorem R_closed_rows :
    ∀ n ∈ R, ∀ r ∈ table, enabled n r = true → succ n r ∈ R := by
  intro n hn r hr hen
  have hnC : codeNode n ∈ RC := by
    rw [RC_eq]; exact List.mem_map_of_mem (f := codeNode) hn
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp closedC_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  rw [enabledC_code, hen] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  obtain ⟨m, hm, hmeq⟩ := List.any_eq_true.mp h2
  rw [Bool.and_eq_true, beq_iff_eq, beq_iff_eq] at hmeq
  rw [RC_eq] at hm
  obtain ⟨n', hn', hcode⟩ := List.mem_map.mp hm
  have heq : codeNode n' = codeNode (succ n r) := by
    rw [hcode, ← succC_code]
    exact Prod.ext hmeq.1 hmeq.2
  have : n' = succ n r := codeNode_inj heq
  rwa [this] at hn'

theorem R_no_dangerous_rows :
    ∀ n ∈ R, ∀ r ∈ table, dangerous n r = false := by
  intro n hn r hr
  have hnC : codeNode n ∈ RC := by
    rw [RC_eq]; exact List.mem_map_of_mem (f := codeNode) hn
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h1 := (List.all_eq_true.mp noDangerousC_true) _ hnC
  have h2 := (List.all_eq_true.mp h1) _ hrC
  rw [dangerousC_code] at h2
  cases hd : dangerous n r with
  | false => rfl
  | true => simp [hd] at h2

theorem baseOf_eq_nineteen {s : State} (h : baseOf s = 19) :
    s = State.REJ := by
  cases s <;> simp [baseOf] at h ⊢

theorem R_entry_unique3 :
    ∀ n₁ ∈ R, ∀ n₂ ∈ R, n₁.1 = n₂.1 → n₁.1 ≠ State.REJ →
      (n₁.2.1, n₁.2.2.1, n₁.2.2.2.1) = (n₂.2.1, n₂.2.2.1, n₂.2.2.2.1) := by
  intro n₁ hn₁ n₂ hn₂ hst hrej
  have h1C : codeNode n₁ ∈ RC := by
    rw [RC_eq]; exact List.mem_map_of_mem (f := codeNode) hn₁
  have h2C : codeNode n₂ ∈ RC := by
    rw [RC_eq]; exact List.mem_map_of_mem (f := codeNode) hn₂
  have h1 := (List.all_eq_true.mp entryUnique3C_true) _ h1C
  have h2 := (List.all_eq_true.mp h1) _ h2C
  have hbeq : (codeNode n₁).1 == (codeNode n₂).1 := by
    simp [codeNode, hst]
  have hbase : baseOfCode (codeNode n₁).1 ≠ 19 := by
    intro hb
    rw [codeNode, baseOfCode_stateCode] at hb
    exact hrej (baseOf_eq_nineteen hb)
  rw [hbeq] at h2
  simp only [Bool.not_true, Bool.false_or] at h2
  have hmod : vecCode4 n₁.2 % 8 = vecCode4 n₂.2 % 8 := by
    rw [Bool.or_eq_true] at h2
    rcases h2 with hb | hm
    · exact absurd (beq_iff_eq.mp hb) hbase
    · exact beq_iff_eq.mp hm
  have hb : ∀ b, b < 3 → Vec4.bit n₁.2 b = Vec4.bit n₂.2 b := by
    intro b hb
    rw [← bitOf_vecCode4 _ (by omega : b < 4),
      ← bitOf_vecCode4 _ (by omega : b < 4)]
    have hdiv : (vecCode4 n₁.2 / 2 ^ b) % 2 = (vecCode4 n₂.2 / 2 ^ b) % 2 := by
      have e1 : vecCode4 n₁.2 = 8 * (vecCode4 n₁.2 / 8) + vecCode4 n₁.2 % 8 :=
        (Nat.div_add_mod _ _).symm
      have e2 : vecCode4 n₂.2 = 8 * (vecCode4 n₂.2 / 8) + vecCode4 n₂.2 % 8 :=
        (Nat.div_add_mod _ _).symm
      exact nat_lt_three_cases
        (P := fun b => (vecCode4 n₁.2 / 2 ^ b) % 2
          = (vecCode4 n₂.2 / 2 ^ b) % 2)
        (by omega) (by omega) (by omega) b hb
    simp [MStar.bitOf, hdiv]
  exact Prod.ext (hb 0 (by omega))
    (Prod.ext (hb 1 (by omega)) (hb 2 (by omega)))

def fires (r : Row) : Bool := R.any fun n => enabled n r

theorem firesC_code (r : Row) : firesC (rowCode r) = fires r := by
  simp only [firesC, fires, RC_eq, MStar.any_map_eq, enabledC_code]

theorem R_enabled_rows : (table.filter fires).length = 827 := by
  have h := firesC_count
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter (firesC ∘ rowCode) = table.filter fires :=
    MStar.filter_congr' table (fun r _ => firesC_code r)
  rwa [hcong] at h

theorem R_never_fire_rows :
    (table.filter (fun r => !fires r)).length = 172 := by
  have h := firesC_never_count
  rw [tableC_eq, List.filter_map, List.length_map] at h
  have hcong : table.filter ((fun r => !firesC r) ∘ rowCode)
      = table.filter (fun r => !fires r) :=
    MStar.filter_congr' table (fun r _ => by simp [firesC_code r])
  rwa [hcong] at h

theorem table_nodup_pairs :
    ∀ r₁ ∈ table, ∀ r₂ ∈ table, r₁.1 = r₂.1 → r₁.2.1 = r₂.2.1 → r₁ = r₂ := by
  intro r₁ hr₁ r₂ hr₂ hs hy
  have h1C : rowCode r₁ ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₁
  have h2C : rowCode r₂ ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr₂
  have hkeyeq : keyC (rowCode r₁) = keyC (rowCode r₂) := by
    simp only [keyC, rowCode, hs, hy]
  obtain ⟨i, hi⟩ := mem_getElem?_exists h1C
  obtain ⟨j, hj⟩ := mem_getElem?_exists h2C
  have hki : keysC[i]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hi]
  have hkj : keysC[j]? = some (keyC (rowCode r₁)) := by
    simp [keysC_eq, hj, hkeyeq]
  have hcount : keysC.countP (· == keyC (rowCode r₁)) ≤ 1 :=
    keysC_countP_le_one _
  have hij : i = j :=
    countP_le_one_unique _ keysC i j _ _ hcount hki hkj (by simp) (by simp)
  have hcode : rowCode r₁ = rowCode r₂ := by
    rw [← Option.some.injEq, ← hi, ← hj, hij]
  exact rowCode_inj hcode

theorem kind_preserved :
    ∀ r ∈ table, r.2.2.2.1.kind = r.2.1.kind := by
  intro r hr
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h := (List.all_eq_true.mp kindPreservedC_true) _ hrC
  simp only [rowCode, kindOf_symCode, beq_iff_eq] at h
  exact h

theorem sigma_write :
    ∀ r ∈ table, markBit 3 r.2.2.2.1 = true →
      markBit 2 r.2.2.2.1 = true ∨
        (markBit 3 r.2.1 = true ∧ markBit 2 r.2.1 = false) := by
  intro r hr h3
  have hrC : rowCode r ∈ tableC := by
    rw [tableC_eq]; exact List.mem_map_of_mem (f := rowCode) hr
  have h := (List.all_eq_true.mp sigmaWriteC_true) _ hrC
  simp only [rowCode] at h
  have e3w : sigmaOf (symCode r.2.2.2.1) = markBit 3 r.2.2.2.1 := by
    have hh := markBitC_symCode 3 (by omega) r.2.2.2.1
    simpa [markBitC] using hh
  have e2w : dOf (symCode r.2.2.2.1) = markBit 2 r.2.2.2.1 := by
    have hh := markBitC_symCode 2 (by omega) r.2.2.2.1
    simpa [markBitC] using hh
  have e3r : sigmaOf (symCode r.2.1) = markBit 3 r.2.1 := by
    have hh := markBitC_symCode 3 (by omega) r.2.1
    simpa [markBitC] using hh
  have e2r : dOf (symCode r.2.1) = markBit 2 r.2.1 := by
    have hh := markBitC_symCode 2 (by omega) r.2.1
    simpa [markBitC] using hh
  rw [e3w, e2w, e3r, e2r, h3] at h
  simp only [Bool.not_true, Bool.false_or, Bool.or_eq_true,
    Bool.and_eq_true] at h
  rcases h with h2 | ⟨h3r, h2r⟩
  · exact Or.inl h2
  · exact Or.inr ⟨h3r, by simpa using h2r⟩

-- Synchronisation facts (structured forms of the code checkers).

theorem sync_of_checker {Pc : Nat × Nat → Bool} {P : State × Vec4 → Bool}
    (hcorr : ∀ n, Pc (codeNode n) = P n) (h : RC.all Pc = true) :
    ∀ n ∈ R, P n = true := by
  intro n hn
  have hnC : codeNode n ∈ RC := by
    rw [RC_eq]; exact List.mem_map_of_mem (f := codeNode) hn
  have := (List.all_eq_true.mp h) _ hnC
  rwa [hcorr] at this

theorem findb_beta :
    ∀ n ∈ R, baseOf n.1 = 7 → Vec4.bit n.2 0 = true := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 7) || MStar.bitOf n.2 0)
    (P := fun n => !(baseOf n.1 == 7) || Vec4.bit n.2 0)
    (fun n => by simp [codeNode, baseOfCode_stateCode,
      bitOf_vecCode4 _ (by omega : (0 : Nat) < 4)]) findbBetaC_true n hn
  simp [hb] at h
  exact h

theorem finda_sync :
    ∀ n ∈ R, baseOf n.1 = 5 →
      Vec4.bit n.2 0 = true ∧ Vec4.bit n.2 1 = true ∧
        Vec4.bit n.2 2 = true := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 5) ||
      (MStar.bitOf n.2 0 && MStar.bitOf n.2 1 && MStar.bitOf n.2 2))
    (P := fun n => !(baseOf n.1 == 5) ||
      (Vec4.bit n.2 0 && Vec4.bit n.2 1 && Vec4.bit n.2 2))
    (fun n => by simp [codeNode, baseOfCode_stateCode,
      bitOf_vecCode4 _ (by omega : (0 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (1 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (2 : Nat) < 4)]) findaSyncC_true n hn
  simp [hb] at h
  exact ⟨h.1.1, h.1.2, h.2⟩

theorem endcmp_bits :
    ∀ n ∈ R, baseOf n.1 = 9 →
      Vec4.bit n.2 0 = false ∧ Vec4.bit n.2 1 = false := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 9) ||
      (!MStar.bitOf n.2 0 && !MStar.bitOf n.2 1))
    (P := fun n => !(baseOf n.1 == 9) ||
      (!Vec4.bit n.2 0 && !Vec4.bit n.2 1))
    (fun n => by simp [codeNode, baseOfCode_stateCode,
      bitOf_vecCode4 _ (by omega : (0 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (1 : Nat) < 4)]) endcmpC_true n hn
  simp [hb] at h
  exact h

theorem setb_bits :
    ∀ n ∈ R, baseOf n.1 = 8 →
      Vec4.bit n.2 0 = false ∧ Vec4.bit n.2 1 = true := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 8) ||
      (!MStar.bitOf n.2 0 && MStar.bitOf n.2 1))
    (P := fun n => !(baseOf n.1 == 8) ||
      (!Vec4.bit n.2 0 && Vec4.bit n.2 1))
    (fun n => by simp [codeNode, baseOfCode_stateCode,
      bitOf_vecCode4 _ (by omega : (0 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (1 : Nat) < 4)]) setbC_true n hn
  simp [hb] at h
  exact h

theorem nextblk_bits :
    ∀ n ∈ R, baseOf n.1 = 13 →
      Vec4.bit n.2 0 = false ∧ Vec4.bit n.2 1 = false := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 13) ||
      (!MStar.bitOf n.2 0 && !MStar.bitOf n.2 1))
    (P := fun n => !(baseOf n.1 == 13) ||
      (!Vec4.bit n.2 0 && !Vec4.bit n.2 1))
    (fun n => by simp [codeNode, baseOfCode_stateCode,
      bitOf_vecCode4 _ (by omega : (0 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (1 : Nat) < 4)]) nextblkC_true n hn
  simp [hb] at h
  exact h

theorem sigma_d :
    ∀ n ∈ R, Vec4.bit n.2 3 = true → Vec4.bit n.2 2 = true := by
  intro n hn h3
  have h := sync_of_checker
    (Pc := fun n => !MStar.bitOf n.2 3 || MStar.bitOf n.2 2)
    (P := fun n => !Vec4.bit n.2 3 || Vec4.bit n.2 2)
    (fun n => by simp [codeNode,
      bitOf_vecCode4 _ (by omega : (2 : Nat) < 4),
      bitOf_vecCode4 _ (by omega : (3 : Nat) < 4)]) sigmaDC_true n hn
  simp [h3] at h
  exact h

theorem zero_vec :
    ∀ n ∈ R, baseOf n.1 = 1 ∨ baseOf n.1 = 11 ∨ baseOf n.1 = 12 ∨
      baseOf n.1 = 17 → n.2 = (false, false, false, false) := by
  intro n hn hb
  have h := sync_of_checker
    (Pc := fun n => !(baseOfCode n.1 == 1 || baseOfCode n.1 == 11 ||
      baseOfCode n.1 == 12 || baseOfCode n.1 == 17) || n.2 == 0)
    (P := fun n => !(baseOf n.1 == 1 || baseOf n.1 == 11 ||
      baseOf n.1 == 12 || baseOf n.1 == 17) || vecCode4 n.2 == 0)
    (fun n => by simp [codeNode, baseOfCode_stateCode]) zeroVecC_true n hn
  have h0 : vecCode4 n.2 = 0 := by
    cases hb with
    | inl hb => simp [hb] at h; exact h
    | inr hb =>
      cases hb with
      | inl hb => simp [hb] at h; exact h
      | inr hb =>
        cases hb with
        | inl hb => simp [hb] at h; exact h
        | inr hb => simp [hb] at h; exact h
  have : n.2 = vecOfCode4 (vecCode4 n.2) := (vecOfCode4_vecCode4 n.2).symm
  rw [h0] at this
  exact this


end MSat

end EMOTables

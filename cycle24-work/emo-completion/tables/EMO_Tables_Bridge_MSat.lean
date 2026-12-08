import EMO_Tables_Bridge

namespace EMOTables

namespace MSat

-- M_SAT concrete semantics and bridge
-- ============================================================================

def lookup (s : State) (y : Sym) : Option (State × Sym × Move) :=
  (table.find? fun r => decide (r.1 = s ∧ r.2.1 = y)).map
    fun r => (r.2.2.1, r.2.2.2.1, r.2.2.2.2)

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
    have hmem : r ∈ table := MStar.find?_mem hf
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
    have := MStar.find?_eq_none_forall hf _ h
    simp at this
  | some r =>
    have hmem : r ∈ table := MStar.find?_mem hf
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

def countBit (b : Nat) (tape : List Sym) : Nat :=
  tape.countP (markBit b)

def vecOf4 (tape : List Sym) : Vec4 :=
  (decide (0 < countBit 0 tape), decide (0 < countBit 1 tape),
   decide (0 < countBit 2 tape), decide (0 < countBit 3 tape))

theorem vecOf4_bit (tape : List Sym) {b : Nat} (hb : b < 4) :
    Vec4.bit (vecOf4 tape) b = decide (0 < countBit b tape) := by
  exact nat_lt_four_cases
    (P := fun b => Vec4.bit (vecOf4 tape) b = decide (0 < countBit b tape))
    (by simp [vecOf4, Vec4.bit]) (by simp [vecOf4, Vec4.bit])
    (by simp [vecOf4, Vec4.bit]) (by simp [vecOf4, Vec4.bit]) b hb

theorem vec4_ext {a b : Vec4}
    (h : ∀ k, k < 4 → Vec4.bit a k = Vec4.bit b k) : a = b := by
  obtain ⟨a0, a1, a2, a3⟩ := a
  obtain ⟨b0, b1, b2, b3⟩ := b
  have h0 := h 0 (by omega)
  have h1 := h 1 (by omega)
  have h2 := h 2 (by omega)
  have h3 := h 3 (by omega)
  simp only [Vec4.bit] at h0 h1 h2 h3
  rw [h0, h1, h2, h3]

theorem bit_setBit_self4 (v : Vec4) {k : Nat} (hk : k < 4) :
    Vec4.bit (Vec4.setBit v k) k = true := by
  obtain ⟨a, b, c, d⟩ := v
  exact nat_lt_four_cases
    (P := fun k => Vec4.bit (Vec4.setBit (a, b, c, d) k) k = true)
    rfl rfl rfl rfl k hk

theorem bit_clearBit_self4 (v : Vec4) {k : Nat} (hk : k < 4) :
    Vec4.bit (Vec4.clearBit v k) k = false := by
  obtain ⟨a, b, c, d⟩ := v
  exact nat_lt_four_cases
    (P := fun k => Vec4.bit (Vec4.clearBit (a, b, c, d) k) k = false)
    rfl rfl rfl rfl k hk

theorem bit_setBit_ne4 (v : Vec4) {k j : Nat} (hk : k < 4) (hj : j < 4)
    (h : k ≠ j) : Vec4.bit (Vec4.setBit v j) k = Vec4.bit v k := by
  obtain ⟨a, b, c, d⟩ := v
  exact nat_lt_four_cases
    (P := fun k => ∀ j, j < 4 → k ≠ j →
      Vec4.bit (Vec4.setBit (a, b, c, d) j) k = Vec4.bit (a, b, c, d) k)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (0 : Nat) ≠ j →
        Vec4.bit (Vec4.setBit (a, b, c, d) j) 0 = Vec4.bit (a, b, c, d) 0)
      (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (1 : Nat) ≠ j →
        Vec4.bit (Vec4.setBit (a, b, c, d) j) 1 = Vec4.bit (a, b, c, d) 1)
      (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (2 : Nat) ≠ j →
        Vec4.bit (Vec4.setBit (a, b, c, d) j) 2 = Vec4.bit (a, b, c, d) 2)
      (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (3 : Nat) ≠ j →
        Vec4.bit (Vec4.setBit (a, b, c, d) j) 3 = Vec4.bit (a, b, c, d) 3)
      (fun _ => rfl) (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) j hj h)
    k hk j hj h

theorem bit_clearBit_ne4 (v : Vec4) {k j : Nat} (hk : k < 4) (hj : j < 4)
    (h : k ≠ j) : Vec4.bit (Vec4.clearBit v j) k = Vec4.bit v k := by
  obtain ⟨a, b, c, d⟩ := v
  exact nat_lt_four_cases
    (P := fun k => ∀ j, j < 4 → k ≠ j →
      Vec4.bit (Vec4.clearBit (a, b, c, d) j) k = Vec4.bit (a, b, c, d) k)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (0 : Nat) ≠ j →
        Vec4.bit (Vec4.clearBit (a, b, c, d) j) 0 = Vec4.bit (a, b, c, d) 0)
      (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (1 : Nat) ≠ j →
        Vec4.bit (Vec4.clearBit (a, b, c, d) j) 1 = Vec4.bit (a, b, c, d) 1)
      (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (2 : Nat) ≠ j →
        Vec4.bit (Vec4.clearBit (a, b, c, d) j) 2 = Vec4.bit (a, b, c, d) 2)
      (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) (fun _ => rfl) j hj h)
    (fun j hj h => nat_lt_four_cases
      (P := fun j => (3 : Nat) ≠ j →
        Vec4.bit (Vec4.clearBit (a, b, c, d) j) 3 = Vec4.bit (a, b, c, d) 3)
      (fun _ => rfl) (fun _ => rfl) (fun _ => rfl) (fun h => absurd rfl h) j hj h)
    k hk j hj h

theorem bit_updateBit_self (v : Vec4) {b : Nat} (hb : b < 4)
    (rd wr : Bool) :
    Vec4.bit (updateBit v b rd wr) b =
      (if rd && !wr then false
       else if !rd && wr then true
       else Vec4.bit v b) := by
  unfold updateBit
  by_cases h1 : rd && !wr <;> by_cases h2 : !rd && wr <;>
    simp [h1, h2, bit_clearBit_self4 _ hb, bit_setBit_self4 _ hb]

theorem bit_updateBit_ne (v : Vec4) {b b' : Nat} (hb : b < 4) (hb' : b' < 4)
    (h : b ≠ b') (rd wr : Bool) :
    Vec4.bit (updateBit v b' rd wr) b = Vec4.bit v b := by
  unfold updateBit
  by_cases h1 : rd && !wr <;> by_cases h2 : !rd && wr <;>
    simp [h1, h2, bit_clearBit_ne4 _ hb hb' h, bit_setBit_ne4 _ hb hb' h]

theorem bit_updateVec4 (v : Vec4) (r : Row) {b : Nat} (hb : b < 4) :
    Vec4.bit (updateVec4 v r) b =
      (if markBit b r.2.1 && !markBit b r.2.2.2.1 then false
       else if !markBit b r.2.1 && markBit b r.2.2.2.1 then true
       else Vec4.bit v b) := by
  unfold updateVec4
  exact nat_lt_four_cases
    (P := fun b => Vec4.bit (updateBit (updateBit (updateBit (updateBit v 0
      (markBit 0 r.2.1) (markBit 0 r.2.2.2.1)) 1
      (markBit 1 r.2.1) (markBit 1 r.2.2.2.1)) 2
      (markBit 2 r.2.1) (markBit 2 r.2.2.2.1)) 3
      (markBit 3 r.2.1) (markBit 3 r.2.2.2.1)) b =
      (if markBit b r.2.1 && !markBit b r.2.2.2.1 then false
       else if !markBit b r.2.1 && markBit b r.2.2.2.1 then true
       else Vec4.bit v b))
    (by rw [bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega)]
        exact bit_updateBit_self _ (by omega) _ _)
    (by rw [bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_self _ (by omega) _ _,
      bit_updateBit_ne _ (by omega) (by omega) (by omega)])
    (by rw [bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_self _ (by omega) _ _,
      bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega)])
    (by rw [bit_updateBit_self _ (by omega) _ _,
      bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega),
      bit_updateBit_ne _ (by omega) (by omega) (by omega)])
    b hb

/-- The M_SAT bridge invariant: abstract node in R, at most one of each
    mark bit, and σ ⊆ d co-location on the tape. -/
def Inv (c : Config) : Prop :=
  (c.state, vecOf4 c.tape) ∈ R ∧ (∀ b, countBit b c.tape ≤ 1) ∧
    (∀ y ∈ c.tape, markBit 3 y = true → markBit 2 y = true)

theorem mem_set_or {α : Type} :
    ∀ (l : List α) (i : Nat) (w z : α), z ∈ l.set i w → z = w ∨ z ∈ l := by
  intro l
  induction l with
  | nil => intro i w z h; simp [List.set] at h
  | cons a l ih =>
    intro i w z h
    cases i with
    | zero =>
      simp only [List.set] at h
      cases h with
      | head => exact Or.inl rfl
      | tail _ h => exact Or.inr (List.mem_cons_of_mem a h)
    | succ i =>
      simp only [List.set_cons_succ] at h
      cases h with
      | head => exact Or.inr (by simp)
      | tail _ h =>
        cases ih i w z h with
        | inl h => exact Or.inl h
        | inr h => exact Or.inr (List.mem_cons_of_mem a h)

theorem markBit_ge_four (b : Nat) (y : Sym) (hb : 4 ≤ b) :
    markBit b y = false := by
  have : b = (b - 4) + 4 := by omega
  rw [this]
  cases y <;> rfl

theorem step_facts {c c' : Config} (hI : Inv c) (h : step c = some c') :
    ∃ r ∈ table, r.1 = c.state ∧ c.tape[c.head]? = some r.2.1 ∧
      c'.state = r.2.2.1 ∧ c'.tape = c.tape.set c.head r.2.2.2.1 ∧
      enabled (c.state, vecOf4 c.tape) r = true ∧
      vecOf4 c'.tape = updateVec4 (vecOf4 c.tape) r ∧
      (∀ b, countBit b c'.tape + (markBit b r.2.1).toNat
        = countBit b c.tape + (markBit b r.2.2.2.1).toNat) ∧
      (∀ b, countBit b c'.tape ≤ 1) ∧
      (∀ y ∈ c'.tape, markBit 3 y = true → markBit 2 y = true) := by
  obtain ⟨hstate, hcounts, hcoloc⟩ := hI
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
        have hymem : y ∈ c.tape := mem_of_getElem? hy
        have hdang : dangerous (c.state, vecOf4 c.tape)
            (c.state, y, s', w, mv) = false :=
          R_no_dangerous_rows _ hstate _ hr
        have hbit_of_mark : ∀ b, b < 4 → markBit b y = true →
            Vec4.bit (vecOf4 c.tape) b = true := by
          intro b hb hmb
          rw [vecOf4_bit _ hb]
          simp only [decide_eq_true_eq]
          exact countP_pos_of_getElem? (markBit b) c.tape c.head y hy hmb
        have himp : impossible (c.state, vecOf4 c.tape)
            (c.state, y, s', w, mv) = false := by
          simp only [impossible]
          rw [Bool.or_eq_false_iff, Bool.or_eq_false_iff,
            Bool.or_eq_false_iff, Bool.or_eq_false_iff]
          refine ⟨⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩, ?_⟩
          · cases hmb : markBit 0 y with
            | false => simp
            | true => simp [hbit_of_mark 0 (by omega) hmb]
          · cases hmb : markBit 1 y with
            | false => simp
            | true => simp [hbit_of_mark 1 (by omega) hmb]
          · cases hmb : markBit 2 y with
            | false => simp
            | true => simp [hbit_of_mark 2 (by omega) hmb]
          · cases hmb : markBit 3 y with
            | false => simp
            | true => simp [hbit_of_mark 3 (by omega) hmb]
          · show colocRead y (Vec4.bit (vecOf4 c.tape) 3) = false
            cases y with
            | B bit beta f => rfl
            | L bit alpha => rfl
            | V v => rfl
            | hash => rfl
            | bar => rfl
            | dollar => rfl
            | S neg d sigma =>
              simp only [colocRead]
              cases d with
              | false =>
                cases sigma with
                | false => simp
                | true =>
                  exfalso
                  have h3 : markBit 3 (Sym.S neg false true) = true := rfl
                  have h2 := hcoloc _ hymem h3
                  simp [markBit] at h2
              | true =>
                cases sigma with
                | true => simp
                | false =>
                  by_cases hb3 : Vec4.bit (vecOf4 c.tape) 3 = true
                  · exfalso
                    have hc3 : 0 < countBit 3 c.tape := by
                      rw [vecOf4_bit _ (by omega : (3 : Nat) < 4)] at hb3
                      simp only [decide_eq_true_eq] at hb3
                      exact hb3
                    obtain ⟨z, hzmem, hz3⟩ :=
                      countP_pos_exists (markBit 3) c.tape hc3
                    have hz2 : markBit 2 z = true := hcoloc z hzmem hz3
                    have hy2 : markBit 2 (Sym.S neg true false) = true := rfl
                    have hzy : z ≠ Sym.S neg true false := by
                      intro hzeq
                      rw [hzeq] at hz3
                      simp [markBit] at hz3
                    have hlen : 2 ≤ (c.tape.filter (markBit 2)).length := by
                      have hyf : Sym.S neg true false
                          ∈ c.tape.filter (markBit 2) :=
                        List.mem_filter.mpr ⟨hymem, hy2⟩
                      have hzf : z ∈ c.tape.filter (markBit 2) :=
                        List.mem_filter.mpr ⟨hzmem, hz2⟩
                      cases hf : c.tape.filter (markBit 2) with
                      | nil => simp [hf] at hyf
                      | cons x xs =>
                        cases xs with
                        | nil =>
                          simp [hf] at hyf hzf
                          exact absurd (hyf.trans hzf.symm) (Ne.symm hzy)
                        | cons x' xs' => simp
                    have hc2 : countBit 2 c.tape
                        = (c.tape.filter (markBit 2)).length :=
                      countP_eq_length_filter _ _
                    have hle2 := hcounts 2
                    omega
                  · simp [hb3]
        refine ⟨(c.state, y, s', w, mv), hr, rfl, rfl, hc'state, hc'tape, ?_, ?_, ?_, ?_, ?_⟩
        · simp only [enabled]
          rw [himp, hdang]
          simp
        · rw [hc'tape]
          apply vec4_ext
          intro b hb
          have hcount := countP_set_add (markBit b) c.tape c.head y w hy
          have hcountM : countBit b (c.tape.set c.head w)
              + (markBit b y).toNat
              = countBit b c.tape + (markBit b w).toNat := hcount
          have hbit_set : Vec4.bit (vecOf4 (c.tape.set c.head w)) b
              = decide (0 < countBit b (c.tape.set c.head w)) :=
            vecOf4_bit _ hb
          have hbit_old : Vec4.bit (vecOf4 c.tape) b
              = decide (0 < countBit b c.tape) := vecOf4_bit _ hb
          rw [hbit_set, bit_updateVec4 _ _ hb]
          cases hmy : markBit b y <;> cases hmw : markBit b w
          · rw [hmy, hmw] at hcountM
            simp only [Bool.toNat_false] at hcountM
            have hceq : countBit b (c.tape.set c.head w) = countBit b c.tape := by
              omega
            rw [hceq, ← hbit_old]
            simp [hmy, hmw]
          · -- set case: dangerous exclusion gives count = 0 before
            rw [hmy, hmw] at hcountM
            simp only [Bool.toNat_false, Bool.toNat_true] at hcountM
            have hbit0 : Vec4.bit (vecOf4 c.tape) b = false := by
              have hd := hdang
              simp only [dangerous] at hd
              rw [Bool.and_eq_false_iff] at hd
              have hdb : (!markBit b y && markBit b w &&
                  Vec4.bit (vecOf4 c.tape) b) = false := by
                rcases hd with hd | hd
                · simp at hd
                · rw [Bool.or_eq_false_iff, Bool.or_eq_false_iff,
                    Bool.or_eq_false_iff] at hd
                  exact nat_lt_four_cases
                    (P := fun b => (!markBit b y && markBit b w &&
                      Vec4.bit (vecOf4 c.tape) b) = false)
                    hd.1.1.1 hd.1.1.2 hd.1.2 hd.2 b hb
              simp [hmy, hmw] at hdb
              exact hdb
            have hc0 : countBit b c.tape = 0 := by
              rw [hbit_old] at hbit0
              simp only [decide_eq_false_iff_not] at hbit0
              omega
            have hc1 : countBit b (c.tape.set c.head w) = 1 := by omega
            rw [hc1]
            simp [hmy, hmw]
          · -- clear case
            rw [hmy, hmw] at hcountM
            simp only [Bool.toNat_true, Bool.toNat_false] at hcountM
            have hle := hcounts b
            have hpos : 0 < countBit b c.tape :=
              countP_pos_of_getElem? (markBit b) c.tape c.head y hy hmy
            have hc0 : countBit b (c.tape.set c.head w) = 0 := by omega
            rw [hc0]
            simp [hmy, hmw]
          · rw [hmy, hmw] at hcountM
            simp only [Bool.toNat_true] at hcountM
            have hceq : countBit b (c.tape.set c.head w) = countBit b c.tape := by
              omega
            rw [hceq, ← hbit_old]
            simp [hmy, hmw]
        · intro b
          rw [hc'tape]
          exact countP_set_add (markBit b) c.tape c.head y w hy
        · intro b
          rw [hc'tape]
          have hcount := countP_set_add (markBit b) c.tape c.head y w hy
          have hcountM : countBit b (c.tape.set c.head w)
              + (markBit b y).toNat
              = countBit b c.tape + (markBit b w).toNat := hcount
          have hle := hcounts b
          cases hmw : markBit b w with
          | false =>
            rw [hmw] at hcountM
            simp only [Bool.toNat_false] at hcountM
            omega
          | true =>
            cases hmy : markBit b y with
            | true =>
              rw [hmw, hmy] at hcountM
              simp only [Bool.toNat_true] at hcountM
              omega
            | false =>
              rw [hmw, hmy] at hcountM
              simp only [Bool.toNat_true, Bool.toNat_false] at hcountM
              have hbit0 : Vec4.bit (vecOf4 c.tape) b = false := by
                have hd := hdang
                simp only [dangerous] at hd
                have hdb : (!markBit b y && markBit b w &&
                    Vec4.bit (vecOf4 c.tape) b) = false := by
                  by_cases hb4 : b < 4
                  · rw [Bool.and_eq_false_iff] at hd
                    rcases hd with hd | hd
                    · simp at hd
                    · rw [Bool.or_eq_false_iff, Bool.or_eq_false_iff,
                        Bool.or_eq_false_iff] at hd
                      exact nat_lt_four_cases
                        (P := fun b => (!markBit b y && markBit b w &&
                          Vec4.bit (vecOf4 c.tape) b) = false)
                        hd.1.1.1 hd.1.1.2 hd.1.2 hd.2 b hb4
                  · -- b ≥ 4: markBit b _ = false by definition
                    have e1 : markBit b w = false :=
                      markBit_ge_four b w (by omega)
                    rw [e1] at hmw
                    cases hmw
                simp [hmy, hmw] at hdb
                exact hdb
              have hc0 : countBit b c.tape = 0 := by
                have hb4 : b < 4 := by
                  by_cases hb4 : b < 4
                  · exact hb4
                  · exfalso
                    have e1 : markBit b w = false :=
                      markBit_ge_four b w (by omega)
                    rw [e1] at hmw
                    cases hmw
                have hbit := vecOf4_bit c.tape hb4
                rw [hbit0] at hbit
                have hbit' := hbit.symm
                simp only [decide_eq_false_iff_not] at hbit'
                omega
              omega
        · intro z hz hz3
          rw [hc'tape] at hz
          cases mem_set_or c.tape c.head w z hz with
          | inl hzw =>
            rw [hzw] at hz3 ⊢
            rcases sigma_write _ hr hz3 with h2 | ⟨h3r, h2r⟩
            · exact h2
            · exfalso
              have hymem : y ∈ c.tape := mem_of_getElem? hy
              rw [hcoloc _ hymem h3r] at h2r
              cases h2r
          | inr hz =>
            exact hcoloc z hz hz3
      · simp at h

theorem inv_step {c c' : Config} (hI : Inv c) (h : step c = some c') :
    Inv c' := by
  obtain ⟨r, hr, -, -, hc'state, -, henabled, hvec, -, hcounts, hcoloc⟩ :=
    step_facts hI h
  refine ⟨?_, hcounts, hcoloc⟩
  have hsucc : succ (c.state, vecOf4 c.tape) r ∈ R :=
    R_closed_rows _ hI.1 _ hr henabled
  have heq : (c'.state, vecOf4 c'.tape) = succ (c.state, vecOf4 c.tape) r := by
    simp only [succ]
    exact Prod.ext hc'state hvec
  rwa [heq]

theorem inv_stepN {c₀ : Config} (h₀ : Inv c₀) :
    ∀ (n : Nat) (c : Config), stepN n c₀ = some c → Inv c := by
  intro n
  induction n with
  | zero => intro c h; simp [stepN] at h; subst h; exact h₀
  | succ n ih =>
    intro c h
    cases h₁ : stepN n c₀ with
    | none =>
      have hh : (stepN n c₀).bind step = some c := h
      rw [h₁] at hh
      cases hh
    | some c₁ =>
      have h₂ : step c₁ = some c := by
        have hh : (stepN n c₀).bind step = some c := h
        rw [h₁] at hh
        exact hh
      exact inv_step (ih c₁ h₁) h₂

theorem inv_initial {tape : List Sym} {head : Nat}
    (h : ∀ y ∈ tape, markBit 0 y = false ∧ markBit 1 y = false ∧
      markBit 2 y = false ∧ markBit 3 y = false) :
    Inv ⟨State.START, tape, head⟩ := by
  have hcount0 : ∀ b, countBit b tape = 0 := by
    intro b
    by_cases hb : b < 4
    · exact countP_eq_zero_of_forall (markBit b) tape (fun y hy => by
        have := h y hy
        exact nat_lt_four_cases (P := fun b => markBit b y = false)
          this.1 this.2.1 this.2.2.1 this.2.2.2 b hb)
    · apply countP_eq_zero_of_forall
      intro y _
      exact markBit_ge_four b y (by omega)
  refine ⟨?_, fun b => by rw [hcount0 b]; exact Nat.zero_le 1, ?_⟩
  · have hvec : vecOf4 tape = (false, false, false, false) := by
      apply vec4_ext
      intro k hk
      rw [vecOf4_bit tape hk, hcount0 k]
      exact nat_lt_four_cases
        (P := fun k => decide (0 < (0 : Nat)) =
          Vec4.bit (false, false, false, false) k)
        rfl rfl rfl rfl k hk
    show (State.START, vecOf4 tape) ∈ R
    rw [hvec]
    exact R_init
  · intro y hy h3
    have := (h y hy).2.2.2
    rw [this] at h3
    cases h3

theorem at_most_one_bit {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) (b : Nat) : countBit b c.tape ≤ 1 :=
  (inv_stepN h₀ n c h).2.1 b

theorem sigma_subset_d {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) {i : Nat} {y : Sym}
    (hy : c.tape[i]? = some y) (h3 : markBit 3 y = true) :
    markBit 2 y = true :=
  (inv_stepN h₀ n c h).2.2 y (mem_of_getElem? hy) h3

theorem exists_marked_cell {c : Config} (hI : Inv c) {b : Nat} (hb : b < 4)
    (hbit : Vec4.bit (vecOf4 c.tape) b = true) :
    ∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit b y = true := by
  have hc : 0 < countBit b c.tape := by
    have hbit' := vecOf4_bit c.tape hb
    rw [hbit] at hbit'
    cases hdec : decide (0 < countBit b c.tape) with
    | true => exact decide_eq_true_eq.mp hdec
    | false => simp [hdec] at hbit'
  obtain ⟨y, hy, hyb⟩ := countP_pos_exists _ c.tape hc
  obtain ⟨i, hi⟩ := mem_getElem?_exists hy
  exact ⟨i, y, hi, hyb⟩

theorem no_marked_cell {c : Config} (hI : Inv c) {b : Nat} (hb : b < 4)
    (hbit : Vec4.bit (vecOf4 c.tape) b = false) :
    ∀ y ∈ c.tape, markBit b y = false := by
  have hc : countBit b c.tape = 0 := by
    have hbit' := vecOf4_bit c.tape hb
    rw [hbit] at hbit'
    have hbit'' := hbit'.symm
    simp only [decide_eq_false_iff_not] at hbit''
    unfold countBit at hbit'' ⊢
    omega
  intro y hy
  cases hmy : markBit b y with
  | false => rfl
  | true =>
    exfalso
    obtain ⟨i, hi⟩ := mem_getElem?_exists hy
    have hpos := countP_pos_of_getElem? (markBit b) c.tape i y hi hmy
    unfold countBit at hc
    omega

theorem finda_sync_trace {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) (hb : baseOf c.state = 5) :
    (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 0 y = true) ∧
    (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 1 y = true) ∧
    (∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 2 y = true) := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨h0, h1, h2⟩ := finda_sync _ hI.1 hb
  exact ⟨exists_marked_cell hI (by omega) h0,
    exists_marked_cell hI (by omega) h1,
    exists_marked_cell hI (by omega) h2⟩

theorem findb_beta_trace {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) (hb : baseOf c.state = 7) :
    ∃ (i : Nat) (y : Sym), c.tape[i]? = some y ∧ markBit 0 y = true :=
  exists_marked_cell (inv_stepN h₀ n c h) (by omega)
    (findb_beta _ (inv_stepN h₀ n c h).1 hb)

theorem endcmp_trace {c₀ : Config} (h₀ : Inv c₀) {n : Nat} {c : Config}
    (h : stepN n c₀ = some c) (hb : baseOf c.state = 9) :
    (∀ y ∈ c.tape, markBit 0 y = false) ∧
      ∀ y ∈ c.tape, markBit 1 y = false := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨h0, h1⟩ := endcmp_bits _ hI.1 hb
  exact ⟨no_marked_cell hI (by omega) h0, no_marked_cell hI (by omega) h1⟩

theorem step_uses_firing_row {c₀ : Config} (h₀ : Inv c₀) {n : Nat}
    {c c' : Config} (h : stepN n c₀ = some c) (h' : step c = some c') :
    ∃ r ∈ table, fires r = true ∧ c'.state = r.2.2.1 ∧
      c'.tape = c.tape.set c.head r.2.2.2.1 := by
  have hI := inv_stepN h₀ n c h
  obtain ⟨r, hr, -, -, hc'state, hc'tape, henabled, -, -, -, -⟩ :=
    step_facts hI h'
  refine ⟨r, hr, ?_, hc'state, hc'tape⟩
  simp only [fires]
  exact List.any_eq_true.mpr ⟨(c.state, vecOf4 c.tape), hI.1, henabled⟩


def lookupC (s y : Nat) : Option (Nat × Nat × Nat) :=
  (tableC.find? fun r => r.1 == s && r.2.1 == y).map
    fun r => (r.2.2.1, r.2.2.2.1, r.2.2.2.2)

theorem decide_and_eq (p q : Prop) [Decidable p] [Decidable q] :
    (decide p && decide q) = decide (p ∧ q) := by
  cases hp : decide p <;> cases hq : decide q <;> simp [hp, hq]

theorem symCode_beq (a b : Sym) :
    (symCode a == symCode b) = decide (a = b) := by
  cases h : decide (a = b) with
  | false =>
    simp only [decide_eq_false_iff_not] at h
    exact beq_eq_false_iff_ne.mpr (fun hh => h (symCode_inj hh))
  | true =>
    simp only [decide_eq_true_eq] at h
    simp [h]

def encodeOut (t : State × Sym × Move) : Nat × Nat × Nat :=
  (stateCode t.1, symCode t.2.1, mvCode t.2.2)

theorem lookupC_eq (s : State) (y : Sym) :
    lookupC (stateCode s) (symCode y) = (lookup s y).map encodeOut := by
  simp only [lookupC, lookup, tableC_eq, MStar.find?_map_eq, Option.map_map]
  congr 1
  apply MStar.find?_congr
  intro r _
  simp only [rowCode, stateCode_beq, symCode_beq]
  cases hp : decide (r.1 = s) <;> cases hq : decide (r.2.1 = y) <;>
    simp [hp, hq]

-- Static field-preservation audits.

def fOf (c : Nat) : Bool := c % 2 == 1
def bitBOf (c : Nat) : Bool := (c / 4) % 2 == 1
def bitLOf (c : Nat) : Bool := (c / 2) % 2 == 1
def negOf (c : Nat) : Bool := kindOf c == 2 && (c / 4) % 2 == 1

def Sym.fBit : Sym → Bool
  | .B _ _ f => f
  | _ => false

def Sym.bitB : Sym → Bool
  | .B bit _ _ => bit
  | _ => false

def Sym.bitL : Sym → Bool
  | .L bit _ => bit
  | _ => false

def Sym.negBit : Sym → Bool
  | .S neg _ _ => neg
  | _ => false

def Sym.vBit : Sym → Bool
  | .V v => v
  | _ => false

theorem fOf_symCode (y : Sym) (h : y.kind = 0) :
    fOf (symCode y) = y.fBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 0 → fOf (symCode y) = y.fBit := by decide
  exact hh y (mem_allSyms y) h

theorem bitBOf_symCode (y : Sym) (h : y.kind = 0) :
    bitBOf (symCode y) = y.bitB := by
  have hh : ∀ y ∈ allSyms, y.kind = 0 → bitBOf (symCode y) = y.bitB := by
    decide
  exact hh y (mem_allSyms y) h

theorem bitLOf_symCode (y : Sym) (h : y.kind = 1) :
    bitLOf (symCode y) = y.bitL := by
  have hh : ∀ y ∈ allSyms, y.kind = 1 → bitLOf (symCode y) = y.bitL := by
    decide
  exact hh y (mem_allSyms y) h

theorem negOf_symCode (y : Sym) (h : y.kind = 2) :
    negOf (symCode y) = y.negBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 2 → negOf (symCode y) = y.negBit := by
    decide
  exact hh y (mem_allSyms y) h

theorem vBitOf_symCode (y : Sym) (h : y.kind = 3) :
    (symCode y % 2 == 1) = y.vBit := by
  have hh : ∀ y ∈ allSyms, y.kind = 3 → (symCode y % 2 == 1) = y.vBit := by
    decide
  exact hh y (mem_allSyms y) h

def fPreservedC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 0) || (fOf r.2.2.2.1 == fOf r.2.1)

def bitBStaticC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 0) ||
    (bitBOf r.2.2.2.1 == bitBOf r.2.1)

def bitLStaticC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 1) ||
    (bitLOf r.2.2.2.1 == bitLOf r.2.1)

def negStaticC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 2) ||
    (negOf r.2.2.2.1 == negOf r.2.1)

def vChangeC : Bool :=
  tableC.all fun r => !(kindOf r.2.1 == 3 && (r.2.2.2.1 % 2) != (r.2.1 % 2)) ||
    baseOfCode r.1 == 17

set_option maxRecDepth 100000 in
theorem fPreservedC_true : fPreservedC = true := by decide

set_option maxRecDepth 100000 in
theorem bitBStaticC_true : bitBStaticC = true := by decide

set_option maxRecDepth 100000 in
theorem bitLStaticC_true : bitLStaticC = true := by decide

set_option maxRecDepth 100000 in
theorem negStaticC_true : negStaticC = true := by decide

set_option maxRecDepth 100000 in
theorem vChangeC_true : vChangeC = true := by decide

set_option maxRecDepth 100000 in
theorem vChange_countC :
    (tableC.filter (fun r => kindOf r.2.1 == 3 &&
      (r.2.2.2.1 % 2) != (r.2.1 % 2))).length = 2 := by decide

theorem f_preserved :
    ∀ r ∈ table, r.2.1.kind = 0 → r.2.2.2.1.fBit = r.2.1.fBit := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 0 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 0) ||
    (fOf r.2.2.2.1 == fOf r.2.1)) (fun r => rfl) fPreservedC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 0 := by
    rw [kind_preserved r hr]; exact hk
  rw [← fOf_symCode _ hkw, ← fOf_symCode _ hk]
  exact h

theorem bitB_static :
    ∀ r ∈ table, r.2.1.kind = 0 → r.2.2.2.1.bitB = r.2.1.bitB := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 0 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 0) ||
    (bitBOf r.2.2.2.1 == bitBOf r.2.1)) (fun r => rfl) bitBStaticC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 0 := by
    rw [kind_preserved r hr]; exact hk
  rw [← bitBOf_symCode _ hkw, ← bitBOf_symCode _ hk]
  exact h

theorem bitL_static :
    ∀ r ∈ table, r.2.1.kind = 1 → r.2.2.2.1.bitL = r.2.1.bitL := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 1 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 1) ||
    (bitLOf r.2.2.2.1 == bitLOf r.2.1)) (fun r => rfl) bitLStaticC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 1 := by
    rw [kind_preserved r hr]; exact hk
  rw [← bitLOf_symCode _ hkw, ← bitLOf_symCode _ hk]
  exact h

theorem neg_static :
    ∀ r ∈ table, r.2.1.kind = 2 → r.2.2.2.1.negBit = r.2.1.negBit := by
  intro r hr hk
  have hkC : kindOf (rowCode r).2.1 = 2 := by
    simp only [rowCode, kindOf_symCode]; exact hk
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 2) ||
    (negOf r.2.2.2.1 == negOf r.2.1)) (fun r => rfl) negStaticC_true r hr
  simp [hkC] at h
  have hkw : r.2.2.2.1.kind = 2 := by
    rw [kind_preserved r hr]; exact hk
  rw [← negOf_symCode _ hkw, ← negOf_symCode _ hk]
  exact h

theorem v_change_only_inc :
    ∀ r ∈ table, r.2.1.kind = 3 → r.2.2.2.1.vBit ≠ r.2.1.vBit →
      baseOf r.1 = 17 := by
  intro r hr hk hv
  have h := table_all_of_code (Pc := fun r => !(kindOf r.2.1 == 3 &&
    (r.2.2.2.1 % 2) != (r.2.1 % 2)) || baseOfCode r.1 == 17) (fun r => rfl)
    vChangeC_true r hr
  simp only [rowCode, baseOfCode_stateCode, kindOf_symCode] at h
  have hkw : r.2.2.2.1.kind = 3 := by
    rw [kind_preserved r hr]; exact hk
  have hne : (symCode r.2.2.2.1 % 2) != (symCode r.2.1 % 2) := by
    have e1 : symCode r.2.2.2.1 % 2
        = if r.2.2.2.1.vBit then 1 else 0 := by
      have h1 := vBitOf_symCode _ hkw
      cases hv1 : r.2.2.2.1.vBit <;> simp [hv1] at h1 ⊢ <;> omega
    have e2 : symCode r.2.1 % 2 = if r.2.1.vBit then 1 else 0 := by
      have h2 := vBitOf_symCode _ hk
      cases hv2 : r.2.1.vBit <;> simp [hv2] at h2 ⊢ <;> omega
    rw [e1, e2]
    cases h1 : r.2.2.2.1.vBit <;> cases h2 : r.2.1.vBit <;> simp_all
  simp [hk, hne] at h
  exact h

theorem v_change_count :
    (table.filter (fun r => decide (r.2.1.kind = 3 ∧
      r.2.2.2.1.vBit ≠ r.2.1.vBit))).length = 2 := by
  apply table_count_of_code _ vChange_countC
  intro r hr
  by_cases hk : r.2.1.kind = 3
  · have hkw : r.2.2.2.1.kind = 3 := by
      rw [kind_preserved r hr]; exact hk
    have e1 : symCode r.2.2.2.1 % 2 = if r.2.2.2.1.vBit then 1 else 0 := by
      have h := vBitOf_symCode _ hkw
      cases hv : r.2.2.2.1.vBit with
      | true => simp [hv] at h ⊢; exact h
      | false => simp [hv] at h ⊢; omega
    have e2 : symCode r.2.1 % 2 = if r.2.1.vBit then 1 else 0 := by
      have h := vBitOf_symCode _ hk
      cases hv : r.2.1.vBit with
      | true => simp [hv] at h ⊢; exact h
      | false => simp [hv] at h ⊢; omega
    simp [rowCode, kindOf_symCode, hk, e1, e2]
    cases h1 : r.2.2.2.1.vBit <;> cases h2 : r.2.1.vBit <;> simp [h1, h2]
  · simp [rowCode, kindOf_symCode, beq_nat_decide, hk]

-- Per-base census: rows and distinct reads.

def rowsOfC (b : Nat) : Nat :=
  (tableC.filter (fun r => baseOfCode r.1 == b)).length

def readsOfC (b : Nat) : Nat :=
  (allSymsC.filter (fun y =>
    (tableC.filter (fun r => baseOfCode r.1 == b && r.2.1 == y)).length
      != 0)).length

def rowsExpected : Nat → Nat
  | 0 => 25
  | 1 => 10
  | 2 => 8
  | 3 => 8
  | 4 => 50
  | 5 => 100
  | 6 => 200
  | 7 => 400
  | 8 => 16
  | 9 => 8
  | 10 => 50
  | 11 => 18
  | 12 => 6
  | 13 => 10
  | 14 => 50
  | 15 => 4
  | 16 => 25
  | 17 => 11
  | 18 => 0
  | 19 => 0
  | _ => 0

def readsExpected : Nat → Nat
  | 0 => 25
  | 1 => 10
  | 2 => 4
  | 3 => 4
  | 4 => 25
  | 5 => 25
  | 6 => 25
  | 7 => 25
  | 8 => 4
  | 9 => 2
  | 10 => 25
  | 11 => 9
  | 12 => 6
  | 13 => 5
  | 14 => 25
  | 15 => 2
  | 16 => 25
  | 17 => 11
  | 18 => 0
  | 19 => 0
  | _ => 0

set_option maxRecDepth 100000 in
theorem censusC_0 : rowsOfC 0 = rowsExpected 0 ∧
    readsOfC 0 = readsExpected 0 := by decide

set_option maxRecDepth 100000 in
theorem censusC_1 : rowsOfC 1 = rowsExpected 1 ∧
    readsOfC 1 = readsExpected 1 := by decide

set_option maxRecDepth 100000 in
theorem censusC_2 : rowsOfC 2 = rowsExpected 2 ∧
    readsOfC 2 = readsExpected 2 := by decide

set_option maxRecDepth 100000 in
theorem censusC_3 : rowsOfC 3 = rowsExpected 3 ∧
    readsOfC 3 = readsExpected 3 := by decide

set_option maxRecDepth 100000 in
theorem censusC_4 : rowsOfC 4 = rowsExpected 4 ∧
    readsOfC 4 = readsExpected 4 := by decide

set_option maxRecDepth 100000 in
theorem censusC_5 : rowsOfC 5 = rowsExpected 5 ∧
    readsOfC 5 = readsExpected 5 := by decide

set_option maxRecDepth 100000 in
theorem censusC_6 : rowsOfC 6 = rowsExpected 6 ∧
    readsOfC 6 = readsExpected 6 := by decide

set_option maxRecDepth 100000 in
theorem censusC_7 : rowsOfC 7 = rowsExpected 7 ∧
    readsOfC 7 = readsExpected 7 := by decide

set_option maxRecDepth 100000 in
theorem censusC_8 : rowsOfC 8 = rowsExpected 8 ∧
    readsOfC 8 = readsExpected 8 := by decide

set_option maxRecDepth 100000 in
theorem censusC_9 : rowsOfC 9 = rowsExpected 9 ∧
    readsOfC 9 = readsExpected 9 := by decide

set_option maxRecDepth 100000 in
theorem censusC_10 : rowsOfC 10 = rowsExpected 10 ∧
    readsOfC 10 = readsExpected 10 := by decide

set_option maxRecDepth 100000 in
theorem censusC_11 : rowsOfC 11 = rowsExpected 11 ∧
    readsOfC 11 = readsExpected 11 := by decide

set_option maxRecDepth 100000 in
theorem censusC_12 : rowsOfC 12 = rowsExpected 12 ∧
    readsOfC 12 = readsExpected 12 := by decide

set_option maxRecDepth 100000 in
theorem censusC_13 : rowsOfC 13 = rowsExpected 13 ∧
    readsOfC 13 = readsExpected 13 := by decide

set_option maxRecDepth 100000 in
theorem censusC_14 : rowsOfC 14 = rowsExpected 14 ∧
    readsOfC 14 = readsExpected 14 := by decide

set_option maxRecDepth 100000 in
theorem censusC_15 : rowsOfC 15 = rowsExpected 15 ∧
    readsOfC 15 = readsExpected 15 := by decide

set_option maxRecDepth 100000 in
theorem censusC_16 : rowsOfC 16 = rowsExpected 16 ∧
    readsOfC 16 = readsExpected 16 := by decide

set_option maxRecDepth 100000 in
theorem censusC_17 : rowsOfC 17 = rowsExpected 17 ∧
    readsOfC 17 = readsExpected 17 := by decide

set_option maxRecDepth 100000 in
theorem censusC_18 : rowsOfC 18 = rowsExpected 18 ∧
    readsOfC 18 = readsExpected 18 := by decide

set_option maxRecDepth 100000 in
theorem censusC_19 : rowsOfC 19 = rowsExpected 19 ∧
    readsOfC 19 = readsExpected 19 := by decide

theorem censusC : ∀ b, b < 20 →
    rowsOfC b = rowsExpected b ∧ readsOfC b = readsExpected b := by
  intro b hb
  have hcases : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 ∨ b = 4 ∨ b = 5 ∨ b = 6 ∨ b = 7 ∨ b = 8 ∨ b = 9 ∨ b = 10 ∨ b = 11 ∨ b = 12 ∨ b = 13 ∨ b = 14 ∨ b = 15 ∨ b = 16 ∨ b = 17 ∨ b = 18 ∨ b = 19 := by omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact censusC_0
  · exact censusC_1
  · exact censusC_2
  · exact censusC_3
  · exact censusC_4
  · exact censusC_5
  · exact censusC_6
  · exact censusC_7
  · exact censusC_8
  · exact censusC_9
  · exact censusC_10
  · exact censusC_11
  · exact censusC_12
  · exact censusC_13
  · exact censusC_14
  · exact censusC_15
  · exact censusC_16
  · exact censusC_17
  · exact censusC_18
  · exact censusC_19

theorem census (b : Nat) (hb : b < 20) :
    (table.filter (fun r => decide (baseOf r.1 = b))).length
        = rowsExpected b ∧
      (allSyms.filter (fun y =>
        (table.filter (fun r => decide (baseOf r.1 = b ∧ r.2.1 = y))).length
          != 0)).length = readsExpected b := by
  obtain ⟨hrows, hreads⟩ := censusC b hb
  constructor
  · exact table_count_of_code
      (fun r _ => by simp [rowCode, baseOfCode_stateCode, beq_nat_decide])
      hrows
  · have h1 : (allSyms.filter (fun y =>
          (table.filter (fun r => decide (baseOf r.1 = b ∧ r.2.1 = y))).length
            != 0)).length
        = (allSymsC.filter (fun y =>
            (tableC.filter (fun r => baseOfCode r.1 == b && r.2.1 == y)).length
              != 0)).length := by
      rw [allSymsC_eq, List.filter_map, List.length_map]
      apply congrArg List.length
      apply MStar.filter_congr'
      intro y _
      congr 1
      exact table_count_of_code
        (fun r _ => by
          simp only [rowCode, baseOfCode_stateCode, symCode_beq]
          simp only [beq_nat_decide]
          exact decide_and_eq _ _) rfl
    rw [h1]
    exact hreads

-- Discharge table halves: defined read-sets per family.

def dischargeC : Bool :=
  tableC.all fun r =>
    (!(baseOfCode r.1 == 3) || kindOf r.2.1 == 1) &&        -- LIT1: L only
    (!(baseOfCode r.1 == 13) ||
      (kindOf r.2.1 == 4 || (kindOf r.2.1 == 0 && !betaOf r.2.1))) && -- NEXTBLK
    (!(baseOfCode r.1 == 17) ||
      (kindOf r.2.1 == 4 || kindOf r.2.1 == 0 || kindOf r.2.1 == 3)) && -- INC
    (!(baseOfCode r.1 == 1) ||
      (kindOf r.2.1 == 6 || kindOf r.2.1 == 5 || kindOf r.2.1 == 2)) && -- AFTERHASH
    (!(baseOfCode r.1 == 12) ||
      (kindOf r.2.1 == 6 || kindOf r.2.1 == 5 ||
        (kindOf r.2.1 == 2 && !dOf r.2.1))) &&              -- NEXTCL
    (!(baseOfCode r.1 == 11) ||
      (kindOf r.2.1 == 1 || kindOf r.2.1 == 5 ||
        (kindOf r.2.1 == 2 && !dOf r.2.1))) &&              -- SKIPLB
    (!(baseOfCode r.1 == 8) ||
      (kindOf r.2.1 == 0 && !betaOf r.2.1)) &&              -- SETB
    (!(baseOfCode r.1 == 15) ||
      (kindOf r.2.1 == 1 && !alphaOf r.2.1)) &&             -- RETRY1
    (!(baseOfCode r.1 == 2) ||
      (kindOf r.2.1 == 2 && dOf r.2.1)) &&                 -- LITSTART
    (!(baseOfCode r.1 == 9) ||
      (kindOf r.2.1 == 3 && r.2.2.2.2 == 2)) &&            -- ENDCMP: V, +1
    (!(baseOfCode r.1 == 13 && kindOf r.2.1 == 4) || r.2.2.2.2 == 1) &&
    (!(baseOfCode r.1 == 17 && kindOf r.2.1 == 4) || r.2.2.2.2 == 1)

set_option maxRecDepth 100000 in
theorem dischargeC_true : dischargeC = true := by decide

theorem betaOf_symCode (y : Sym) : betaOf (symCode y) = markBit 0 y :=
  markBitC_symCode 0 (by omega) y

theorem alphaOf_symCode (y : Sym) : alphaOf (symCode y) = markBit 1 y :=
  markBitC_symCode 1 (by omega) y

theorem dOf_symCode (y : Sym) : dOf (symCode y) = markBit 2 y :=
  markBitC_symCode 2 (by omega) y

theorem mvCode_eq_two : ∀ mv : Move, mvCode mv = 2 → mv = Move.right := by
  intro mv h
  cases mv <;> simp [mvCode, MStar.mvCode] at h ⊢

theorem mvCode_eq_one : ∀ mv : Move, mvCode mv = 1 → mv = Move.stay := by
  intro mv h
  cases mv <;> simp [mvCode, MStar.mvCode] at h ⊢

theorem discharge_all :
    ∀ r ∈ table,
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
  intro r hr
  have h := table_all_of_code (Pc := fun r =>
    (!(baseOfCode r.1 == 3) || kindOf r.2.1 == 1) &&
    (!(baseOfCode r.1 == 13) ||
      (kindOf r.2.1 == 4 || (kindOf r.2.1 == 0 && !betaOf r.2.1))) &&
    (!(baseOfCode r.1 == 17) ||
      (kindOf r.2.1 == 4 || kindOf r.2.1 == 0 || kindOf r.2.1 == 3)) &&
    (!(baseOfCode r.1 == 1) ||
      (kindOf r.2.1 == 6 || kindOf r.2.1 == 5 || kindOf r.2.1 == 2)) &&
    (!(baseOfCode r.1 == 12) ||
      (kindOf r.2.1 == 6 || kindOf r.2.1 == 5 ||
        (kindOf r.2.1 == 2 && !dOf r.2.1))) &&
    (!(baseOfCode r.1 == 11) ||
      (kindOf r.2.1 == 1 || kindOf r.2.1 == 5 ||
        (kindOf r.2.1 == 2 && !dOf r.2.1))) &&
    (!(baseOfCode r.1 == 8) ||
      (kindOf r.2.1 == 0 && !betaOf r.2.1)) &&
    (!(baseOfCode r.1 == 15) ||
      (kindOf r.2.1 == 1 && !alphaOf r.2.1)) &&
    (!(baseOfCode r.1 == 2) ||
      (kindOf r.2.1 == 2 && dOf r.2.1)) &&
    (!(baseOfCode r.1 == 9) ||
      (kindOf r.2.1 == 3 && r.2.2.2.2 == 2)) &&
    (!(baseOfCode r.1 == 13 && kindOf r.2.1 == 4) || r.2.2.2.2 == 1) &&
    (!(baseOfCode r.1 == 17 && kindOf r.2.1 == 4) || r.2.2.2.2 == 1))
    (fun r => rfl) dischargeC_true r hr
  simp only [rowCode, baseOfCode_stateCode, kindOf_symCode, betaOf_symCode,
    alphaOf_symCode, dOf_symCode, Bool.and_eq_true] at h
  have h1 := h.1.1.1.1.1.1.1.1.1.1.1
  have h2 := h.1.1.1.1.1.1.1.1.1.1.2
  have h3 := h.1.1.1.1.1.1.1.1.1.2
  have h4 := h.1.1.1.1.1.1.1.1.2
  have h5 := h.1.1.1.1.1.1.1.2
  have h6 := h.1.1.1.1.1.1.2
  have h7 := h.1.1.1.1.1.2
  have h8 := h.1.1.1.1.2
  have h9 := h.1.1.1.2
  have h10 := h.1.1.2
  have h11 := h.1.2
  have h12 := h.2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro hb; simp [hb] at h1; exact h1
  · intro hb; simp [hb] at h2; exact h2
  · intro hb; simp [hb, or_assoc] at h3; exact h3
  · intro hb; simp [hb, or_assoc] at h4; exact h4
  · intro hb; simp [hb, or_assoc] at h5; exact h5
  · intro hb; simp [hb, or_assoc] at h6; exact h6
  · intro hb; simp [hb] at h7; exact h7
  · intro hb; simp [hb] at h8; exact h8
  · intro hb; simp [hb] at h9; exact h9
  · intro hb
    simp [hb] at h10
    obtain ⟨hk, hmv⟩ := h10
    exact ⟨hk, mvCode_eq_two _ (by simpa using hmv)⟩
  · intro hb hk
    simp [hb, hk] at h11
    exact mvCode_eq_one _ (by simpa using h11)
  · intro hb hk
    simp [hb, hk] at h12
    exact mvCode_eq_one _ (by simpa using h12)

-- Undefined-pair census (chunked).

-- Chunked undefined-pair counts for M_SAT (one decide per state).
set_option maxRecDepth 100000 in
theorem undefined_countC_0 :
    (allSymsC.filter (fun y => (lookupC 0 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_1 :
    (allSymsC.filter (fun y => (lookupC 1 y).isNone)).length
      = 15 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_2 :
    (allSymsC.filter (fun y => (lookupC 2 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_3 :
    (allSymsC.filter (fun y => (lookupC 3 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_4 :
    (allSymsC.filter (fun y => (lookupC 4 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_5 :
    (allSymsC.filter (fun y => (lookupC 5 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_6 :
    (allSymsC.filter (fun y => (lookupC 6 y).isNone)).length
      = 0 := by decide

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
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_10 :
    (allSymsC.filter (fun y => (lookupC 10 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_11 :
    (allSymsC.filter (fun y => (lookupC 11 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_12 :
    (allSymsC.filter (fun y => (lookupC 12 y).isNone)).length
      = 0 := by decide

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
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_22 :
    (allSymsC.filter (fun y => (lookupC 22 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_23 :
    (allSymsC.filter (fun y => (lookupC 23 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_24 :
    (allSymsC.filter (fun y => (lookupC 24 y).isNone)).length
      = 0 := by decide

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
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_30 :
    (allSymsC.filter (fun y => (lookupC 30 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_31 :
    (allSymsC.filter (fun y => (lookupC 31 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_32 :
    (allSymsC.filter (fun y => (lookupC 32 y).isNone)).length
      = 0 := by decide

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
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_37 :
    (allSymsC.filter (fun y => (lookupC 37 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_38 :
    (allSymsC.filter (fun y => (lookupC 38 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_39 :
    (allSymsC.filter (fun y => (lookupC 39 y).isNone)).length
      = 21 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_40 :
    (allSymsC.filter (fun y => (lookupC 40 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_41 :
    (allSymsC.filter (fun y => (lookupC 41 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_42 :
    (allSymsC.filter (fun y => (lookupC 42 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_43 :
    (allSymsC.filter (fun y => (lookupC 43 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_44 :
    (allSymsC.filter (fun y => (lookupC 44 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_45 :
    (allSymsC.filter (fun y => (lookupC 45 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_46 :
    (allSymsC.filter (fun y => (lookupC 46 y).isNone)).length
      = 16 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_47 :
    (allSymsC.filter (fun y => (lookupC 47 y).isNone)).length
      = 16 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_48 :
    (allSymsC.filter (fun y => (lookupC 48 y).isNone)).length
      = 19 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_49 :
    (allSymsC.filter (fun y => (lookupC 49 y).isNone)).length
      = 20 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_50 :
    (allSymsC.filter (fun y => (lookupC 50 y).isNone)).length
      = 20 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_51 :
    (allSymsC.filter (fun y => (lookupC 51 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_52 :
    (allSymsC.filter (fun y => (lookupC 52 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_53 :
    (allSymsC.filter (fun y => (lookupC 53 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_54 :
    (allSymsC.filter (fun y => (lookupC 54 y).isNone)).length
      = 23 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_55 :
    (allSymsC.filter (fun y => (lookupC 55 y).isNone)).length
      = 0 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_56 :
    (allSymsC.filter (fun y => (lookupC 56 y).isNone)).length
      = 14 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_57 :
    (allSymsC.filter (fun y => (lookupC 57 y).isNone)).length
      = 25 := by decide

set_option maxRecDepth 100000 in
theorem undefined_countC_58 :
    (allSymsC.filter (fun y => (lookupC 58 y).isNone)).length
      = 25 := by decide

def undefOf : Nat → Nat
  | 0 => 0
  | 1 => 15
  | 2 => 21
  | 3 => 21
  | 4 => 21
  | 5 => 21
  | 6 => 0
  | 7 => 0
  | 8 => 0
  | 9 => 0
  | 10 => 0
  | 11 => 0
  | 12 => 0
  | 13 => 0
  | 14 => 0
  | 15 => 0
  | 16 => 0
  | 17 => 0
  | 18 => 0
  | 19 => 0
  | 20 => 0
  | 21 => 0
  | 22 => 0
  | 23 => 0
  | 24 => 0
  | 25 => 0
  | 26 => 0
  | 27 => 0
  | 28 => 0
  | 29 => 0
  | 30 => 0
  | 31 => 0
  | 32 => 0
  | 33 => 0
  | 34 => 0
  | 35 => 0
  | 36 => 21
  | 37 => 21
  | 38 => 21
  | 39 => 21
  | 40 => 23
  | 41 => 23
  | 42 => 23
  | 43 => 23
  | 44 => 0
  | 45 => 0
  | 46 => 16
  | 47 => 16
  | 48 => 19
  | 49 => 20
  | 50 => 20
  | 51 => 0
  | 52 => 0
  | 53 => 23
  | 54 => 23
  | 55 => 0
  | 56 => 14
  | 57 => 25
  | 58 => 25
  | _ => 0

theorem undefined_countC_all : ∀ s ∈ allStatesC,
    (allSymsC.filter (fun y => (lookupC s y).isNone)).length
      = undefOf s := by
  intro s hs
  rw [allStatesC_eq] at hs
  obtain ⟨s', -, rfl⟩ := List.mem_map.mp hs
  cases s' with
  | START => exact undefined_countC_0
  | AFTERHASH => exact undefined_countC_1
  | LITSTART neg =>
    cases neg with
    | false =>
      exact undefined_countC_2
    | true =>
      exact undefined_countC_3
  | LIT1 neg =>
    cases neg with
    | false =>
      exact undefined_countC_4
    | true =>
      exact undefined_countC_5
  | TOFIRST neg =>
    cases neg with
    | false =>
      exact undefined_countC_6
    | true =>
      exact undefined_countC_7
  | FINDA neg eq =>
    cases neg with
    | false =>
      cases eq with
      | false =>
        exact undefined_countC_8
      | true =>
        exact undefined_countC_9
    | true =>
      cases eq with
      | false =>
        exact undefined_countC_10
      | true =>
        exact undefined_countC_11
  | PEEK neg x eq =>
    cases neg with
    | false =>
      cases x with
      | false =>
        cases eq with
        | false =>
          exact undefined_countC_12
        | true =>
          exact undefined_countC_13
      | true =>
        cases eq with
        | false =>
          exact undefined_countC_14
        | true =>
          exact undefined_countC_15
    | true =>
      cases x with
      | false =>
        cases eq with
        | false =>
          exact undefined_countC_16
        | true =>
          exact undefined_countC_17
      | true =>
        cases eq with
        | false =>
          exact undefined_countC_18
        | true =>
          exact undefined_countC_19
  | FINDB neg x more eq =>
    cases neg with
    | false =>
      cases x with
      | false =>
        cases more with
        | false =>
          cases eq with
          | false =>
            exact undefined_countC_20
          | true =>
            exact undefined_countC_21
        | true =>
          cases eq with
          | false =>
            exact undefined_countC_22
          | true =>
            exact undefined_countC_23
      | true =>
        cases more with
        | false =>
          cases eq with
          | false =>
            exact undefined_countC_24
          | true =>
            exact undefined_countC_25
        | true =>
          cases eq with
          | false =>
            exact undefined_countC_26
          | true =>
            exact undefined_countC_27
    | true =>
      cases x with
      | false =>
        cases more with
        | false =>
          cases eq with
          | false =>
            exact undefined_countC_28
          | true =>
            exact undefined_countC_29
        | true =>
          cases eq with
          | false =>
            exact undefined_countC_30
          | true =>
            exact undefined_countC_31
      | true =>
        cases more with
        | false =>
          cases eq with
          | false =>
            exact undefined_countC_32
          | true =>
            exact undefined_countC_33
        | true =>
          cases eq with
          | false =>
            exact undefined_countC_34
          | true =>
            exact undefined_countC_35
  | SETB neg eq =>
    cases neg with
    | false =>
      cases eq with
      | false =>
        exact undefined_countC_36
      | true =>
        exact undefined_countC_37
    | true =>
      cases eq with
      | false =>
        exact undefined_countC_38
      | true =>
        exact undefined_countC_39
  | ENDCMP neg eq =>
    cases neg with
    | false =>
      cases eq with
      | false =>
        exact undefined_countC_40
      | true =>
        exact undefined_countC_41
    | true =>
      cases eq with
      | false =>
        exact undefined_countC_42
      | true =>
        exact undefined_countC_43
  | TOLIT t =>
    cases t with
    | false =>
      exact undefined_countC_44
    | true =>
      exact undefined_countC_45
  | SKIPLB sat =>
    cases sat with
    | false =>
      exact undefined_countC_46
    | true =>
      exact undefined_countC_47
  | NEXTCL => exact undefined_countC_48
  | NEXTBLK neg =>
    cases neg with
    | false =>
      exact undefined_countC_49
    | true =>
      exact undefined_countC_50
  | RETRY neg =>
    cases neg with
    | false =>
      exact undefined_countC_51
    | true =>
      exact undefined_countC_52
  | RETRY1 neg =>
    cases neg with
    | false =>
      exact undefined_countC_53
    | true =>
      exact undefined_countC_54
  | FAILLEFT => exact undefined_countC_55
  | INC => exact undefined_countC_56
  | ACC => exact undefined_countC_57
  | REJ => exact undefined_countC_58

set_option maxRecDepth 100000 in
theorem undefined_countC :
    ((listProduct allStatesC allSymsC).filter
      (fun p => (lookupC p.1 p.2).isNone)).length = 476 := by
  rw [MStar.filter_length_listProduct]
  have hmap : allStatesC.map
        (fun s => (allSymsC.filter (fun y => (lookupC s y).isNone)).length)
      = allStatesC.map undefOf :=
    MStar.map_congr' _ (fun s hs => undefined_countC_all s hs)
  rw [hmap]
  decide

set_option maxRecDepth 100000 in
theorem productC_eq :
    listProduct allStatesC allSymsC =
      (listProduct allStates allSyms).map
        (fun p => (stateCode p.1, symCode p.2)) := by decide

theorem undefined_count :
    ((listProduct allStates allSyms).filter
      (fun p => (lookup p.1 p.2).isNone)).length = 476 := by
  have h := undefined_countC
  rw [productC_eq, List.filter_map, List.length_map] at h
  have hcong : (listProduct allStates allSyms).filter
        ((fun p => (lookupC p.1 p.2).isNone) ∘
          (fun p => (stateCode p.1, symCode p.2)))
      = (listProduct allStates allSyms).filter
          (fun p => (lookup p.1 p.2).isNone) :=
    MStar.filter_congr' _ (fun p _ => by simp [lookupC_eq])
  rwa [hcong] at h

theorem length_filter_le_of {α : Type} (p : α → Bool) :
    ∀ (l : List α), (l.filter p).length ≤ l.length := by
  intro l
  induction l with
  | nil => simp
  | cons a l ih =>
    by_cases hpa : p a = true
    · have hf : (a :: l).filter p = a :: l.filter p := by
        simp [List.filter_cons, hpa]
      rw [hf]
      simp only [List.length_cons]
      omega
    · have hpa' : p a = false := by
        cases h : p a with
        | true => exact absurd h hpa
        | false => rfl
      have hf : (a :: l).filter p = l.filter p := by
        simp [List.filter_cons, hpa']
      rw [hf]
      simp only [List.length_cons]
      omega

theorem filter_length_eq_length_forall {α : Type} (p : α → Bool) :
    ∀ (l : List α), (l.filter p).length = l.length →
      ∀ x ∈ l, p x = true := by
  intro l
  induction l with
  | nil => intro _ x hx; cases hx
  | cons a l ih =>
    intro h x hx
    cases hpa : p a with
    | false =>
      exfalso
      have hle := length_filter_le_of p l
      have hf : (a :: l).filter p = l.filter p := by
        simp [List.filter_cons, hpa]
      rw [hf] at h
      simp only [List.length_cons] at h
      omega
    | true =>
      have hf : (a :: l).filter p = a :: l.filter p := by
        simp [List.filter_cons, hpa]
      have h' : (l.filter p).length = l.length := by
        rw [hf] at h
        simp only [List.length_cons] at h
        omega
      cases hx with
      | head => exact hpa
      | tail _ hx => exact ih h' x hx

theorem undefined_halting :
    ∀ y : Sym, lookup .ACC y = none ∧ lookup .REJ y = none := by
  intro y
  constructor
  · have h57 := undefined_countC_57
    have hlen : (allSymsC.filter (fun y => (lookupC 57 y).isNone)).length
        = allSymsC.length := by rw [h57]; decide
    have hmem : symCode y ∈ allSymsC := by
      rw [allSymsC_eq]
      exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
    have hnone := filter_length_eq_length_forall _ _ hlen _ hmem
    have h57eq : (57 : Nat) = stateCode .ACC := rfl
    rw [h57eq, lookupC_eq] at hnone
    cases hl : lookup .ACC y with
    | none => rfl
    | some t => simp [hl] at hnone
  · have h58 := undefined_countC_58
    have hlen : (allSymsC.filter (fun y => (lookupC 58 y).isNone)).length
        = allSymsC.length := by rw [h58]; decide
    have hmem : symCode y ∈ allSymsC := by
      rw [allSymsC_eq]
      exact List.mem_map_of_mem (f := symCode) (mem_allSyms y)
    have hnone := filter_length_eq_length_forall _ _ hlen _ hmem
    have h58eq : (58 : Nat) = stateCode .REJ := rfl
    rw [h58eq, lookupC_eq] at hnone
    cases hl : lookup .REJ y with
    | none => rfl
    | some t => simp [hl] at hnone

end MSat

end EMOTables

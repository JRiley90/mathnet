# EMO Theorem 5.1 + Theorem 4.3 — Lab-ready records (completion pass, 7 Dec 2026)

Author: EMO Completion Agent (Muse subagent), 7 December 2026. Commissioned by Jake
(7 Dec 2026 ~6:10pm): "Can't you just do them so they're proven then add them with the Lean?"

Sources (live exports, 7 Dec 2026, in `sources/`): Paper A v0.2
(`1bFxRqhm5I-RQe7RnPl5_up1R0YJH2crKKra0EjlgFUA`), S1 M* spec
(`1G5rhYvRAhv1y3hNlLt57hU51MQIpQPrf5vrhq-lh2Po`), S2 M_SAT spec
(`1VxHcdEm4JiY7w50pAqKIa3ML0ZKIwRfDgBtLBQlDMEo`), conversion Doc
(`12ylkoOqyi9b6x_rduXxfbw6HKwBHTGos4W7WekEnFOs`).
Verification reports: `verify-msat.md` (Agent A), `verify-mstar.md` (Agent B),
`verify-conversion.md` (Agent C) — all 7 Dec 2026, line-by-line against the live texts
and the filed transition tables. Lean: `EMO_Completion_Cores.lean` (this directory,
SHA-256 `4f3d15171e2071da23771f2ebca629f173b9db4b29eaa65cffbbd20966bedc87`; compiles
exit 0 under Lean 4.36.0/Mathlib fc4f59e via `lake env lean` in `lean-test/leantest`;
`#print axioms` standard-only — propext/Classical.choice/Quot.sound subsets, two
theorems axiom-free, **no sorryAx**; log in `lean-compile.log`) plus the pre-existing
`EMO_Stage1_and_CA.lean` (re-compiled exit 0 this pass; E-EMO-08 carried explicitly,
see §5 below).

**Honest status in one paragraph.** Both theorems now have complete hand-proof chains
with every link either proved, Lean-checked at its formalisable core, cited to a
primary source, or explicitly labelled. Theorem 5.1 remains **ETH-conditional** (ETH
is a labelled hypothesis, never discharged — that is the theorem's content, not a
gap). Neither theorem is human-refereed; specialist human audit and independent
replication remain outstanding for both, and the full machine tables are not
Lean-formalised (see "what the Lean does and does not carry", §4). The records below
are written at Research Lab bar: exact statements, per-link status, no unsourced
constants, gaps labelled where they exist.

---

## 1. Theorem 5.1 — record (ETH-conditional lower bound for the M_SAT ring predictor)

### 1.1 Exact statement (as it can honestly stand)

Fix φ_SAT = φ* (Paper A §3: six V3 boundary triples, per-cell V4, centre-only ACC
creation) instantiated with δ_{M_SAT} (59 states, 25 symbols; S2). The Theorem 5.1
problem: given a ring configuration of N = L+2 cells encoding a strict sparse 3-CNF
formula ψ′ (exactly 3 literals per clause over distinct variables, distinct clauses,
1 ≤ m′ ≤ c′n′ for some finite constant c′ — the problem family is the union over all
c′), tape on cells 1..L, markers L/R, one head at cell 1, ACC-free at t = 0, together
with a binary-encoded horizon T, decide whether ACC reaches cell 0 at some t ≤ T.

**Theorem 5.1 (ETH-conditional).** *Assuming ETH in the little-o form (no
deterministic algorithm decides 3-SAT on v variables in time 2^{o(v)}), no standard
deterministic multi-tape Turing machine decides this problem in time 2^{o(N/log N)}.*

The 2^{o(N)} bound is **not** claimed. The theorem must not be quoted as unconditional
or as "proved" without the ETH hypothesis.

### 1.2 Proof chain, per-link status

| # | Link | Status | Evidence |
|---|---|---|---|
| 1 | M_SAT decides SAT on encoded tapes, always halts, ERR-free under φ_SAT (S2 §7 D2 + §7B M1–M4) | **Hand-proved** (completed this pass: 7 text repairs applied in §2.1 below; Agent A line-by-line SOUND/SOUND-WITH-GAPS→repaired) + **corroboration re-run** | verify-msat.md; batteries §1.3 |
| 2 | Counter-exhaustion core of M4 (binary counter enumerates all assignments; least-witness/overflow structure; per-assignment bound ⇒ total bound) | **Lean-checked** (abstract core) | `intOf_iterInc_zero`, `counter_exhausts`, `counter_least_witness`, `total_bound` in EMO_Completion_Cores.lean |
| 3 | CA simulates TM step-for-step; ACC arrival timing t_a + 1 + min(p+1, N−p−1); horizon T_N = N·59·25^N + N (Lemmas 4.1, 4.2, 5.2) | **Hand-proved** (Lemma 4.2 proof supplied in §2.2 — missing from Paper A text); timing formula **Lean-checked** at arithmetic core | verify-conversion.md §4; `lemma41_d4.py` re-run 119/119; Lean `mstar_step_factor`, `space_bound` |
| 4 | Ring-window validity + E.2/E.3 gate structure of the Stage-1/3 CA formalisation (incl. erratum E-EMO-08 disposition) | **Lean-checked** | `ring_windows_valid'`, `prop_E2_counterexample_cell2'`, `thm_E3_gated_repair_cell2'`; EMO_Stage1_and_CA.lean (E-EMO-08, §5) |
| 5 | Conversion: 3-SAT(v vars) → sparsify (ε = 1/k) → Step 0 padding/deduplication to strict sparse form (c′ = 4C+1, n′ ≤ v+3) → one predictor invocation at horizon T_N; N = Θ(n log n); cost poly(n) + 2^{o(N/log N)} + O(1) = 2^{o(n)} | **Hand-proved** (Paper A §5.1 incorporated proof, Agent C line-by-line sound; Pass-1 fixes G1–G6/C1–C3 all present and effective) | verify-conversion.md §§1, 1.5 |
| 6 | Uniform dovetailing over k (ε = 1/k) against little-o ETH: overhead O(K(|ψ|T+T²)) absorbed via k₀ = ⌈4/δ⌉+1, exponent 2/k₀ < δ/2 | **Hand-proved** (Paper A's dovetailing is sound against D6 little-o ETH; conv-live §4 standalone has gap C-1 and must not be cited standalone for D6 — Paper A supersedes it) | verify-conversion.md §1.4; §2.3 additions |
| 7 | Sparsification constant: C(3,ε) ≤ C_exp(ε) = 4 + 2α₃ + (32/3)α₃² ≤ 2·(3/ε)⁹, α₃ = (8/ε)·lg(128/ε), ε ∈ (0,1] | **Cited + derived** (Calabro 2009 dissertation Thm 5.15/Lemma 5.6 proof chain; derivation §3) + **Lean-checked** arithmetic | verify-conversion.md §3; Lean `alpha3_le`, `cexp_le`, `constant_k3` |
| 8 | ETH (little-o form) | **Labelled hypothesis** — assumed, not proved | Standard ETH statement (Impagliazzo–Paturi–Zane) |
| 9 | Contradiction assembly: 2^{o(N/log N)} predictor ⇒ 2^{o(n)} 3-SAT algorithm, contradicting ETH | **Hand-proved**; arithmetic skeleton **Lean-checked** with ETH as explicit hypothesis | Lean `eth_skeleton` (ETH appears as hypothesis `hETH`, never discharged), `eth_epsilon_choice` |

### 1.3 Corroboration re-run this pass (Agent A, 7 Dec 2026)

- Full package battery reproduced exactly: **5,273 instances, 705,556,456 steps,
  0 STUCK/OUT, 474 exercised transitions**, min −1-move position 1, min +1-move
  margin 1, states at position 0 exactly {FAILLEFT, FINDB, START, TOFIRST}, at L−1
  exactly {AFTERHASH, NEXTCL} — every figure matches S2 §7/§8 verbatim.
- Exhaustive n = 1..3: 1,123 instances, 0 verdict mismatches vs brute-force SAT;
  FINDA-entry invariant (corrected I-sync) 0 violations.
- Random (seed 4242): 2,775 instances, 0 mismatches (one 5M-step cap hit re-run to
  completion at 5,961,833 steps — cap artefact, not a fault).
- Edge cases: m = 0 → ACC; empty clause → REJ; malformed indices n ≤ u < 2^k → REJ
  in all 7 tests (incl. malformed literal after a true literal).
- CA traces: all-B[0] counterexample ERR at t = 7 (N = 8) reproduced; encoded
  unsatisfiable control tracks TM step-for-step, REJ at t = 25, no ERR; m = 0
  control ACC at t = 4.
- Lemma 4.1 D4 check re-run (Agent C): 119 instances, {ACC_OK: 95, NO_ACC: 24},
  0 failures, identical to log.
- The 93 saturated-unexercised transitions: classification arithmetic verified
  (442+32+136+248+48+93 = 999); the ≈661k-iteration fuzz was **not** re-run this
  pass — the 93 remain evidence-not-proof, exactly as S2 §8 states. None of the 93
  is needed by D2/M1–M4 once the §2.1 repairs are in (the repaired invariants
  exclude them on well-formed trajectories).

### 1.4 Chips / open items (5.1)

- `human_refereed: false`. Specialist human (complexity-theory) audit outstanding.
- Independent replication outstanding (this pass re-ran the author's own batteries;
  that is re-execution, not independent reimplementation — except the row-for-row
  replication already on file in `emo/row-for-row-replication/`).
- Lean formalisation covers the cores listed in §4, not the full 999-row table
  semantics. A full Lean M_SAT correctness proof remains open work.
- Minor text residuals for the pack-stage Doc fix list: §5's unscoped
  N/(n log₂ n) → 3c+1 line (Θ-conclusion unaffected); C-2/C-3/C-4/C-7/C-9 wording
  items (verify-conversion.md §2). None affects the proof chain above.

---

## 2. Completed-proof repairs incorporated into the records

The verification pass found gaps that are repairable in text without changing any
machine, table, or conclusion. The repaired arguments are stated here so the Lab
record carries the completed proof; S2/Paper A text should receive the same repairs
at pack stage (Doc edits are outside this pass's remit).

### 2.1 M_SAT repairs (Agent A, 7 items)

1. **I-sync restated.** At each FINDA-entry synchronisation point (after TOFIRST,
   after SETB, after RETRY1) there is exactly one β-marked B cell and exactly one
   α-marked L cell, at the same bit index i; at all times there is at most one α
   and at most one β; β exists whenever FINDB is scanning and α exists whenever
   FINDA is scanning. (The original "at every moment" wording fails at five
   transient phases; the restated form supports every use made of I-sync and was
   checked with 0 violations on all exhaustive n ≤ 2 instances.)
2. **I-region made checkable + six discharges.** Per-state entry positions are
   imported from §7B (head position at each state entry), and the undefined-pair
   discharge is completed: LIT1 entered by LITSTART's +1 onto s_l+1 (an L cell);
   NEXTBLK entered by ENDCMP's +1 from V(v_j) onto (j+1)(k+1), B(β=0) or #;
   INC entered at position 1, scans B/V to V(0) or #; AFTERHASH entered at H+1
   (S, |, or $ by encoding); NEXTCL entered at a clause-start cell with C holding
   (S has d=0); SKIPLB entered at s_l+1, scans L cells to next sign cell (d=0 by
   d-uniqueness) or |. Together with §7's explicit SETB/RETRY1/ENDCMP/LITSTART
   discharges, every partial read-set is discharged.
3. **Boundary bullet corrected.** ENDCMP never reads # (defined only on V[0], V[1],
   always +1); it is NEXTBLK (and INC) that read # with move 0. INC's +1 target is
   the first V(0) or #, not "the next block".
4. **CA head-conservation (V2 / claim (a) preservation) proved.** On a valid
   neighbourhood the radius-1 update of §3 case (4) moves the single head exactly
   once: the source cell's neighbourhood contains the head and δ's move is ±1 or 0,
   so exactly one cell (the source) clears its head component and exactly the cell
   at offset move gains it; no other cell's neighbourhood contains a head, so no
   duplication or loss occurs. Hence one CA step = one TM step with a single head
   throughout. After halting, both ACC and REJ are absorbing self-loops, so no ERR
   arises after either halt. (CE1 example: N = 8.)
5. **M1 hypothesis strengthened.** M1 assumes, in addition to its printed
   hypothesis, that all sat = 0 except possibly σ on s_l (supplied by M2's
   induction); then M1(c)'s "invariant C restored" follows. d-uniqueness during M1:
   no state active during M1 writes d = 1 (only AFTERHASH/NEXTCL/SKIPLB set d, none
   active; TOLIT clears d at the end), so the unique d = 1 sign cell persists until
   TOLIT.
6. **Malformed-index lemma.** M2 evaluates every literal even after σ = 1 (no
   short-circuit: SKIPLB always proceeds to the next literal). Hence any ACC run
   evaluates every literal of every clause; a malformed literal (n ≤ u_l < 2^k)
   halts in REJ at NEXTBLK-on-# during its evaluation. Therefore malformed encoded
   tapes always halt in REJ, never ACC. Domain: u_l < 2^k (encode writes k bits;
   u_l ≥ 2^k is not a distinct encodable input).
7. **Runtime cosmetics.** Round trip ≤ 2L+2 (O(nkL) unaffected); strict-3-CNF closed
   form read with (max(1, log n))², i.e. stated for n ≥ 2 (unexpanded bound
   O(2^n(M_lit·n·k·L + L)) correct at n = 1); M4's explicit bound is far below
   Lemma 4.2's N·59·25^N (2^n·poly(n) vs 25^N with N = Θ(n log n)).

### 2.2 Lemma 4.2 proof (supplied — missing from Paper A text)

On a trajectory before first ACC, flags are all OK (ACC-free start; ERR excluded by
the applicable ERR-freedom lemma) and markers are fixed (L, INT,…, R), so a
configuration is determined by head position (≤ N choices), head state (|Q|), and
tape contents (|Γ|^L ≤ |Γ|^N): at most N|Q||Γ|^N configurations. A deterministic
accepting run visits distinct configurations c₀…c_{t_a} (a repeat before acceptance
would cycle forever without accepting), so t_a + 1 ≤ N|Q||Γ|^N, i.e.
t_a ≤ N|Q||Γ|^N − 1. ACC then reaches cell 0 within a further 1 + N/2 steps < N,
giving horizon T_N = N|Q||Γ|^N + N. ∎ Termination itself comes from the machines'
correctness proofs, not from Lemma 4.2. Horizon sufficiency has wide margin:
M* runs in O(2^n m²n²) vs horizon N·43·44^N + N (n = m = 100: log₂ ≈ 127 vs
≈ 55,721); M_SAT similarly far below N·59·25^N.

### 2.3 Dovetailing additions (C-2) and conversion wording

- Uniformity: the dovetailed algorithm B_k is uniform in k (one machine, k on the
  input tape in unary as part of the fixed dovetailing schedule); the delay bound
  O(K(|ψ|T+T²)) counts simulation steps of the candidate predictor plus bookkeeping
  per round, with K the fixed dovetailing constant.
- Degenerate inputs to the conversion (already handled in Step 0, restated for
  completeness): an empty clause → immediate NO without invoking A*; m = 0 (or all
  tautologies) → single clause (u∨v∨w), satisfiable, m′ = 1, guaranteeing the
  strict family's 1 ≤ m′; n = 0 reduces to the m = 0 case on 3 fresh variables.
  The reduction is total and polynomial.
- §5's N/(n log₂ n) → 3c+1 is scoped to the dense regime of §5.1 (m = Θ(n)); the
  Θ(n log n) conclusion used downstream is unaffected.

### 2.4 Theorem 4.3 edge-case completion (C-6)

M* decides S1-form TQBF (prenex prefix; matrix a conjunction of clauses; each clause
a set of literals, each variable at most once per clause; n ≥ 1, m ≥ 1). The
reduction from general TQBF is completed by standard facts, cited as such:
(i) TQBF with CNF matrix is PSPACE-complete: Tseitin gives φ(x) ↔ ∃y·ψ(x,y) with ψ
CNF pointwise, and Qx·φ(x) ↔ Qx∃y·ψ(x,y) with the ∃y block appended innermost
(evaluated after all x are assigned) — polynomial blowup. The quantifier-congruence
core of this step is Lean-checked (`semQ_congr`: pointwise-equivalent matrices give
equivalent quantified formulas under any prefix).
(ii) Per-clause literal deduplication and dropping tautological clauses preserve
truth under any prefix (tautology core Lean-checked: `tautology_clause_true`).
(iii) m = 0 (empty conjunction, true) and n = 0 (constant matrix) map to fixed
accepting/rejecting CA instances (e.g. the ring encoding ∃x₀(x₀) for true).
With (i)–(iii) the restricted problem (n ≥ 1, m ≥ 1, S1 rows) is PSPACE-hard and
M*'s domain suffices. Theorem 4.3's "space at most cn + c₀" is read with
n := |ψ| = L (S1 §4); N = max(3, cn+c₀+2) and N = L+2 coincide on the domain
(L ≥ 4 for n, m ≥ 1).

---

## 3. Constant resolution — no unsourced constant survives

The adopted exact equality c(3,ε) = (3/ε)⁹ is **unsourced and false near ε = 1**
(C_exp(1) ≈ 33,566.7 > 19,683 = 3⁹). What the primary sources support
(verify-conversion.md §3.1): [CIP06] §6.3 derives (k/ε)^{3k} only "roughly… for ε
sufficiently small" with α = O(k²/ε·lg(k/ε)); Calabro's dissertation (2009) states
the bound with explicit O(·) (Thm 5.15: each literal ≤ O(k/ε)^{3k}, |φ_i| ≤
O(k/ε)^{3k}n; Lemma 10.1: f ≤ O(k/ε)^{3k}); Cygan et al. and Brand–Dell–Roth print
the tidied equality as asymptotic shorthand.

**Resolved explicit bound (k = 3, ε ∈ (0,1]).** From the dissertation proof chain
(α₃(ε) = (8/ε)·lg(128/ε); θ₀,θ₁,θ₂ = 2, 2α, 16α²; Lemma 5.6 density):

  C(3,ε) ≤ C_exp(ε) := 4 + 2α₃(ε) + (32/3)·α₃(ε)² ≤ 2·(3/ε)⁹,

with named O(·) constant **C₀ = 2** (α₃ ≤ 56/ε² since lg(128/ε) ≤ 7/ε; then
C_exp ≤ 4 + 112/ε² + 33,450.7/ε⁴ ≤ 33,566.7/ε⁹ < 39,366/ε⁹). Both inequalities are
Lean-checked (`alpha3_le`, `cexp_le`). The explicit N bound restates as
N ≤ (v+3)(log₂(v+3)+2) + 4 + (4C_exp(ε)+1)(v+3)(3log₂(v+3)+7), so
N/log₂N ≤ (3c′+1+o(1))·v with c′ = 4C_exp(ε)+1 fully explicit. The asymptotic
contradiction is unaffected (only finiteness of C(3,ε) per ε is needed). Paper A's
26 Nov "keep (3/ε)⁹ with the O(·) caveat" decision is superseded by the
C_exp / C₀ = 2 form wherever an explicit bound is stated. Primary sources:
Calabro dissertation https://cseweb.ucsd.edu//~ccalabro/thesis.pdf (Thm 5.15 p. 46;
Lemma 5.14/(5.4) p. 46; α choice p. 45; Lemma 10.1 Ch. 10);
[CIP06] https://cseweb.ucsd.edu/~ccalabro/cip.pdf (§6, §6.3, Lemma 19; SHA-256
77d53411b4b3c8f5f512cfa54fa904cdbbb8fe3e7f5cd07a475adab643eff8b9).

---

## 4. What the Lean does and does not carry

`EMO_Completion_Cores.lean` (exit 0, no sorryAx, axioms standard-only) formalises
the checkable cores:

- **CA window layer (E-EMO-08 disposition):** `ring_windows_valid'` — every length-3
  window of a well-formed ring (corrected triple list, (L,INT,R) at the seam) is a
  valid V3 triple; `prop_E2_counterexample_cell2'` — the E.2 all-INT ring is
  invalid exactly at cell 2; `thm_E3_gated_repair_cell2'` — the E.3 gated repair
  (E-EMO-08-corrected triple (L,INT,R)) makes cell 2 valid while preserving
  validity at cells 0,1,3,4,5.
- **M4 counter core:** `intOf_cons`, `intOf_inc`, `intOf_lt`, `intOf_inj`,
  `intOf_iterInc_zero` (r increments from zero reach intOf = r), `counter_exhausts`
  (every assignment is reached within 2^n increments), `counter_least_witness`
  (least satisfying assignment reached first — the M4 exhaustion skeleton),
  `total_bound` (per-assignment cost ≤ B over ≤ 2^n assignments ⇒ total ≤ 2^n·B).
- **M* evaluation core:** `evalQ_correct` — the recursive quantifier-tree evaluator
  (M*'s L_semantic skeleton: leaf clause evaluation + quantifier fold) agrees with
  the standard recursive QBF semantics `semQ` for all prefixes and leaf functions;
  `semQ_congr` (quantifier-prefix congruence, the Tseitin step's core);
  `tautology_clause_true`; `tape_length_poly` (L = (m+1)(n+1) ≤ (n+m+1)² — the
  space bound's polynomial shape); `mstar_step_factor` (timing arithmetic).
- **Timing/space arithmetic:** `space_bound` (O(N)-space simulation shape),
  `mstar_step_factor`.
- **Constant:** `constant_k3` ((3/ε)^{3·3} = (3/ε)⁹ shape), `alpha3_le`
  (α₃ ≤ 56/ε²), `cexp_le` (C_exp ≤ 2(3/ε)⁹) — the §3 derivation's arithmetic,
  machine-checked over ℝ.
- **ETH skeleton:** `eth_skeleton` — the contradiction assembly with ETH as an
  explicit hypothesis (never discharged); `eth_epsilon_choice` (the ε = 1/k,
  k₀ = ⌈4/δ⌉+1 exponent arithmetic 2/k₀ < δ/2 in rational form).

**Not formalised, and why.** The full 999-row M_SAT and 1,324-row M* table
semantics (state-by-state positional inductions M1–M4 / L_semantic / L_term) are
not formalised: encoding either table in Lean and proving the positional
inductions is a multi-thousand-line development (table as data + simulation
relation + per-phase invariants), out of reasonable scope for this completion
pass. What carries those links instead: the completed hand proofs (§2 repairs
applied), transition-level verification of every claim in D2/M1–M4 against the
actual CSV rows (Agent A), static recomputation over all 999 rows, and the
reproduced batteries. The Lean cores above machine-check the parts where hand
arithmetic/induction is most error-prone (counter exhaustion, evaluation
recursion, timing bounds, the constant). A full Lean formalisation of either
machine remains open work and is labelled as such in both records. The D8
identity (package rule = §3 rule) rests on the filed 475,164-neighbourhood
rule-level check (0 mismatches) — computational evidence, re-verified
arithmetically this pass via the classification counts, not a Lean proof.

---

## 5. Erratum E-EMO-08 disposition

`EMO_Stage1_and_CA.lean`'s `validBndTriple` lists the 6th triple as (R,L,R); the
correct triple (per §3's V3 list and the gated-repair analysis) is (L,INT,R). The
file's E.2/E.3 windows (INT,R,L)/(R,L,INT) are unaffected. Disposition in this
pass: **fixed in the completion cores** — `EMO_Completion_Cores.lean` uses the
corrected list (L,INT,R) and proves the E.2/E.3 analogues against it
(`ring_windows_valid'`, `prop_E2_counterexample_cell2'`,
`thm_E3_gated_repair_cell2'`). `EMO_Stage1_and_CA.lean` itself is left as filed
(it is a reconstruction from the v0.19 Listing M3.1; the erratum stands recorded
against it, with the corrected development in the completion file). EMO item 4's
record should carry the erratum note (§7).

### 2.5 φ_M CA instantiation (closes gap G7)

The V1–V4 joint induction for φ_M, instantiated (not by template reference):
TM-level premises are hand-proved by L4 (positional invariant P): on every
S1-encoded trajectory (n ≥ 1, m ≥ 1) every read is a defined pair (so the
undefined→REJ completion never fires), the head stays in tape cells 0..L−1 =
ring cells 1..L, −1 moves fire only at h ≥ 1 and +1 moves only at h ≤ L−2, so
the head never sits on a boundary cell and δ never reads the filler V[Ex0a0].
Joint induction: (a) CA matches TM after t steps, (b) no ERR up to t. Base t = 0
is the D4 initialisation. Step: V1 from (b); V3 by case (1) copying the centre
marker (markers static); V4 by L4's boundary facts (per-cell V4 bars only a head
already on a boundary cell from moving off it — no head is ever on one); V2 /
preservation of (a) by the head-conservation argument of §2.1 item 4 (radius-1,
move ∈ {−1,0,+1}: exactly one cell clears its head, exactly the offset cell gains
it). ACC and REJ are absorbing, so no ERR after either halt. The §3-rule validity
analysis (D12 triples) applies to φ_M by the same construction as δ_{M_SAT}
(D8 identity is a property of the §3 construction, instantiated here with
δ_{M*}). Evidence: D4-layout CA battery run this pass
(`mstar_d4_ca_battery.py`): 600 exhaustive (n ≤ 3) + 300 random (n ≤ 5, m ≤ 5,
seed 20261207) instances — 0 ERR at any step, ACC reaches cell 0 iff the QBF is
true, arrival exactly t_a + 2 (acceptance at tape position 0), CA head tracks TM
step-for-step. This replaces the pre-D4-layout 444-instance check as the on-record
CA evidence for M*.

---

## 6. Theorem 4.3 — record (PSPACE-completeness of CA-PRED_{φ_M})

### 6.1 Exact statement (as it can honestly stand)

Let M* be the exhibited 43-state, 44-symbol machine (S1, 1,324 transitions)
deciding S1-form TQBF (n ≥ 1, m ≥ 1) in space exactly L = n+1+m(n+1), and φ_M
its §3 radius-one rule.

**Theorem 4.3.** *CA-PRED_{φ_M} is PSPACE-complete: membership by O(N)-space
simulation with a |Σ|^N-truncated counter (unconditional); hardness by
polynomial-time reduction from TQBF (PSPACE-complete, Stockmeyer–Meyer 1973;
CNF-matrix form via end-∃ Tseitin, with m = 0 / n = 0 / tautology cases mapped to
fixed instances, §2.4) through M* at horizon N·43·44^N + N.*

### 6.2 Proof chain, per-link status

| # | Link | Status | Evidence |
|---|---|---|---|
| 1 | Membership: CA-PRED_φ ∈ PSPACE for any fixed φ (two O(N) buffers + |Σ|^N-truncated counter; repeat ⇒ cycle ⇒ ACC never appears) | **Hand-proved, unconditional** | verify-conversion.md §5.1; Lean `space_bound` (arithmetic shape) |
| 2 | M* table identity: §3 rules = filed 1,324-row table on all 1,892 (state, symbol) pairs; generator regenerates byte-identically (SHA-256 36e27ee1…) | **Machine-verified** (independent re-derivation) | verify-mstar.md §1 (1,892/1,892, 0 mismatches) |
| 3 | Static layout: kind/f/q/c/k preservation over all 1,324 rows; L = (m+1)(n+1); cell 0 unique f = 1 | **Machine-verified** | verify-mstar.md §§1–2; Lean `tape_length_poly` |
| 4 | Mark-presence fixpoint: 55 nodes, 0 dangerous; 17/17 phase-mark table; alternation; 316 rows provably never fire on real trajectories | **Hand-proved** (control-graph level) + independently re-derived | verify-mstar.md §3 (D1/D2/D3 agree; soundness argument checked) |
| 5 | Positional invariant P (17-case induction: placement, lockstep, boundary safety, definedness) | **Hand-proved** (completed: scanner fill-ins §2.2-style; case-2 range tightened to [n, s_r]; the "1,924 assertions" figure is superseded by the verified 1,892/1,892 count) | verify-mstar.md §4 (case-by-case + P checked at every step in simulation, 0 failures) |
| 6 | Leaf-evaluation lemma L_semantic (inner/outer induction; s_k, v_r invariants; c = 0 never satisfies) | **Hand-proved** (completed: cites L1 preservation audits for (x,a)/q/c/k stasis) + **Lean-checked core** | verify-mstar.md §5; Lean `evalQ_correct` (recursive evaluator = standard QBF semantics) |
| 7 | Quantifier-tree induction P(d) (BTAT store/combine, RESET/RETURN; halting; exactly 2^n leaves, binary-counter order) | **Hand-proved** (completed: suffix-a fill-ins supplied) | verify-mstar.md §6 |
| 8 | Runtime: exact steps(n,m) = 2^n·[(n+1)²m² + ((n+1)²+5n+3)m + (2n+7)] − 2n − 4 = Θ(2^n m²n²), value-oblivious; strictly below horizon N·43·44^N + N | **Hand-derived + battery-verified exactly** (formula reproduces 8,764,536 and 41,831,336 step totals) | verify-mstar.md §6; Lean `mstar_step_factor` (arithmetic core) |
| 9 | φ_M ERR-freedom + CA/TM step identity + ACC timing (Lemmas 4.1/4.2 for φ_M) | **Hand-proved** (§2.5 instantiation) + D4 CA battery | verify-mstar.md §7; `mstar_d4_ca_battery.py` PASS (900 instances) |
| 10 | Hardness reduction: TQBF → S1 form (§2.4 (i)–(iii)) → M* in space L (c = 1, c₀ = 0, n := \|ψ\| = L) → ring N = L+2 in linear time → ACC at cell 0 ⇔ QBF true | **Hand-proved**; Tseitin congruence core + tautology core **Lean-checked** | verify-conversion.md §5.2; Lean `semQ_congr`, `tautology_clause_true` |
| 11 | TQBF is PSPACE-complete | **Cited** (Stockmeyer–Meyer 1973, STOC 1–9, DOI 10.1145/800125.804029 — attribution verified) | verify-conversion.md §5.2 |

### 6.3 Corroboration re-run this pass (Agent B + completion agent, 7 Dec 2026)

- Package battery reproduced exactly: **13,402 instances, 0 failures** (decision,
  P at every step, semantic invariants), 5,610 true / 7,792 false, 529 exercised
  transitions, 41,831,336 steps. Positional 9,402: 0 failures, 8,764,536 steps.
- Independent checkers (fresh code, importing nothing from the filed generators):
  1,892/1,892 §3-vs-table pair assertions; fixpoint D1/D2/D3 agree with filed
  counts (55/0/500/0; 43 pairs; 278-row lemma re-verified).
- Extended battery (new): 1,229 instances (n ≤ 13, m ≤ 20), 0 failures; exercised
  count stable at 529.
- D4-layout CA battery (new, §2.5): 900 instances PASS.
- Classification update (G12): 118 of the 246 "saturated-unexercised" rows are now
  **proved** WF-unreachable by the mark fixpoint (among the 316 never-firing
  rows); S1 §7(c)/§8 wording ("evidence, not proof") is partially superseded and
  should be updated at the next Doc edit. The 529 exercised count is stable
  evidence; proving 529 is exactly the WF-reachable set is not claimed.

### 6.4 Chips / open items (4.3)

- `human_refereed: false`. Specialist human audit outstanding; independent
  second-person replication outstanding (this pass's checkers are independent
  reimplementations by a second agent, which strengthens but does not replace
  human replication).
- Lean formalisation covers the cores in §4, not L2–L7 end-to-end. The filed S1
  Lean draft remains an axiom skeleton, correctly labelled NOT COMPILED; its
  "L_semantic/L_term OPEN" comment predates the 27 Nov hand proof (record-only
  staleness, G10).
- Stale-record inventory (G8): S1 §§2,3,4,6,7-opening and Paper A §4.3/Abstract
  contain passages superseded by the §7 addenda; cite the addenda (Paper A §9
  status row is current). Recommended Doc annotation at pack stage — citability
  only, no proof content affected.
- Membership (link 1) is unconditional and stands regardless of M*'s status;
  hardness stands conditional on links 2–9 as labelled. Under Paper A's own
  standards Theorem 4.3 remains "conditional" until specialist audit/replication
  close; at Lab bar the chain is complete with every link proved, checked, or
  cited as tabulated.

---

## 7. EMO items 1–4 records — confirmation

Checked against this pass's verification reports. **No change to the items'
statements or verdicts is needed**; two record-keeping updates should ride with
the pack-stage integration:

- **Item 1 (M_SAT correctness):** stands. Add the §2.1 repairs to the record's
  proof sketch (restated I-sync, completed discharges, M1 sat-hypothesis,
  malformed-index lemma) and the reproduced battery figures (§1.3). The 93
  saturated-unexercised transitions remain evidence-not-proof as recorded.
- **Item 2 (φ_M ERR-freedom):** stands, strengthened. The record should now cite
  the completed chain: fixpoint (55 nodes, 0 dangerous, independently
  re-derived) + positional P (case-by-case verified) + §2.5 V1–V4 instantiation +
  D4 CA battery (900 instances). The "1,924 assertions" figure should be replaced
  by the verified 1,892/1,892 count wherever the record quotes it. 118 of 246
  saturated-unexercised rows upgrade from evidence to proved-unreachable (G12).
- **Item 3 (M* correctness):** stands. Add the exact runtime formula
  steps(n,m) = 2^n·[(n+1)²m² + ((n+1)²+5n+3)m + (2n+7)] − 2n − 4 and the
  reproduced battery figures (§6.3).
- **Item 4 (Stage-1/3 Lean):** stands with the E-EMO-08 erratum note (§5): the
  filed file's 6th triple (R,L,R) is corrected to (L,INT,R) in
  `EMO_Completion_Cores.lean`, with the E.2/E.3 analogues re-proved against the
  corrected list (exit 0, axioms [propext] for the window theorems). The filed
  file itself is unchanged and remains a reconstruction from v0.19 Listing M3.1.

## 8. Final honest status

- **Theorem 5.1:** complete hand-proof chain, ETH-conditional as stated;
  constant resolved to the sourced C_exp / C₀ = 2 form with Lean-checked
  arithmetic; M_SAT link completed (7 repairs) and corroborated by exact battery
  reproduction. Ready for Lab admission as an ETH-conditional record with chips:
  human_refereed false, specialist audit outstanding, full-table Lean
  formalisation outstanding.
- **Theorem 4.3:** membership unconditional; hardness chain complete at
  hand-proof level (no blocking gaps; all gaps found were expository or
  record-keeping and are repaired or superseded above), with Lean-checked
  evaluation/congruence cores and a D4 CA battery closing the CA-transfer
  evidence loop. Ready for Lab admission with the same chips.
- **What remains open for both:** specialist human audit, independent human
  replication, end-to-end Lean formalisation of the two machine tables. None of
  these is papered over in the records above; each record carries them as
  labelled open items. Gemini loop audit comes at pack stage per the standing
  loop rules.

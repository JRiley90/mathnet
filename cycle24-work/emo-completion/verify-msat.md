# EMO Verification Agent A — M_SAT line-by-line verification (D2 + M1–M4)

Date: 7 December 2026. Verifier: EMO Verification Agent A (subagent, read-only on S2/Paper A/MATHNET model).
Sources checked: `sources/s2-live.txt` (S2 live export, §7 Lemma D2 lines 182–199, §7B Lemmas M1–M4 lines 200–210), `sources/papera-live.txt` (§3 rule V1–V4 + cases (1)–(4), Lemma 4.2, Lemma 5.2 statement), filed table `emo/work/sat_table_s2.csv` (999 rows, re-derived counts below), generator/battery files in `emo/work/` and `emo/row-for-row-replication/`.
Method: every transition-level claim in D2/M1–M4 checked against the actual CSV rows (state/read → next/write/move); static table facts recomputed over all 999 rows; TM batteries re-run (bounded + full package classes); CA trace re-run on the D2 counterexample/control tapes; verdicts compared against brute-force SAT on every re-run instance.

## Per-lemma verdicts

| Lemma | Verdict | One-line basis |
|---|---|---|
| D2 (ERR-freedom, S2 §7) | **SOUND-WITH-GAPS** | Conclusion true and boundary facts hold, but I-sync as worded is false at transient phases, I-region is not stated/proved precisely, the undefined-pair discharge is incomplete ("and so on"), one boundary bullet misstates the ENDCMP rows, and the CA head-conservation step is asserted, not proved. All gaps repairable in text; §7B's positional arguments supply most of the missing discharges. |
| M1 (literal evaluation, §7B) | **SOUND-WITH-GAPS** | Bit/block inductions correct against the rows; one missing hypothesis (sat-cleanliness outside s_l) needed for the "C restored" claim; d-uniqueness preservation used but not stated. Repairable. |
| M2 (clause evaluation) | **SOUND** (modulo M1's hypothesis fix) | Induction, empty-clause case, sat-carrying and clause-end behaviour all match the rows exactly. |
| M3 (formula evaluation) | **SOUND** | m = 0, all-satisfied, first-falsified-clause cases match rows; step bound ≤ H+1 correct. |
| M4 (counter exhaustion, halting, runtime) | **SOUND-WITH-GAPS** (cosmetic only) | int(v) exhaustion induction, j* flip argument, overflow-to-REJ and O(2^n(M_lit·n·k·L + L)) arithmetic all correct; strict-3-CNF closed form degenerates at n = 1 ((log n)² = 0) and "within Lemma 4.2's bound" is true but loose. No correctness gap. |

No gap found is fatal to the chain: every gap is repairable in text without changing the machine, the table, or any conclusion. The machine itself decided every re-run instance correctly (see Batteries).

## Static table facts recomputed (all 999 rows of sat_table_s2.csv)

- 999 defined rows; 57 non-halting state instances in the CSV (+ ACC/REJ with no rows = 59 states); 25 symbols. 59×25 = 1,475; undefined = 476 = 426 non-halting (57×25 − 999) + 50 halting. Matches S2 §6 exactly.
- Kind preservation: 0/999 writes change kind (B→B, V→V, S→S, L→L; #, |, $ never rewritten). First-flag: 0 B-writes change f. Matches I-kind / §3.
- Stronger static facts §7B relies on, verified: 0 B-writes change the block bit b; 0 L-writes change the literal bit; 0 S-writes change neg; the only V value-changing rows in the whole table are INC on V[0]→V[1] and INC on V[1]→V[0]. So block index bits, literal index bits and signs are static, and v changes only inside INC — exactly §7B's "Notation and static invariants".
- Defined read-sets per family (undefined pairs are real and must be discharged by region arguments): AFTERHASH 10/25, ENDCMP 2/25 (V only), INC 11/25 (B/V/# only), LIT1 4/25 (L only), LITSTART 4/25 (S with d=1 only), NEXTBLK 5/25 (# + B with β=0 only), NEXTCL 6/25, RETRY1 2/25 (L with α=0 only), SETB 4/25 (B with β=0 only), SKIPLB 9/25 (L + S with d=0 + |). START, TOFIRST, FINDA, PEEK, FINDB, RETRY, TOLIT, FAILLEFT are total (25/25).

## Lemma D2 — line-by-line findings (S2 §7, lines 182–199)

### I-kind (line 186) — SOUND
Verified over all 999 rows (above). "Hence the first cell is always the unique cell with f = 1" follows: initial encoding puts f=1 only at position 0 and no write creates/destroys f. "No write ever moves a symbol out of its region" is correct read positionally (kind at each position is invariant). No gap.

### I-sync (line 187) — GAP (repairable; the stated invariant is false as worded, a corrected form is true and sufficient)
The text claims: "At every moment during the comparison of literal ℓ against block j, there is exactly one beta-marked B cell … and exactly one alpha-marked L cell …, and the two marks are at the same bit index i." Checked against the rows, this fails at five transient phases of every comparison:
1. FINDA on L[·a] clears α (write L[·], +1) before PEEK marks the next α — between the two steps α-count = 0.
2. FINDB on B[·b] clears β (write B[·], +1) before SETB marks the next β — β-count = 0.
3. NEXTBLK marks β at the next block before RETRY1 re-marks α — α-count = 0 during the RETRY scan.
4. LIT1 marks α before TOFIRST marks β — β-count = 0 during the TOFIRST scan.
5. After the final FINDB (more=0 → ENDCMP) both counts are 0 through ENDCMP/TOLIT/SKIPLB.
The true invariant, which does support every use made of I-sync, is: at each FINDA-entry synchronisation point (after TOFIRST, after SETB, after RETRY1) there is exactly one β and exactly one α, at the same bit index i; at all times there is at most one α and at most one β; β exists whenever FINDB is scanning and α exists whenever FINDA is scanning. My instrumented re-run checked the FINDA-entry form on all exhaustive n ≤ 2 instances: 0 violations (see Batteries). The safety conclusions drawn from I-sync (SETB stands on a B cell; FINDB stops at the β frontier; FINDA stops at α) all follow from the corrected invariant plus the phase order, so the gap is repairable by restating I-sync with its synchronisation points. Severity: repairable in text. Not fatal: no boundary or definedness conclusion changes.

### I-region (line 188) — GAP (repairable; statement too vague to carry the load placed on it)
"Each state only ever stands in its region: … TOFIRST/FINDA/PEEK/FINDB/SETB/ENDCMP/NEXTBLK/RETRY/RETRY1/TOLIT/SKIPLB in the block and clause areas as their rules require" is not a checkable invariant: no per-state position sets are given, and no induction step is written ("each proved by induction on machine steps" is asserted for all three invariants, but only I-kind's proof — the 999-row check — is actually supplied). The boundary analysis and the undefined-pair bullet both rest on I-region. The missing content is exactly the positional analysis that §7B M1–M4 later provides (head positions at each state entry). Repair: either state per-state position sets in §7 and prove them by the same induction M1 uses, or make D2 explicitly import the §7B entry-position facts. The corroborating claim (states at position 0 exactly {START, TOFIRST, FINDB, FAILLEFT}; at L−1 exactly {AFTERHASH, NEXTCL}) was reproduced exactly in my full re-run (see Batteries). Severity: repairable in text.

### Boundary analysis (lines 189–196) — mostly SOUND; two defects
- TOFIRST/FAILLEFT −1 bullets: SOUND. Rows: TOFIRST/FAILLEFT move −1 on every non-f symbol and +1 (to FINDA/INC) on B[0f], B[0bf], B[1f], B[1bf]; by I-kind the unique f=1 cell is position 0, so no −1 fires at position 0. (Note TOFIRST on B[1bf] writes B[1bf] unchanged — β already 1; unreachable on WF trajectories where β=0 at entry, harmless.)
- FINDB bullet: SOUND. FINDB moves −1 on every non-β symbol, +1 on B[·b]/B[·bf] after clearing β; the β frontier (corrected I-sync) is reached before any −1 at position 0; at block 0 bit 0 FINDB reads the β cell at position 0 and moves +1. Re-run: minimum position of any −1 move over all package classes = 1 (verbatim below).
- LIT1/PEEK position bounds: SOUND. LIT1 fires at s_l+1 ≥ H+2 = n(k+1)+2; PEEK fires at s_l+2+i ≥ H+3.
- SETB bullet: SOUND given corrected I-sync. more=1 is set by PEEK exactly when the cell after the α bit is L(·,0), i.e. i+1 ≤ k−1 on a WF trajectory, i.e. block bit i+1 exists; SETB's only rows are B(β=0) → FINDA, +1, so SETB never reads V. The text's "more = 1 ⟺ bit i+1 exists" skips the α-uniqueness step (PEEK on L[·a] gives more=0); with α-uniqueness stated it is exact. Cosmetic.
- The +1-target bullet (FINDA, TOLIT, RETRY, SKIPLB, START, INC, NEXTBLK): SOUND in substance, imprecise in wording. Targets: FINDA→α bit (≤ L−3, since α sits at s_l+1+i and s_l+1+(k−1) ≤ L−3 as |,$ follow); TOLIT/RETRY→the unique d=1 sign cell; SKIPLB→next S(d=0) or |; START→# at H ≤ L−2 (START on # moves +1 onto H+1 ≤ L−1, firing at L−2); NEXTBLK→β=0 B at a block start, +1 landing ≤ H−1... (lands at block-start+1 ≤ H−k ≤ L−2). INC's target is misdescribed as "the next block": INC moves +1 across B/V cells toward the first V(0) or #; it fires at positions ≤ H−1 and reads # with move 0. Re-run: minimum margin (L−1−pos) of any +1 move = 1. Cosmetic wording fix for INC.
- Line 195 — FACTUAL ERROR (repairable): "ENDCMP, NEXTBLK, INC read # with move 0 and go to REJ". ENDCMP has no # row: ENDCMP(neg,eq) is defined only on V[0], V[1] (8 rows total), always move +1 (to TOLIT or NEXTBLK). It is NEXTBLK that reads # (→REJ, move 0) after ENDCMP's +1 from the last block's V cell lands on #. The boundary conclusion (no move past #) still holds, but the bullet misstates the table and, read literally, hides that ENDCMP-on-# is an undefined pair that the region argument must exclude (it is excluded: ENDCMP is entered only by FINDB's +1 from the last β bit, landing exactly on V(v_j)). Severity: repairable in text.
- Undefined-pair bullet (line 196) — GAP (repairable; incomplete discharge). It discharges SETB, RETRY1, ENDCMP, LITSTART explicitly and waves at the rest with "and so on". The remaining partial families each need their entry-position argument, all of which check out against the rows but none of which is written in §7:
  - LIT1 (L only): entered by LITSTART's +1 from s_l onto s_l+1, an L cell by encoding. ✓
  - NEXTBLK (B(β=0)/# only): entered by ENDCMP's +1 from V(v_j) onto (j+1)(k+1), which is B(β=0) (β all cleared at ENDCMP) or # when j=n−1. ✓ (Needs the end-phase of corrected I-sync: β-count 0 at ENDCMP.)
  - INC (B/V/# only): entered at position 1 from FAILLEFT; scans B/V cells rightward to V(0) or #; never reaches S/L/|/$. ✓
  - AFTERHASH (S/|/$ only): entered at H+1, which by encoding is S, |, or $. ✓ (Its d=1 S-rows are unreachable on WF trajectories since C holds at START→AFTERHASH; harmless.)
  - NEXTCL (S(d=0)/|/$ only): entered at a clause-start cell with C holding, so the S cell has d=0. ✓
  - SKIPLB (L/S(d=0)/| only): entered at s_l+1; scans L cells to the next sign cell (d=0 by d-uniqueness) or |. ✓ Its L[·a] rows are unreachable-WF (α all cleared) but defined, so no stuck risk.
  - LITSTART's own discharge also needs the neg-match noted: LITSTART(0) has rows on S[nd]/S[nds] (mismatched neg) — unreachable-WF since LITSTART(neg_l) is entered only on S(neg_l,1,·); harmless.
  With these six discharges added (all are one-liners from §7B entry positions), the bullet is complete. Severity: repairable in text.

### CA-level step (line 197) — GAP (repairable; head-conservation asserted, not proved)
The joint induction structure is right: (a) CA matches TM after t steps, (b) no ERR up to t; base t=0 is the D4 initialisation. The step correctly invokes V1 (from (b)), V3 (case (1) copies the centre marker, markers static), V4 (head never on a boundary cell — tape positions 0..L−1 are ring cells 1..L, interior — and never moves off the tape, by the boundary analysis; this matches Paper A §3's per-cell V4, which bars only a head already on a boundary cell from moving off it). Two things are asserted rather than proved:
1. V2 / preservation of (a): that case (4)'s synchronous update moves the single head exactly once (source cell clears its head, target cell gains it, no duplication/loss) is not argued. It is true for the §3 construction (radius-1: the target cell's neighbourhood contains the source head, and δ's move is ±1 or 0), and the D8 rule-level check (475,164 neighbourhoods, 0 mismatches) corroborates it computationally — but D2 presents itself as a proof, and the one-paragraph local argument should be written. My CA trace re-run confirms step-for-step head tracking on the CE/control tapes (below).
2. "After acceptance the head is in the absorbing ACC state (a self-loop), so no ERR arises after halting" — correct, but the REJ case should be named too (REJ is equally absorbing; D2's scope includes malformed-index tapes that halt in REJ, and ERR-freedom after REJ-halt needs the same sentence). Cosmetic.
Severity: repairable in text. The scope restriction to encoded tapes is essential and correctly stated; the all-B[0] counterexample (ERR at t=7) reproduced exactly in my CA re-run (ring N=8, L=6 — S2's example omits N; cosmetic).

### D2 scope note
D2 claims ERR-freedom also on encoded tapes with literal indices ≥ n, empty clauses and m=0. The §7 boundary bullets cover NEXTBLK-on-# and the empty-clause FAILLEFT entry, and M1(c)/M2/M3 cover the semantics; but §7 alone does not spell out that on a malformed-index tape the head still never reads an undefined pair before NEXTBLK halts in REJ — that follows from M1's block-iteration analysis (the comparison against blocks 0..n−1 proceeds identically whether or not u_l < n). Repair: one sentence importing M1(c). Repairable.

## §7B line-by-line findings (lines 200–210)

### Static invariants + invariant C (line 201) — SOUND
Verified over all 999 rows (above): only β, α, d, sat and v_j ever change. C (all markers 0) is the right clause-boundary invariant. One usage subtlety the text does not flag: C holds at clause boundaries and at SKIPLB entries, but not during a literal evaluation (the current sign cell carries d=1 and sat=σ_{q−1}). M1/M2 handle this correctly via the σ parameter; a reader could misread "C preserved" claims without that note. Cosmetic.

### M1 (line 202–206) — SOUND-WITH-GAPS (one missing hypothesis)
- (a) Entry: SOUND against rows. LITSTART(neg) on S(·,1,·) → LIT1, +1 (4 rows, incl. mismatched-neg rows unreachable-WF). LIT1 on L(b,·) → TOFIRST, write L(b,1), −1 ✓. TOFIRST scans −1 to the unique f=1 cell, writes B(b,1,1), +1 to FINDA(neg,1) ✓ (rows B[0f]→B[0bf], B[1f]→B[1bf]).
- (b) Inner induction: SOUND. FINDA on L(·,1) → PEEK(neg,bit,eq), write L(bit,0), +1 ✓; on all other symbols FINDA +1 unchanged ✓ (total family, scan cannot stick; termination at the unique α). PEEK on L(·,0) → FINDB(more=1), write L(bit,1), −1 ✓; on any other symbol → FINDB(more=0), −1 ✓ — including L(·,1), which on a WF trajectory cannot be the cell after the cleared α bit (α-uniqueness), so more=1 ⟺ i<k−1 exactly as claimed. FINDB on B(b,1,f) → write B(b,0,f), +1, eq2 = eq ∧ (x=b) ✓ (checked: FINDB(0,1,1,1) on B[0b]→SETB(0,0), on B[1b]→SETB(0,1), on B[1bf]→SETB(0,1) write B[1f] — f preserved). SETB on B(b,0,f) → FINDA, write B(b,1,f), +1 ✓. End case i=k−1: FINDB → ENDCMP at V(v_j) with α=β=0 and eq2=1 ⟺ u_l=j ✓ (MSB-first equality of k-bit strings). One wording slip: SETB entry is written B(b_{j,i+1},0,0) — f=0 is correct on WF trajectories (i+1≥1, f=1 only at position 0) but SETB also has f=1 rows (B[0f],B[1f]), unreachable-WF; the proof does not note this. Cosmetic.
- (c) Outer induction: SOUND against rows. ENDCMP(neg,1) on V(v) → TOLIT(v XOR neg), +1 ✓ (ENDCMP(1,1): V[0]→TOLIT(1), V[1]→TOLIT(0)); ENDCMP(neg,0) → NEXTBLK ✓. TOLIT(t) on S(neg,1,sat) → SKIPLB(sat ∨ t), write S(neg,0,0), +1 ✓ (TOLIT(1) on S[pd]→SKIPLB(1) write S[p]; TOLIT(0) on S[pds]→SKIPLB(1) — sat-carrying correct). NEXTBLK on B(b,0,f) → RETRY, write B(b,1,f), +1 ✓; on # → REJ ✓. RETRY on S(·,1,·) → RETRY1, +1 ✓ (total family). RETRY1 on L(b,0) → FINDA(neg,1), write L(b,1), move 0 ✓ (only 4 rows; entry lands on s_l+1 whose α was cleared in the previous block pass — correct).
- GAP (repairable): M1's hypothesis states "all other d, alpha, beta = 0" but says nothing about sat outside s_l, while (c) concludes "with invariant C restored", and C requires all sat=0. If some other sign cell carried sat=1 at entry, C would not be restored (TOLIT clears only s_l's sat). M2's induction does maintain other-sat=0, so the chain is sound once M1's hypothesis is strengthened to "all sat=0 except possibly σ on s_l". As printed, M1(c)'s C-claim does not follow from M1's stated hypothesis. Severity: repairable in text (one clause added to the hypothesis; M2 already supplies it).
- GAP (cosmetic/repairable): d-uniqueness preservation during M1 is used (RETRY/TOLIT stop at "the unique d=1 sign cell") but not stated. It follows from the rows: no state active during M1 writes d=1 (only AFTERHASH/NEXTCL/SKIPLB set d, none active; TOLIT clears d at the end). One sentence repairs it.
- Step count: "k round-trips of length ≤ 2L plus one retry scan ≤ L, so O(nkL)" — a round trip is FINDA scan (≤L) + PEEK (1) + FINDB scan (≤L) + SETB (1) ≤ 2L+2, not ≤2L; O(nkL) unaffected. Cosmetic.

### M2 (line 207) — SOUND
Empty clause: AFTERHASH/NEXTCL on | → FAILLEFT, −1, no writes, C preserved ✓. Entry writes S(neg,1,0) ✓ (AFTERHASH/NEXTCL clear any sat). Induction on q via M1: σ_q = OR_{p≤q} val_v(l_p) ✓ by TOLIT's sat∨t rule and SKIPLB's write S(neg_{q+1},1,σ_q) ✓ (SKIPLB(1) on S[p]→LITSTART(0) write S[pds]; SKIPLB(0) on S[p]→ write S[pd]). Clause end: SKIPLB(1) on | → NEXTCL +1; SKIPLB(0) on | → FAILLEFT −1 ✓; C holds in both (last TOLIT cleared sat/d; α=β=0 from M1 end-phase). Step count O(|c|·nkL) ✓. The only dependency is M1's strengthened hypothesis above. Note the machine evaluates every literal even after σ=1 (SKIPLB always proceeds to the next literal — no short-circuit); M2's induction correctly reflects this, and it is what makes malformed-index rejection unconditional (see M4 note).

### M3 (line 208) — SOUND
START from any position ≤H scans to # and steps +1 into AFTERHASH at H+1 in ≤H+1 steps ✓ (START total; # at H precedes $). m=0: H+1 is $, AFTERHASH→ACC ✓. Induction over clauses via M2 ✓. First falsified clause → FAILLEFT with C and v unchanged (no V writes outside INC — verified over all rows) → scans to f=1 cell → INC at position 1 ✓ (FAILLEFT on B[·f]→INC +1). "≤L steps" for the FAILLEFT scan ✓.

### M4 (lines 209–210) — SOUND-WITH-GAPS (cosmetic only)
- INC analysis: SOUND. INC starts at position 1; rows: B(·)→INC +1 unchanged, V(1)→INC write V(0) +1, V(0)→START write V(1) +1, #→REJ. With k≥1 the scan visits V(v_0),…,V(v_{n−1}) in order; j*=min{j:v_j=0} flip argument gives int(v′)=int(v)+1 exactly; all-ones flips all to 0 and halts REJ on #. START re-entry at (j*+1)(k+1) ≤ H ✓ (j*=n−1 lands on # itself, START→AFTERHASH, fine). C preserved (INC writes only V) ✓. n=1,k=1 edge: INC starts on V(v_0) at position 1 directly; argument holds ✓.
- Exhaustion: SOUND. Satisfiable case via t*=min{int(v): v⊨ψ} and induction r=0..t*−1 (each r<t* falsifies some clause, M3(ii)→INC increments); unsatisfiable case exhausts all 2^n and overflows ✓. Halting: every M3 run terminates (M1/M2 scans terminate at invariant-guaranteed targets; step counts finite), and the counter strictly increases, so M_SAT always halts ✓.
- Runtime arithmetic: SOUND. Per assignment: M3 costs O(L) scan + Σ_c O(|c|·nkL) = O(M_lit·nkL + L); M1's per-literal O(nkL) = n blocks × (k round trips O(L) + retry O(L)); 2^n assignments ⇒ O(2^n(M_lit·n·k·L + L)) ✓. Strict 3-CNF: M_lit=3m, k=⌈log2 n⌉, L=n(k+1)+2+m(3k+4)=O(n log n) for m≤cn, so M_lit·n·k·L = O(m·n²·(log n)²) ✓.
- Cosmetic gap 1: at n=1, (log n)²=0, so the closed form O(2^n·m·n²·(log n)²) degenerates; read with k=max(1,⌈log2 n⌉) it should be (max(1,log n))² or stated for n≥2. The unexpanded bound O(2^n(M_lit·n·k·L+L)) is correct at n=1.
- Cosmetic gap 2: "so M_SAT always halts within Lemma 4.2's bound" — true (2^n·poly(n) ≤ N|Q||Γ|^N since N=Θ(n log n) and |Γ|^N=25^N dominates), but Lemma 4.2's bound is a generic configuration count; M4's explicit bound is far stronger and the comparison step is not written. One line repairs it.
- Domain note (cosmetic): §5/§7B malformed-index scope is n ≤ u_l < 2^k (u_l is a k-bit value; §7B notation states u_l ∈ {0,…,2^k−1}). Indices ≥2^k are not distinct encodable inputs (encode() writes v mod 2^k). S2 §5's table says only "index ≥ n"; the upper bound should be stated. Behaviour on the proper malformed range verified: REJ in all tests (below), including a malformed literal after a true literal in the same clause — guaranteed by M2's no-short-circuit evaluation, though §7B never states the "malformed ⇒ always REJ, never ACC" lemma explicitly. Repair: one short paragraph (any ACC run must evaluate every literal of every clause; a malformed literal halts REJ at NEXTBLK-on-#; hence no ACC on malformed tapes). Severity: repairable in text.

## Batteries re-run (verbatim results)

All re-runs executed 7 Dec 2026 by this agent. TM engine: package `emo_sat_literal_machine.py` TABLE (verified identical to sat_table_s2.csv by the row-for-row pass's mapping check; my static recomputation above used the CSV directly). Verdicts compared to brute-force SAT on every instance.

### (1) Bounded battery (exhaustive n=1–3 + bounded random + edges + strict 3-CNF + invariant spot-check)
```
EXHAUSTIVE n=1..3: instances=1123 steps=326783 nonTF=0 verdict_mismatch=0 exercised=360 minpos=1 minmargin=1 FINDAentry_inv_violations=0
RANDOM(seed4242, bounded): instances=2775 steps=150441874 nonTF=1 verdict_mismatch=0 exercised_cum=474 minpos=1 minmargin=1
STRICT3CNF n=5: instances=60 bad=0
```
- Exhaustive classes replicate fast_battery.py exactly ((1,3,2),(2,2,2),(3,1,3)): 400+463+260 = 1,123 instances, 0 STUCK/OUT, 0 verdict mismatches vs brute force, min −1-move position 1, min +1-move margin 1. FINDA-entry invariant (exactly one α, exactly one β) checked on every FINDA entry for n≤2: 0 violations — supports the corrected I-sync.
- Random: seed 4242, counts (3,4,1200),(4,6,1200) full, then bounded (5,8,200),(6,10,100),(7,12,50),(8,14,25) = 2,775 instances. Cumulative exercised transitions reached 474 — exactly the claimed package count. The single nonTF was my 5,000,000-step cap, not a machine fault: instance n=8,m=14 (seed-stream index 10) halts F in 5,961,833 steps when re-run with a 50M cap. 0 verdict mismatches.
- Edge cases: m=0 → ACC (4 steps); empty clause → REJ; [[],[(0,0)]] → REJ; proper malformed indices (n≤u<2^k): n=3,u=3 (three clause shapes), n=5,u=5, n=5,u=7 after a satisfied first clause, n=6,u=6, n=1,u=1 → REJ in all 7 tests, including malformed literal following a true literal (no-short-circuit rejection confirmed). Two initial test anomalies (n=3,u=5 → ACC; n=2,u=3 → ACC) traced to encode() writing u mod 2^k (u≥2^k is outside the encodable domain; the tapes encode u=1 in both cases) — not machine faults; see M4 domain note.

### (2) Full package battery (exact fast_battery.py SAT classes, integer engine)
```
FULL SAT package classes: instances=5273 steps=705556456 nonTF=0 exercised=474 minpos=1 minmargin=1 at0=['FAILLEFT', 'FINDB', 'START', 'TOFIRST'] atL=['AFTERHASH', 'NEXTCL'] elapsed=204.0s
```
Exact reproduction of the claimed battery: 5,273 instances (1,123 exhaustive + 4,150 seed-4242 random), 705,556,456 steps, 0 STUCK, 0 tape-exit, 0 timeout (cap 20M/instance), 474 exercised transitions, minimum −1-move position 1, minimum +1-move margin 1, states at position 0 exactly {FAILLEFT, FINDB, START, TOFIRST}, states at position L−1 exactly {AFTERHASH, NEXTCL} — every figure matches S2 §7/§8 and fast_battery.json verbatim. Note: this battery checks TM-level definedness/boundaries/verdicts (0 ERR at TM level = 0 STUCK/OUT); CA-level ERR corroboration is item (3).

### (3) CA-level trace (d2-ce-trace.py re-run, emo_ca_full rule, D4 layout, filler B[0])
```
RESULTS: {'CE1': ('ERR', 7), 'CE2': ('HALT', 25), 'CONTROL-m0': ('HALT', 4)}
```
CE1 (all-B[0] tape, N=8): ERR at t=7 — reproduces S2 §7's counterexample verbatim (START walks onto the R cell; V4 violation). CE2 (encoded unsatisfiable, n=1): CA head tracks the TM step-for-step (START→LIT1→TOFIRST→FINDA→PEEK→FINDB→ENDCMP→TOLIT→SKIPLB→REJ), flags OK throughout, REJ at t=25, no ERR. m=0 control: ACC at t=4, no ERR. This corroborates joint-induction claim (a) (one CA step = one TM step, single head preserved) on these tapes; it is corroboration, not a substitute for the missing local head-conservation argument in D2.

### (4) The 93 saturated-unexercised transitions
Verified from filed data: `sat-transition-classification.csv` has 999 rows with class counts EXERCISED-WF 442, EXERCISED-MALFORMED-ONLY 32, EXERCISED-ARBITRARY-ONLY 136, EXERCISED-FUZZ-ONLY 248, PROVED-UNREACHABLE 48, SATURATED-UNEXERCISED 93 (442+32+136+248+48+93 = 999 ✓). `final-classification.json`: final exercised union 858, remaining 141 = 48 + 93 ✓. So the "93" is arithmetically consistent with the filed classification and the ≈661k-iteration fuzz record (fuzz-sat.json). This agent did not re-run the 661k fuzz; the 93 remain, as S2 §8 states, evidence-not-proof: none of the 93 is needed by D2/M1–M4 (the proofs show WF trajectories read only within the discharged read-sets; the 93 are FINDB f-reads, β/α/d-mismatched reads etc. that the corrected invariants exclude on WF trajectories — but that exclusion is exactly the I-region/I-sync content that §7 states only in sketch form, so the 93 cannot be promoted to proved-unreachable on WF trajectories without the repairs above; on arbitrary tapes they are simply unexercised).

## Exact conditions under which M_SAT correctness is established at hand-proof level

M_SAT correctness (decides SAT, always halts, ERR-free under φ_SAT) is established at hand-proof level for:
- every n ≥ 1, k = max(1, ⌈log2 n⌉), every m ≥ 0, every CNF formula ψ whose literal indices satisfy u_l < n (valid domain), encoded exactly as S2 §2 (tape length L = n(k+1)+2+Σ_c(1+|c|(k+1)), f=1 at position 0 only, all markers 0, all v_j=0 initially), under the D4 ring layout (N=L+2, head START at ring cell 1, filler B[0] on boundary cells) and the §3/§6 rule (δ_SAT with undefined→REJ completion and absorbing ACC/REJ, D8 identity);
- ERR-freedom additionally on the wider encoded domain (m=0, empty clauses, n≤u_l<2^k malformed indices), with malformed tapes halting in REJ (never ACC) once the no-short-circuit sentence is added;
- runtime O(2^n(M_lit·n·k·L + L)) TM steps (hence within Paper A Lemma 4.2's configuration bound), and for strict 3-CNF with m≤cn, O(2^n·m·n²·(log n)²) for n≥2.
Conditions/qualifications: (i) the seven repairable text repairs listed below are applied (none changes the machine or any conclusion); (ii) hand proof only — no Lean 4 formalisation, no specialist audit, no second-person replication is claimed or supplied here; (iii) nothing is claimed for n=0, for u_l≥2^k as distinct inputs, or for non-encoded well-formed rings (ERR can occur there — CE1).

## Required text repairs (complete list, all repairable, none fatal)
1. Restate I-sync with synchronisation points (exactly one α and one β at FINDA entries; at most one of each at all times; β present during FINDB scans, α during FINDA scans). [D2]
2. Give I-region per-state position sets (or import §7B entry positions) and write the induction step; add the six missing undefined-pair discharges (LIT1, NEXTBLK, INC, AFTERHASH, NEXTCL, SKIPLB). [D2]
3. Correct line 195: ENDCMP never reads #; NEXTBLK (and INC) read # with move 0. Fix INC's +1-target description. [D2, cosmetic]
4. Write the CA case-(4) head-conservation argument (V2/claim (a) preservation); name REJ alongside ACC for post-halt ERR-freedom; state N=8 in the CE1 example. [D2]
5. Strengthen M1's hypothesis with sat-cleanliness outside s_l; state d-uniqueness preservation during M1. [M1]
6. Add the malformed-index lemma (no-short-circuit ⇒ malformed literal always evaluated ⇒ REJ, never ACC) and the u_l<2^k domain bound in §5. [M4/§5]
7. Runtime cosmetics: (max(1,log n))² or n≥2 for the strict closed form; one line comparing M4's bound to Lemma 4.2; round-trip ≤2L+2. [M4/M1]

## What was NOT verified
- Lean 4 formalisation / specialist audit / second-person replication: out of scope, remain open as S2 states.
- The full ≈661k-iteration fuzz behind the 93 saturated-unexercised count: filed data checked arithmetically, fuzz not re-run.
- CA batteries beyond the CE/control traces (S2 §7's n=1–2 79/79 CA claim): not re-run; TM-level exhaustive n=1–3 (1,123 instances) re-run instead, plus CA traces above.
- M* (TQBF machine): out of scope for Agent A.

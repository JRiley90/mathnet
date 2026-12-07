# EMO Verification Agent B — M* proof chain, line-by-line verification

**Date:** 7 December 2026. **Scope:** the M* (TQBF machine) proof chain in S1 §7 — mark-presence fixpoint, 17-case positional induction, L_semantic + L_term — verified against the filed 1,324-row table. S1, Paper A and the MATHNET model were **not** edited.

**Sources used:** `sources/s1-live.txt` (S1, exported live 7 Dec 2026; §7 addenda at lines ~174–209, Lean draft ~210+), `sources/papera-live.txt`, `sources/s2-live.txt` (for the V1–V4 template only); filed table `emo/close-out/tqbf_machine_table_s1.csv` (byte-identical to `tqbf_machine_table.csv`, SHA-256 `36e27ee13500bb7a3ba31eb1b07ab9d6872cdf7d43ba7f7b3277e857c793db73`, 57,747 bytes — recomputed); `emo/close-out/emo_tqbf_machine_s1.py`, `s1_checks.py`; `audit-fixes/emo/mstar_battery.py`, `mstar_static.py`; `audit-fixes/carve-out/emo/report.md` + `work/check1–7.py`; `audit-fixes/grok-blind-verification/report.md`.

**Method / independence:** two fresh checkers written for this verification, importing nothing from the filed generators or carve-out scripts: `verify_mstar_static.py` (own CSV parser; §3 handlers re-derived from the S1 §3 prose; three fixpoint variants; per-case static patterns; boundary arithmetic; horizon bound) and `verify_mstar_sim.py` (own encode/brute/P-checker; invariant P + semantic invariants checked at every step). Filed batteries were also re-run as-is for comparison. All numbers below are recomputed, not copied.

## Verdict summary

| Link | Content | Verdict |
|---|---|---|
| L0 | §3 rules = filed table (1,892 pairs); generator regeneration | **SOUND** |
| L1 | Static layout: kind/f/q/c/k preservation + encode layout; L=(m+1)(n+1); cell 0 unique f=1 | **SOUND** |
| L2 | Mark-presence fixpoint: 55 nodes, 0 dangerous, phase-mark table, alternation | **SOUND** |
| L3 | Allowed reads ⊆ defined rows (43 instances) | **SOUND** |
| L4 | 17-case positional induction P (placement, lockstep, boundary safety, definedness) | **SOUND-WITH-GAPS** (minor: §4.4) |
| L5 | Leaf-evaluation lemma (inner/outer induction) | **SOUND-WITH-GAPS** (minor: §5) |
| L6 | Quantifier-tree induction P(d) | **SOUND-WITH-GAPS** (minor: §6) |
| L7 | Halting + O(2ⁿm²n²) bound + horizon | **SOUND** (exact formula in §6) |
| L8 | CA-level ERR-freedom transfer (V1–V4 template) | **SOUND-WITH-GAPS** (§7) |
| L9 | Finite batteries as corroboration | **SOUND** (reproduced exactly) |
| — | **M* correctness at hand-proof level (TM level)** | **SOUND, conditional on L0–L7** (§10) |
| — | Machine-checked / specialist-audited status | **Still open** — correctly recorded; nothing here changes it |

No logical hole was found in the TM-level chain. Every gap found is expository, record-keeping, or in the CA transfer step (L8), which is not needed for M* correctness itself. The exact conditions are listed in §10.

## 1. L0 — Table identity and census

Recomputed from `tqbf_machine_table_s1.csv`: 1,324 data rows; 43 concrete states; 17 base names; 44 symbols; 0 duplicate (state, read) pairs; moves 694×(+1), 343×(−1), 287×(0); 1,892 possible pairs, 568 undefined, 0 undefined with state ACC/REJ; every next_state ∈ Q. All agree with S1 §§1, 6, 9 and Appendix B (per-base row counts: START 33, FINDSEP 88, ROWS 6, ROWMARK 12, FINDV0 88, READX 64, GOC 352, NEXTC 48, FINDVM 176, MARKNEXTV 64, FINDVMEND 88, BTLEFT 88, BTAT 64, RESET 33, RETURN 32, ACC 44, REJ 44).

**§3-vs-table check (independent):** handlers re-derived from the S1 §3 prose were compared against the table on **all 1,892 (state, symbol) pairs** — definedness plus (next_state, write, move): **1,892 assertions, 0 mismatches** (1,324 defined rows matched; 568 undefined pairs matched). The filed S1 generator `emo_tqbf_machine_s1.py`, re-run in a clean directory, also reproduces the filed CSV byte-for-byte (57,747 bytes, same SHA-256). L0 is SOUND. (As S1 §9 correctly states, this verifies transcription fidelity, not prose-alone replication.)

**Field-preservation audits (all 1,324 rows, recomputed):** kind preserved 0 violations; f preserved **in both directions** 0 violations; q preserved 0; c preserved 0; k preserved 0. x-changes 48 (BTAT 32, RESET 16); a-changes 16 (BTAT only); x,a preserved outside BTAT/RESET (0 violations); a preserved outside BTAT (0 violations). Marker audit: 111 set (START 1, ROWMARK 6, FINDV0 16, MARKNEXTV 64, NEXTC 24), 158 clear (ROWS 6, GOC 24, FINDVM 64, FINDVMEND 32, BTAT 16, RESET 16), 506 preserve-m=1, 549 preserve-m=0 (sum 1,324); per kind V 80/128, C 18/24, S 13/6. Setters exactly {START, ROWMARK, FINDV0, MARKNEXTV, NEXTC}; clearers exactly {ROWS, GOC, FINDVM, FINDVMEND, BTAT, RESET} — matching S1 §3. BTAT combination verified on all 16 (q,a,v,f) cases with x=1 (v2 = a∨v for E, a∧v for A; halt iff f=1); BTAT x=0 store verified on 32 cases (x:=1, a:=v, m:=0, +1, to RESET); GOC literal evaluation verified on 24 cases (s2 = s ∨ (P∧x=1) ∨ (N∧x=0); c=0 never satisfies).

## 2. L1 — Static tape layout

S1 §7's layout claim: L=(m+1)(n+1) (= n+1+m(n+1), same number); cell 0 unique f=1; cells 0..n−1 are V; cell n is S(#); row r (1≤r≤m) occupies cells r(n+1)..r(n+1)+n−1 (C) with separator at r(n+1)+n; s_r := r(n+1)−1 gives s_1=n, s_{m+1}=L−1. Verified: (i) encode (re-implemented from S1 §2) produces exactly this layout with zero marks and f=1 only at position 0 — checked on every simulated instance (§8, clause b0, 0 failures); L formula checked on 800 instances by re-running `s1_checks.py` (0 mismatches) and on all simulation instances. (ii) Kind preservation (0 violations) keeps every cell in its region forever; f preservation both directions (0 violations) keeps cell 0 the unique f=1 cell; q/c/k preservation (0 violations) keeps quantifiers, clause entries and separator kinds static — the last three are needed by L_semantic (§5) and are now on record here. L1 is SOUND. Note S1 §7 attributes the layout to "kind/f-preservation" alone; the initial layout additionally needs encode's output shape (b0), which holds by construction and by check.

## 3. L2 — Mark-presence fixpoint (independent re-derivation)

Three variants recomputed from the CSV (fresh code):

- **D1, tightened (state × vec × has-set), rule "reading m=1 requires vec bit 1": 55 reachable nodes, 0 dangerous (set-while-present), 500 read-marked-while-absent encounters, 0 L2 violations (clear without prior set).** Matches carve-out check6 exactly (re-run of check6.py also reproduces 55/0/500/0).
- **D2, tightened (state × vec): 43 reachable pairs, 0 dangerous, 316 impossible encounters; D1 projects onto D2 exactly.** Has-set multiplicity profile: 32 pairs ×1 variant, 10 ×2, 1 ×3 (=55) — matches the Grok-verification resolution of "43 vs 55".
- **D3, Grok matching-rule BFS: 43 (state, mask) pairs, 730 enabled edges** — matches Grok. **278-row lemma re-verified:** exactly 278 rows read an unmarked K-symbol while the K-mark is present at entry; **0 of the 278 are mask-relevant** (every one is a self-loop preserving state and mask). So Grok's conclusion stands only with the lemma, exactly as S1's blind-corroboration note records; Grok's "dangerous: 0" is vacuous under its own filter.

**Entry vectors:** every concrete state and every base has **exactly one** entry mark-vector (s,v,c): START/BTLEFT/BTAT/RESET/RETURN/ROWMARK/ACC/REJ (0,0,0); FINDSEP/ROWS (1,0,0); FINDV0/MARKNEXTV (0,0,1); READX/GOC/FINDVM (0,1,1); NEXTC (0,1,0); FINDVMEND (1,1,0) — the 17/17 phase-mark table, confirmed. **Alternation:** from any post-set-K node, no second set-K edge is reachable without an intervening clear-K edge (0/0/0 for S/V/C, checked by reachability on the D2 graph). **Graph structure:** entry graph recomputed (e.g. READX only from FINDV0/MARKNEXTV, GOC only from READX, NEXTC only from GOC, FINDVM/MARKNEXTV/FINDVMEND chain as claimed; scanner self-loops present, omitted in the carve-out report's listing — immaterial); bases reachable from READX avoiding FINDVMEND are exactly {READX, GOC, NEXTC, FINDVM, MARKNEXTV}; READX unreachable from READX avoiding FINDVMEND+GOC; READX unreachable from FINDVMEND avoiding FINDSEP or ROWS; READX unreachable from ROWS avoiding ROWMARK. All match carve-out verdicts 2 and 4.

**Soundness of the fixpoint (checked, since everything rests on it):** the abstraction α(config)=(state, presence vector) is a sound over-approximation. Induction on steps: the initial vector (0,0,0) is exact (encode writes m=0 everywhere). A real step reading m=1 has the mark at the head, so the true vector bit is 1, so the abstract edge is not excluded as impossible. A real set step from a reachable abstract node: 0 dangerous edges means the abstract bit is 0, hence (induction hypothesis: abstract = true presence, count ≤1) no other mark of that kind exists, so the step creates exactly one mark and the abstract update (0→1) stays exact. Clears/preserves likewise. Hence every real trace is an abstract path, at most one mark per kind ever, entry vectors are the singletons above, and L2/alternation hold on real traces. The one premise is count≤1 at t=0 (true) — there is no circularity. **Row census:** 1,008 distinct rows are enabled in D2; 316 distinct rows are read-marked-while-absent at every reachable node, hence **provably never fire on any real trajectory** (cross-tab vs S1 §8 classification: 0 of the 316 are EXERCISED-WF, as required; 118 of the 246 SATURATED-UNEXERCISED rows are among the 316 — see §9, gap G12). L2 is SOUND.

## 4. L3 + L4 — Allowed reads and the 17-case positional induction

### 4.1 L3

Allowed-read sets stated from §3 + layout (START: V∪{S(#,0)}; ROWS: marked S; ROWMARK: unmarked C; READX: marked V; NEXTC: C∪S; MARKNEXTV: unmarked V; BTAT/RETURN: V; RESET: V∪{S(#,0)}; scanners and ACC/REJ: all 44) compared with defined sets: **allowed ⊆ defined for all 43 instances**; definedness is parameter-uniform (1 distinct defined-set per base, 17/17). Sole deviation: ROWMARK is defined on marked C as well (3 extra rows; write re-marks idempotently; unreachable under P since ROWMARK entry has no C-mark). L3 is SOUND.

### 4.2 L4 — case-by-case verification

Each case was checked three ways: (a) its table claims against the CSV (defined set, next/write/move patterns — all subsumed by the 1,892-pair check in §1, plus the per-base patterns recomputed: e.g. GOC 352 rows all move +1; NEXTC 48 rows all −1 reading only C/S; READX 64 rows all +1 reading only marked V; BTAT 64 rows: +1×32 (x=0), −1×16 (x=1,f=0), 0×16 (x=1,f=1)); (b) its boundary arithmetic symbolically (grid n,m≤12, all r,i: 0 failures — the inequalities are in fact immediate: every −1 fires at h≥1, every +1 at h≤L−2, using L≥4, s_r≤L−3 for r≤m, r(n+1)+i≤L−2); (c) P as a per-step predicate in simulation (§8: 0 failures on 13,402 + extended instances, including exact mark placements, lockstep, and the stronger FINDSEP range h∈[n,s_r] — entry is at h=n and FINDSEP never moves left; S1's stated [0,s_r] is true but loose).

Closure (entry facts ⇒ exit facts), with the table rows each step uses:

| Case | Entry facts (from predecessor) | Exit facts established | Rows used |
|---|---|---|---|
| 1 START | h=0, no marks (initial; or RETURN) | S-mark at s_1=n; ROWS(1) at h=n | V→+1 (32); S(#,0)→mark,0 (1) |
| 2 FINDSEP | S-mark s_r, h=n≤s_r (case 11) | ROWS at h=s_r | S m=1→0 (3/v); else +1 (41/v) |
| 3 ROWS | h=s_r marked S | $: BTLEFT at L−2; else ROWMARK at r(n+1) | S($,1)→−1; S(#/\|,1)→+1 (3/v) |
| 4 ROWMARK | h=r(n+1), C m=0, no marks | C-mark at r(n+1); FINDV0 at r(n+1)−1 | C→mark,−1 (6/v) |
| 5 FINDV0 | C-mark r(n+1) (k=0), h=r(n+1)−1 | V-mark 0 (i=0); READX(v,0) at 0; i=k=0 | V f=1→mark,0 (16/v); else −1 (28/v) |
| 6 READX | h=i=v-mark, C-mark r(n+1)+i | GOC(v,s,x_i) at i+1 | V m=1→+1 (16/inst) |
| 7 GOC | V-mark i, C-mark r(n+1)+i, h=i+1 | C cleared; NEXTC(v,s′) at r(n+1)+i+1 | C m=1→clear,+1 (3/inst); else +1 (41/inst) |
| 8 NEXTC | h=r(n+1)+i+1, V-mark i, no C/S marks | i<n−1: C-mark i+1, FINDVM; i=n−1: S-mark s_{r+1}, FINDVMEND(v∧s) | C→mark,−1; S→mark,−1 (12/inst) |
| 9 FINDVM | V-mark i, C-mark r(n+1)+i+1, h=r(n+1)+i | V cleared; MARKNEXTV at i+1 | V m=1→clear,+1; else −1 |
| 10 MARKNEXTV | h=i+1 unmarked V, C-mark r(n+1)+i+1 | V-mark i+1; READX at i+1; i′=k′=i+1 | V m=0→mark,0 (16/inst) |
| 11 FINDVMEND | V-mark n−1, S-mark s_{r+1}, h=r(n+1)+n−1 | V cleared; FINDSEP(v′) at h=n | V m=1→clear,+1; else −1 |
| 12 BTLEFT | h=L−2, no marks | BTAT(v) at h=n−1 | V→0; else −1 |
| 13 BTAT | h∈[0,n−1] V, no marks | x=0: store, RESET at h+1; x=1,f=0: BTAT(v2) at h−1; x=1,f=1: ACC/REJ | V only (32/v) |
| 14 RESET | h∈[1,n], no marks | x cleared on h..n−1; RETURN at n−1 | V→clear x,+1 (32); S(#,0)→−1 (1) |
| 15 RETURN | h∈[0,n−1] V, no marks | START at h=0 | V f=1→0; V f=0→−1 (32) |
| 16–17 ACC/REJ | halting | absorbing | self-loops (44 each) |

Scanner steps (cases 2, 5, 7, 9, 11, 12, 14, 15 and the scanning parts of 1, 13) are monotone moves toward a target whose existence and uniqueness follow from L1+L2+placement (unique f=1 at 0; unique mark of each kind at the stated position); each scanner is total (44/44 defined) except START/RESET/RETURN, whose P-ranges confine reads to V∪{S(#,0)} / V / V respectively — all defined. Partial states under P read only: START V or S(#,0); ROWS marked S; ROWMARK C; READX marked V; NEXTC C/S; MARKNEXTV unmarked V; BTAT V; RESET V or S(#,0); RETURN V — every such pair is defined (§1). Hence P ⇒ at every step: defined read, head in [0,L−1], −1 only at h≥1, +1 only at h≤L−2. The induction is closed: mark placements are established by cases 1, 4, 5, 8, 10 and carried unchanged by cases that do not write the marked cells (writes occur only at the head; e.g. GOC's head stays >i so the V-mark at i is untouched — verified in simulation by exact placement checks at every step). The case-5 correction note (FINDV0 traverses separators and earlier rows, not only f=0 cells) is correct.

### 4.3 The "1,924 assertions" claim

S1 §7 states all 1,924 transition-level assertions pass. **This number is not reproducible from the filed materials:** no Gemini checker defining the 1,924 is filed in `audit-fixes/` (searched), and 1,924 ≠ 1,892 (all pairs) and ≠ 1,324+568 decomposed any filed way (difference 32 is unexplained). My equivalent complete check is **1,892/1,892 pair assertions, 0 mismatches** (§1), which covers every pair's definedness, next state, write and move — the same space the 1,924 purports to cover. The 1,924 figure should be treated as an unverified count superseded by the 1,892 count; it does not affect soundness. (Gap G1.)

### 4.4 L4 gaps (all minor)

- **G1 (record, S2):** 1,924 figure unreproducible — see §4.3.
- **G2 (exposition, S3):** within-scanner preservation/termination is compressed into "scans … until" in cases 2, 5, 7, 9, 11, 12, 15. The fill-in is standard (monotone head, distance-to-target measure, uniqueness from L1/L2) and is supplied in §4.2 above; no case needs a fact not available.
- **G11 (S3):** case 2's range [0,s_r] is looser than the true [n,s_r]; harmless.
- **G3 (exposition, S3):** S1 §3's marker sentence ("exactly one marked separator / variable cell / column cell at every moment during the evaluation of a leaf") is literally false against the phase table (e.g. NEXTC has no C/S mark; ROWMARK none). The phase table is the correct statement and is what P and the fixpoint use. §3's "set by exactly one state (START/NEXTC …)" is likewise loose (two states set the S-mark).

With those recorded, **L4 is SOUND-WITH-GAPS**: the induction logic is sound and now independently checked; the gaps are presentation and one unverifiable count.

## 5. L5 — Leaf-evaluation lemma

Line-by-line: START→ROWS(1) at s_1=n ✓ (case 1). Outer induction: entry ROWS(v_r) at s_r with v_r=∧_{j<r}C_j(x) ✓ (base r=1: v=1, empty AND; step via FINDVMEND→FINDSEP→ROWS). r≤m ⇒ s_r=r(n+1)−1≤L−n−2≤L−3, so ROWS takes the non-$ branch ✓. ROWMARK→FINDV0 establishes C-mark at r(n+1), V-mark at 0, READX(v_r,0) ✓ (FINDV0's table entry writes s=0). Inner induction: READX(v_r,s_k) at h=k with s_k=∨_{i<k}lit_{r,i}(x_i) ✓ (base s_0=0); GOC sets s_{k+1}=s_k∨lit_{r,k}(x_k) by the verified 24-case formula, with c=0 never satisfying, so an all-0 row gives s_n=0 ✓; k<n−1 advances via NEXTC/FINDVM/MARKNEXTV ✓; k=n−1 marks s_{r+1}, sets v_{r+1}=v_r∧s_n (NEXTC's FINDVMEND parameter, verified) ✓. At r=m: ROWS($)→BTLEFT→BTAT(v_{m+1}) with v_{m+1}=∧_j C_j(x) ✓. Semantic invariants checked at every relevant step in simulation (s at READX/GOC/NEXTC entries, v at ROWS/FINDVMEND entries, leaf value at BTLEFT entry): 0 failures (§8). Step count: row r costs Θ(rn²) (n zig-zags of length Θ(rn)); Σ_r = Θ(m²n²) ✓ — exact leaf count in §6.

**Gap G4 (S3):** the lemma asserts "(x,a) unchanged" and treats lit_{r,i} and q_i as the encoded values without citing the preservation audits. They hold: x/a change only in BTAT/RESET (neither fires during a leaf), q/c/k never change (§1 audits, 0 violations; simulation checks (x,a) frozen across every leaf and static layout at every leaf boundary: 0 failures). The proof should cite L1's audits explicitly; with that citation L5 is complete. **L5: SOUND-WITH-GAPS (minor).**

## 6. L6 + L7 — Quantifier-tree induction, halting, bound

**P(d) checked line-by-line.** Base d=n is L5 ✓. Step (P(d)⇒P(d−1), 1≤d≤n): first P(d) application gives BTAT(v_0) at d−1 with x_{d−1}=0 preserved and x_d..=1; BTAT x=0 stores a_{d−1}:=v_0, x_{d−1}:=1 (32-case store check ✓); RESET clears exactly x_d..x_{n−1} (head enters at d, scans V-cells to #, preserving a — verified) ✓; RETURN→START ✓; second P(d) application (prefix now ending in 1, suffix 0s, a_{d−1}=v_0 preserved by P(d)'s prefix-preservation) gives BTAT(v_1) with a_{d−1}=v_0 intact; BTAT x=1 combines v_2=v_0∨v_1 (E) / v_0∧v_1 (A) = val(d−1) by the 16-case combine check ✓; d−1≥1: −1 to BTAT(v_2) at d−2, and P(d−1)'s remaining clauses hold (x_{d−1}..=1: x_{d−1}=1 by the store, x_d..=1 by the second P(d); prefixes preserved; no marks by phase table) ✓; d−1=0: halts ACC iff v_2=val(0)=1 ✓. Initial configuration satisfies P(0)'s hypothesis (encode: x=a=0, no marks, START at 0) ✓. Simulation confirms the consequences at every step: BTAT store/combine firings, leaf order exactly binary-counter (x_{n−1} fastest), exactly 2ⁿ leaves per run, halting decision = brute on all instances (§8).

**Gaps (S3):** **G5a** P(d) as stated is silent on a_d..a_{n−1} at start and end; the induction needs "arbitrary/irrelevant" there (true: L5 never reads a; BTAT within the subtree writes only a_h for h≥d, which is also why (a_0..a_{d−1}) preservation holds — the text asserts preservation without this one-line justification). **G5b** the step's final "establishing P(d−1)" does not re-verify P(d−1)'s preservation/suffix clauses (they follow as traced above). Both are fill-ins, not holes.

**Termination and exact runtime (L7).** Termination follows by the P(d) induction (each P(d) run terminates: L5 terminates by scanner termination + finitely many rows/columns; the step composes two terminating runs with finite RESET/RETURN scans). The runtime is in fact **value-oblivious** — step count depends only on (n,m), verified on a grid (n,m≤8, multiple instances per pair, identical counts) — with exact closed form, derived from the case costs and verified against every grid point and battery total:

  steps(n,m) = 2ⁿ·[(n+1)²m² + ((n+1)²+5n+3)m + (2n+7)] − 2n − 4  =  Θ(2ⁿm²n²).

(Leaf cost (n+1)²m(m+1)/2+…; backtrack overhead (n+4)2ⁿ−2n−4.) Cross-check: summing the formula over the battery compositions reproduces the measured totals exactly — 8,764,536 steps for the 9,402 exhaustive instances and 41,831,336 for the 13,402 package instances. Horizon: steps(n,m) < N·43·44^N (N=L+2) with wide margin — e.g. n=m=1: 44 steps vs horizon ≈1.9×10¹²; a crude explicit bound already gives worst log-margin 23.95 on n,m≤64, and 44^N dominates 2ⁿ·poly(n,m) for all n,m≥1 since N=(m+1)(n+1)+2. S1's "strictly below" is correct; **G6 (S3):** as printed it omits the constant-tracking, now supplied. (Lemma 4.2's generic configuration-count bound would in any case suffice given halting in space L.) **L6: SOUND-WITH-GAPS (minor). L7: SOUND.**

## 7. L8 — CA-level ERR-freedom transfer

S1 §7 claims the CA joint induction is "identical to Lemma 5.2 (S2 §7) once the TM-level boundary and defined-read safety holds". S2 §7's CA step is present as cited (s2-live.txt line 197: V1 by no-ERR, V2 by one head, V3 by marker copying, V4 by boundary analysis). The TM-level premises for φ_M are now hand-proved (L4: defined reads + head confined to tape cells 0..L−1 = ring cells 1..L, so the undefined→REJ completion never fires on encoded trajectories and the head never sits on a boundary cell; the filler V[Ex0a0] is therefore never read by δ). What is **not** on record for φ_M: (i) the V1–V4 instantiation written out for φ_M itself (the transfer is asserted in one line); (ii) a CA battery under the **D4 layout** for M* — the 444-instance CA check (0 ERR) ran under the package's pre-D4 layout, and Paper A's D4-layout timing recheck (89 runs) was for M_SAT. S1 §2's "relabelling" argument for the shift is sound given L4 (behaviour identical because boundary cells are never read), but a D4-layout M* CA run would close the evidence loop. **G7 (S2 for the ERR-freedom lemma as a CA statement; no effect on M* TM correctness): L8 SOUND-WITH-GAPS.** Theorem 4.3's Lemma 4.1 dependency additionally needs the §3-rule validity analysis (D12 triples) applied to φ_M — Paper A §3/D8 covers the construction-vs-embedding identity for δ_{M_SAT}; the φ_M instantiation inherits the same construction, but the record should say so explicitly rather than by template reference alone.

## 8. L9 — Batteries: filed claims vs re-runs

| Battery | Filed claim | This verification | Match |
|---|---|---|---|
| Package 13,402 (exhaustive 9,402 + sampled 4,000) | 0 mismatches/boundary violations; 5,610 true / 7,792 false; 529/1,324 exercised | **13,402 instances, 0 failures** (decision, P at every step, semantic invariants); **5,610 / 7,792**; **529 exercised**; 41,831,336 steps | Exact |
| Positional 9,402 (n=1,2 m≤3; n=3 m≤2) | 0 failures (head-range + mark-placement) | **9,402 instances, 0 failures**; 8,764,536 steps; 529 exercised; min −1 position 1; min +1 margin 1 | Exact |
| mstar_battery.py (CSV-driven) | 13,402; 0 bad; 41,831,336 steps; margins 1/1 | Re-run: **13,402; 0 bad; 41,831,336 steps; margins 1/1** (identical log) | Exact |
| s1_checks.py | 568 undefined (0 ACC/REJ); kind 0; L-check 800/0; edge cases OUT/STUCK as in S1 §5 | Re-run: identical outputs (m=0 OUT 3/4 steps; n=0 OUT; empty clause F; brute matches) | Exact |
| check6.py (fixpoint) | 55 nodes; 0 dangerous; 500 impossible; 0 L2 | Re-run: identical; my fresh D1/D2/D3 agree (§3) | Exact |
| S1 generator regeneration | byte-identical, SHA 36e27ee1… | Re-run in clean dir: **BYTE-IDENTICAL**, same SHA | Exact |
| Extended (new) | — | **1,229 instances, 0 failures** (1,200 random n≤7,m≤8 seed 777 + 29 targeted incl. (13,1), (11,4), (1,20), (6,12), all-A/all-E, empty-clause and identity-matrix clauses); 134,380,360 steps; exercised still **529** (union over B1∪B2∪B3 = 529) | New evidence |

Step totals are seed-independent given the (n,m) composition because runtime is value-oblivious (§6) — which is why the Python, C and my batteries all report 41,831,336. The exercised-transition count is stable at **529** across B1, B2 and the extended B3 (n up to 13, m up to 20): the 479 mark-enabled rows beyond the 529 (§3) never fire on any well-formed run tested, consistent with P's positional constraints excluding them in practice; proving 529 is exactly the WF-reachable set would need a P-row analysis beyond the batteries and is not claimed here. My P-checker is strictly stronger than the filed invariant-I checker (exact per-case placements + semantic s/v/leaf/BTAT checks + leaf-order/count + (x,a)-freeze + static-layout recounts at leaf boundaries), so the 0-failure result subsumes check4/check7's claims on the same instances; check4/check7 were therefore not re-run separately (their scripts and logs remain as filed). The 444-instance CA embedding battery was not re-run (it requires the package CA module `emo_ca_full.py`, not in the close-out folder; see G7). Finite evidence remains finite evidence: it corroborates P and L_semantic on the tested classes and is not used as a proof step anywhere above.

## 9. Gaps register

| # | Severity | Gap | Effect |
|---|---|---|---|
| G1 | S2 (record) | "1,924 assertions" unreproducible; no filed checker; superseded by verified 1,892/1,892 (§4.3) | Record only |
| G2 | S3 | Scanner preservation/termination compressed in P cases | None; fill-in in §4.2 |
| G3 | S3 | S1 §3 marker sentence literally false vs phase table; "exactly one state" loose | Exposition only |
| G4 | S3 | L5 cites no preservation audits for (x,a)/q/c/k stasis | None; audits in §1 |
| G5 | S3 | P(d) silent on suffix a; P(d−1) clauses not re-verified in text | None; fill-ins in §6 |
| G6 | S3 | Horizon "strictly below" without constants | None; exact formula in §6 |
| G7 | S2 (CA lemma) | φ_M V1–V4 instantiation by template reference; no D4-layout M* CA battery on record | ERR-freedom as CA statement; not M* correctness |
| G8 | S2 (record) | Stale paragraphs contradicting §7 addenda (§10 list) | Record must cite addenda |
| G9 | S3 (record) | close-out report.md "30 consuming transitions" as a total (158 is correct; 30 = C/S subset); mstar_static.py base-parse merges FINDV0 as "FINDV" and omits the f-check its header promises | Record only; superseded by §1 audits |
| G10 | S3 (record) | Lean draft comment calls L_semantic/L_term OPEN (26 Nov draft predates 27 Nov hand proof); draft correctly labelled NOT COMPILED, axioms = L1/L3/L2/L4/L8 obligations | Record only |
| G11 | S3 | Case 2 range [0,s_r] looser than true [n,s_r] | None |
| G12 | S3 (record) | S1 §7(c)/§8 "246 saturated-unexercised = evidence, not proof" now partially superseded: 118 of the 246 are proved WF-unreachable by the mark fixpoint (§3); P restricts further (WF-firable ⊆ 1,008 mark-enabled rows) | Classification wording should be updated when next edited |

S1 = blocks the hand-proof claim; S2 = must fix in the record / CA statement; S3 = minor. **No S1 gaps.**

## 10. Stale-record inventory (G8) and exact conditions

**Stale passages that contradict the §7 addenda — the record must cite the addenda, not these:** S1 Status paragraph (line 3: "that remains a hand argument" without noting the transition-level hand proofs now printed — partially updated: it does note "a hand proof of both halves is printed in section 7"); S1 §2 filler paragraph (line 106: "no analogue of the M_SAT ERR-freedom lemma is supplied for M*" — superseded by fixpoint + P); S1 §3 intro (line 111: "not a proved lemma"); S1 §4 (line 132: confinement attributed to "the hand argument H.3"); S1 §6 (line 170: "hand argument, not a proved lemma"); S1 §7 claim paragraph (line 172: H.3 DERIVED as the standing argument) and "What is NOT proved" opening sentences (a) "remains a hand argument (CCM H.3)" and (b) "No ERR-freedom lemma is supplied … remains open" (line 174) — both superseded within the same element by the attempt records, carve-out record, blind-corroboration note, positional hand proof (lines ~175–202) and L_semantic/L_term (lines ~203–209); S1 Appendix C first bullet opening (line 374, corrected by its own Update). Paper A: §4.3 main paragraph ("no ERR-freedom lemma is supplied for φ_M (finite evidence only)"; "all-size correctness … (CCM H.3, DERIVED)") — the positional half carries a 27 Nov supersession note, but the L_semantic/L_term hand proof is not recorded in §4.3; Abstract ("all-size correctness proofs for M* and M_SAT … remain") is ambiguous against hand proofs existing. Paper A §9 status row (line 130) is current and is the passage to cite. None of this affects the proofs; it affects citability. Recommended (for the parent/next edit round, not done here): annotate S1 §§2,3,4,6,7-opening and Paper A §4.3/Abstract with "superseded by §7 addenda (26–27 Nov 2026)" pointers.

**Exact conditions for M* correctness at hand-proof level.** M* halts in ACC iff the QBF is true, for every S1-encoded instance with n≥1, m≥1 (rows of exactly n entries; m=0, n=0 and zero-length rows excluded as in S1 §5), **conditional on**: (C1) the filed table is the machine (L0: §3=table on 1,892 pairs — verified); (C2) encode's output layout incl. zero marks and unique f=1 (L1 — verified); (C3) the mark-presence fixpoint (L2 — re-derived, soundness in §3); (C4) allowed⊆defined (L3 — verified); (C5) positional invariant P (L4 — verified case-by-case + simulation; minor gaps G1/G2/G11 only); (C6) leaf lemma + P(d) (L5/L6 — verified modulo citation fill-ins G4/G5); (C7) termination (L7 — exact step formula). Space: exactly L cells, head in [0,L−1] throughout, so c=1, c₀=0 with n:=|ψ|=L and ring size N=L+2 as Theorem 4.3 requires. For the CA statement (φ_M ERR-freedom / Theorem 4.3's Lemma 4.1 dependency), additionally: (C8) the §3-rule V1–V4 analysis instantiated for φ_M under the D4 layout with filler V[Ex0a0] (L8/G7 — template present, instantiation + D4 M* CA battery outstanding).

**What remains open (unchanged, correctly recorded):** Lean 4 end-to-end formalisation (0 sorry/0 axiom) of L2–L7 (the filed draft is an axiom skeleton, NOT COMPILED); specialist complexity audit of the hand proofs; independent replication by a second person. Paper A remains NOT submission-ready and Theorem 4.3 remains CONDITIONAL under Paper A's own standards until those close — this verification discharges the M* condition at hand-proof level only and does not alter that status.

## Artefacts

- `verify_mstar_static.py` / `.log` — table census, preservation audits, 1,892-pair §3 check, allowed⊆defined, fixpoints D1/D2/D3 + 278-row lemma + alternation + entry graph, per-case patterns, boundary arithmetic, horizon bound.
- `verify_mstar_sim.py` / `.log` — P + semantic simulation (B1 9,402; B2 13,402; B3 extended). `verify_mstar_sim_b12_partial.log` — first B1/B2 run (superseded by full rerun; identical B1/B2 numbers).
- `rerun_s1_checks.log`, `rerun_mstar_battery.log`, `rerun_generator_s1.log`, `rerun_check6.log` — filed batteries re-run verbatim.
- `obliviousness.log` — step-count obliviousness grid (n,m≤8) behind the exact formula in §6.
- `rows_enabled.log` — 1,008 mark-enabled / 316 mark-impossible row census (§3).

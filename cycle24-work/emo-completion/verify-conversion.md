# EMO Verification Agent C — Conversion (§5.1), Timing (Lemma 4.1/4.2), Theorem 4.3 chain, and the (3/ε)⁹ constant

**Date:** 7 December 2026. **Scope:** verification only. Paper A / S1 / S2 / MATHNET model were not edited.
**Sources read:** `sources/conv-live.txt`, `sources/papera-live.txt`, `sources/s1-live.txt`, `sources/s2-live.txt` (exported live 7 Dec 2026); carve-out report Task 3; `emo/work/c_constant.py/.log`, `k3_bound.log`, `lemma41_d4.py/.log` (lemma41_d4.py re-run in this session, output identical to log).
**Primary sources opened in this session:** Calabro 2009 UCSD dissertation (full PDF, Ch. 5 pp. 38–48, Ch. 10); Calabro–Impagliazzo–Paturi CCC 2006 author-hosted PDF (7 pp., SHA-256 `77d53411b4b3c8f5f512cfa54fa904cdbbb8fe3e7f5cd07a475adab643eff8b9`, matching Paper A's recorded hash); Cygan et al. §3.1 and Brand–Dell–Roth §2 (secondary restatements); Stockmeyer–Meyer 1973 attribution checks. URLs in §7.

**Severity scale:** Critical = proof breaks as written; Major = false load-bearing claim; Moderate = fillable missing step; Minor = wording/numeric slip, conclusion unaffected.

## Executive verdicts

| Item | Verdict |
|---|---|
| Conversion Steps 0–4 + bridge (Paper A §5.1 incorporated proof) | **Sound**, conditional on M_SAT all-size correctness (S2 §7B hand proof), Lemma 5.2, D8 identity. No critical gap. |
| Costing (i)–(iv) | **Sound.** (iv)'s Θ-conclusion correct; one unscoped limit survives in §5 (Minor, C-3). |
| ETH contradiction, Paper A dovetailing form | **Sound** against D6 little-o ETH, modulo uniformity details (Moderate, C-2). |
| ETH contradiction, conv-live §4 standalone | **Major gap (C-1):** contradicts only the s₃-form; its claim "little-o form is equivalent to s₃ > 0" is false as stated. Superseded by Paper A; must not be cited standalone for D6. |
| Pass-1 fixes G1–G6 / C1–C3 | **All present and effective** in papera-live.txt (table §2.5), with the §5 residual in C-3. |
| (3/ε)⁹ constant | **Resolved.** Exact equality unsourced and false near ε = 1. Sourced explicit bound: C(3,ε) ≤ C_exp(ε) ≤ 2·(3/ε)⁹ (C₀ = 2 named). Full derivation §3. Asymptotic contradiction unaffected. |
| Lemma 4.1 timing | **Verified.** Formula t_a + 1 + min(p+1, N−p−1) correct; re-run 119/119. Conditional on boundary-safety invariant (supplied for M_SAT by Lemma 5.2; for M* by unaudited positional hand proof). |
| Lemma 4.2 horizon | **Statement true** (proof supplied §4.2); **proof not printed** in Paper A despite §9 claim (Minor, C-5). Horizon T_N sufficient with wide margin vs M* O(2ⁿm²n²). |
| Theorem 4.3 membership | **Sound unconditionally** for CA-PRED_φ. |
| Theorem 4.3 hardness | **Sound modulo** M* correctness + φ_M ERR-freedom (hand proofs) **and** a Moderate citation/conversion gap (C-6): S1-form TQBF completeness + m = 0 / n = 0 / tautology cases not addressed. Stockmeyer–Meyer correctly invoked for hardness. |

---

## 1. Conversion verification (conv-live.txt + Paper A §5.1 incorporated proof)

Paper A §5.1 (27 Nov 2026) incorporates the conversion with two material improvements over conv-live.txt: the refined Step 0 variable count and the uniform-dovetailing contradiction. Both texts were checked; divergences are flagged.

### 1.1 Step 0 — padding/deduplication (≤3-CNF → strict family)

**Verdict: correct in Paper A form; conclusion correct in conv-live form with an incomplete distinctness argument (Minor, C-4).**

Checked line by line:

- Empty clause → NO without invoking A*. Correct.
- Collapse repeated literals; drop tautologies (x ∧ ¬x in one clause); remove duplicate clauses. All satisfiability-preserving. After this, every remaining 2-literal clause has literals over distinct variables (a repeated literal collapses to 1-literal; a complementary pair is dropped).
- Padding with shared fresh u, v: (ℓ) ↦ (ℓ∨u∨v)∧(ℓ∨u∨¬v)∧(ℓ∨¬u∨v)∧(ℓ∨¬u∨¬v) ≡ ℓ, because the u/v part (u∨v)∧(u∨¬v)∧(¬u∨v)∧(¬u∨¬v) is unsatisfiable; (ℓ₁∨ℓ₂) ↦ (ℓ₁∨ℓ₂∨u)∧(ℓ₁∨ℓ₂∨¬u) ≡ ℓ₁∨ℓ₂ by case-split on u. Sharing u, v across blocks is safe: each block is equivalent to its original clause for every (u,v) assignment.
- m = 0 (or all tautologies) → single clause (u∨v∨w), satisfiable, m′ = 1. Correct; guarantees the strict family's 1 ≤ m′.
- Strictness: every clause has exactly 3 literals over distinct variables (u, v fresh). Distinctness (Paper A argument verified): 1-literal blocks contain both u and v; 2-literal blocks contain u, not v; kept 3-literal clauses contain neither — so no cross-type collision. Within type, blocks differ in their original (deduplicated) literals; the 4 (resp. 2) clauses of a block differ in u/v polarity. Conv-live's shorter argument ("two padded blocks differ in their original literals; a padded clause contains a fresh variable and a kept clause does not") omits the 1-block vs 2-block cross-type case; the conclusion still holds by the v-membership argument. **C-4 (Minor).**
- Counts: Paper A n′ ∈ {n, n+1, n+2, n+3} (shared u, v; n+3 only for m = 0) is correct. Conv-live's uniform n′ = n+2 also works (unused u, v are harmless isolated variable blocks) but is cruder. m′ ≤ 4m ≤ 4cn ≤ c′n′ with c′ = 4c+1: 4cn ≤ (4c+1)(n+2) ✓; m = 0 case 1 ≤ c′n′ ✓.
- Polynomial time: one scan, ≤ 4 output clauses per input clause; input length Θ(n log n) for m ≤ cn, so poly(n) = poly(|ψ|) up to log factors. ✓
- Edge n = 0: m = 0 → ψ′ on 3 fresh variables, valid predictor instance; empty-clause case → NO. Handled implicitly; asymptotics unaffected.

A* is invoked only on strict instances (for c′ = 4c+1). The earlier false claim that A decides non-strict formulas directly via M_SAT's wider domain is correctly retracted in both texts. The Theorem 5.1 problem is the union over all finite c; A* is hypothesised for every c. This ∀c form is necessary (see §1.4).

### 1.2 Steps 1–4 and the soundness/completeness bridge

**Verdict: sound, conditional on (a) M_SAT all-size correctness, (b) Lemma 5.2 ERR-freedom, (c) D8 identity φ_SAT = φ* with δ_{M_SAT}.**

- Step 1 (encode): L = n′(k′+1) + 2 + m′(3k′+4), k′ = max(1, ⌈log₂ n′⌉). Matches S2 §2 and c_constant.py check (i): 174 instances, 0 mismatches. ✓
- Step 2 (ring): N = L+2, head START at ring cell 1, markers L/R, filler B[0], ACC-free, single head. Well-formed instance of the Theorem 5.1 problem. ✓
- Step 3 (horizon): T_N = N|Q||Γ|^N + N, |Q| = 59, |Γ| = 25, binary-encoded in Θ(N) bits (log₂ T_N = N·log₂25 + O(log N); numeric log₂T_N/N = 4.648 at n = 64, c = 3, limit log₂25 ≈ 4.644 ✓). Computing T_N in binary is poly(N) (repeated multiplication); implicit but standard.
- Step 4: one invocation of A*. ✓
- SAT → YES: ψ sat ⇒ ψ′ sat (Step 0) ⇒ M_SAT accepts at t_a ≤ N|Q||Γ|^N − 1 (correctness + Lemma 4.2) ⇒ ACC at cell 0 by t_a + 1 + min(p+1, N−p−1) ≤ t_a + 1 + N/2 < T_N (Lemma 4.1; (p+1)+(N−p−1) = N so min ≤ N/2; arithmetic −1+1+N/2 < +N ✓). ERR-freedom (Lemma 5.2) + D8 make the CA step follow δ throughout. ✓
- UNSAT → NO: M_SAT halts in REJ, never enters ACC state. Backward induction verified: a first ACC flag at time t > 0 would require, by centre-only case (3) on a valid neighbourhood (validity from Lemma 5.2), either a neighbouring ACC flag at t−1 (contradicting firstness) or the accepting state at the centre at t−1 (contradicting non-acceptance). Case (2) creates ERR, never ACC; t = 0 is ACC-free (D3). Hence ACC never reaches cell 0. ✓

Dependency note (**C-10, Moderate as a conditionality, not a conversion-logic flaw**): the bridge's second equivalence (M_SAT accepts ⇔ satisfiable, all sizes, with halting) rests on the S2 §7B transition-level hand proof (Lemmas M1–M4) — not Lean-checked, not specialist-audited. Machine-correctness verification is Agent B's scope; the conversion itself adds no further gap here.

### 1.3 Costing (i)–(iv)

**(i) poly(n) — verified.** Encoding writes O(L) cells; Step 0 poly; L = O(n log n) since m′ ≤ c′n′, k′ = O(log n). Timing samples (2.2 ms @ L = 8,302 etc.) are corroboration only; the proof is the linear-write argument. ✓

**(ii) 2^{o(N/log N)} — verified.** Instance bit-length is Θ(N): N cells over fixed Σ_SAT (|Σ| = 25·60·9 = 13,500, ≈13.7 bits/cell) plus Θ(N)-bit T. With |x| = Θ(N), o(N/log N) and o(|x|/log|x|) define the same exponent class. One invocation. ✓

**(iii) O(1) — verified.** A*'s Boolean is A's output. ✓

**(iv) N/log N = Θ(n), total 2^{o(n)} — verified in Paper A scoped form.** N = n′(k′+1) + 4 + m′(3k′+4), 1 ≤ m′ ≤ c′n′, n ≤ n′ ≤ n+3. Lower bound: variable blocks alone give N ≥ n′(k′+1) = Θ(n log n) even for m′ = 1. Upper: N ≤ n′(k′+1) + 4 + c′n′(3k′+4) = O(n log n). Hence N = Θ(n log n), log N = Θ(log n), N/log N = Θ(n). Exponent transfer: e(n)/n = [e/(N/log N)]·[(N/log N)/n] → 0·Θ(1) = 0, so 2^{o(N/log N)} = 2^{o(n)}; poly(n) = 2^{o(n)} absorbed. ✓

Residual: Paper A §5 (pre-Step-0 paragraph) still states "N/(n log₂ n) → 3c+1" unscoped. That limit holds only in the dense regime m/n → c (e.g. m = ⌊cn⌋); for m′ = 1 the ratio → 1. §5.1's costing now scopes it correctly ("attaining the upper limit … in the dense boundary case"). **C-3 (Minor):** §5's sentence should carry the same scoping; the Θ-conclusion it feeds is unaffected. Conv-live (iv) has the same unscoped limit (its numerics are dense-case m = cn, consistent with limits 4/7/10 at c = 1/2/3).

Prior-work numeric note (**C-9, Minor**): c_constant.py (iii) labels finite-grid maxima (n ≤ 20,000) as "K(c) = sup" (e.g. K(1) ≤ 3.2464), but (N/log₂N)/n → 1+3c from below, so the true sup is 1+3c (4 for c = 1), not the grid max. k3_bound.log corrects this for c = 3 (numeric max 8.12 to 2²³; analytic < 11; uniform K(3) = 11 valid). Paper A does not rely on K(c); no consequence.

### 1.4 ETH contradiction structure

**Why ∀c is necessary (both texts correct):** sparsification with parameter ε produces clause bound C(3,ε), which grows as ε shrinks. ETH gives an unknown threshold (s₃ > 0, or the little-o property). A predictor for one fixed c only serves ε with C(3,ε) ≤ c, i.e. ε bounded below; since s₃ is unknown, no fixed c guarantees ε < s₃. The ∀c predictor (union family) lets ε → 0. ✓

**Conv-live §4 — Major gap C-1.** Conv-live argues: for each ε > 0, total time 2^{(ε+o(1))v}; "ETH in the little-o form is equivalent to s₃ > 0"; choose ε < s₃, contradiction. The equivalence claim is false as stated. s₃ := inf{δ : 3-SAT ∈ O(2^{δv})} > 0 implies no 2^{o(v)} algorithm, but the converse fails a priori: a non-uniform sequence of algorithms with exponents δ_i → 0 need not yield a single 2^{o(v)} algorithm. Conv-live's argument therefore contradicts only the s₃-form of ETH, not D6's little-o form. (Its per-ε accounting 2^{εv}·2^{o(v)} = 2^{(ε+o(1))v} is itself correct for fixed ε, the o(1) depending on ε through c = C(3,ε).)

**Paper A dovetailing — closes C-1; verified.** For each k ≥ 1, B_k sparsifies with ε = 1/k (≤ 2^{v/k} formulas, m ≤ C(3,1/k)·v, time 2^{v/k}·poly_k(v)) and runs A on each: T_k(v) = 2^{(1/k + o_k(1))v}. The o_k(1) is legitimate: for fixed k, every subformula gives N = Θ_k(v log v) with N → ∞ uniformly in v (lower bound N ≥ v·log₂v from variable blocks), so A*'s 2^{o(N/log N)} becomes 2^{o_k(v)}. A single B_k contradicts only s₃ > 0 (take 1/k < s₃) — Paper A says so explicitly. The single machine D dovetails B_1…B_{K(v)}, K(v) = ⌊log₂ v⌋, round-robin. Overhead audit: each branch after t simulated steps occupies O(|ψ|+t) cells; sequential storage makes round t cost O(K(|ψ|+t)); T rounds cost O(K(|ψ|T + T²)). For fixed δ > 0 take k₀ = ⌈4/δ⌉+1, so 2/k₀ < δ/2. For v ≥ 2^{k₀}, B_{k₀} is among the branches, D halts within T ≤ T_{k₀}(v) rounds (all B_k decide 3-SAT and agree, so the first halting branch's verdict is correct), total time O(log v·(|ψ|·T_{k₀} + T_{k₀}²)) = 2^{(2/k₀+o(1))v} < 2^{δv} eventually (|ψ| = O(v³ log v) after deduplication; the T² term dominates with exponent 2/k₀). δ arbitrary ⇒ D runs in 2^{o(v)}, contradicting D6 directly. ✓ The squaring loss (1/k₀ → 2/k₀) is correctly absorbed by the choice of k₀.

Remaining dovetailing details (**C-2, Moderate, fillable**): (a) uniformity of the family {B_k} — D must generate/simulate B_k from k; this holds because sparsification is uniform in ε = 1/k and A (hence A*) is a single fixed machine, but Paper A should say so in one sentence, including that the tape count is fixed independent of k; (b) sparsification total time: the dissertation gives n^{O(k)} delay per output × ≤ 2^{εv} outputs = 2^{(ε+o_k(1))v} for fixed k — Paper A's "poly_k(v)·2^{v/k}" is equivalent but should cite the delay form; (c) B_k should pre-check the empty clause (and deduplicate) before sparsifying, since sparsification is stated for reduced formulas — Step 0 already handles empty clauses inside A, but a one-line pre-check removes any doubt about sparsifying a formula containing ∅. None of these affects the exponent.

### 1.5 Pass-1 fixes G1–G6 / C1–C3

The Document history (27 Nov 2026) lists the Pass-1 fixes without labelling each G/C individually; the mapping below reconstructs G1–G6 as the six proof/status fixes and C1–C3 as the three §7 attribution fixes. Each was located in papera-live.txt and checked for effect:

| Fix | Content | Present? | Closes gap? |
|---|---|---|---|
| G1 | §5.1 ETH contradiction via uniform dovetailing vs little-o ETH (D6), s₃ defined explicitly | Yes — §5.1 "ETH contradiction via Sparsification … and uniform dovetailing", s₃ := inf{δ > 0 : … O(2^{δv})} | **Yes** (modulo C-2 details). Repairs C-1. |
| G2 | Step 0 variable count n′ ∈ {n, n+1, n+2, n+3}, shared fresh variables | Yes — §5.1 Step 0 | **Yes.** Distinctness argument now explicit (§1.1). |
| G3 | Costing (iv) upper limit 3c′+1 scoped to dense case | Yes in §5.1 costing | **Yes in §5.1;** §5 retains unscoped limit (C-3, Minor). |
| G4 | Dangling (§5.1.1) pointer removed | No "(§5.1.1)" remains in body (only the history line mentions the fix) | **Yes.** |
| G5 | Lemma 5.2 stale incorporation line fixed | Lemma 5.2 now reads "conversion (incorporated in full into §5.1 above, 27 November 2026)" | **Yes.** (Its costing recap still cites "conversion draft §4" for the sparsification step; now superseded by §5.1's dovetailing — harmless pointer, ideally updated.) |
| G6 | §9 status rows for Thm 4.3 / Thm 5.1 fixed | §9 rows match §4.3/§5.1 conditional status (hand proofs, no Lean/audit/replication) | **Yes.** |
| C1 | Turing single-tape attribution | §7: Turing (1936–37) single-tape model underlying M*/M_SAT; A* multi-tape per D10 | **Yes, correct.** |
| C2 | CIP06 vs Cygan et al. + O(·) caveat | §7 credits CIP06 (2006), "restated by Cygan et al. (2012)", with dissertation O(·) caveat | **Yes** as attribution; constant itself resolved in §3 below (exact form still needs replacing). |
| C3 | Courcelle vs Bodlaender | §7: Courcelle (1990) MSO linear-time on bounded treewidth; Bodlaender (1996) linear-time tree-decomposition | **Yes, correct** (Courcelle needs a decomposition; Bodlaender computes one — the standard division). |

---

## 2. Gaps register (conversion)

| ID | Severity | Gap | Effect / fix |
|---|---|---|---|
| C-1 | Major (conv-live only) | Conv-live §4 asserts little-o ETH ⇔ s₃ > 0; contradicts only s₃-form | Closed in Paper A by dovetailing (G1). Conv-live must not be cited standalone against D6. |
| C-2 | Moderate | Dovetailing uniformity / delay citation / empty-clause pre-check unstated | One-paragraph addition; exponent unaffected. |
| C-3 | Minor | §5 unscoped limit N/(n log₂ n) → 3c+1 | Add "in the dense case m/n → c"; Θ stands. |
| C-4 | Minor | Conv-live Step 0 distinctness argument omits cross-type case | Paper A argument complete; conv-live conclusion true. |
| C-8 | Major (explicit bound) | Adopted exact c(3,ε) = (3/ε)⁹ unsourced; false at ε = 1 (sourced bound exceeds it ×1.71) | Replace with C_exp(ε) ≤ 2(3/ε)⁹ (§3). Asymptotic contradiction unaffected. |
| C-9 | Minor | c_constant.py finite-grid max mislabelled sup K(c) | k3_bound K(3) = 11 correct; Paper A unaffected. |
| C-10 | Moderate (conditionality) | Bridge rests on M_SAT correctness hand proof (unaudited) | Conversion logic sound; theorem stays conditional until audit/Lean/replication. |

---

## 3. The (3/ε)⁹ constant — resolution from primary sources

### 3.1 What the primary sources actually state

**[IPZ01]** (Impagliazzo–Paturi–Zane): sparsification exists with some finite C(k,ε); original bound roughly (8k²/ε)^{2^{k−1}}·2^{3k}-scale, doubly exponential in k (dissertation Ch. 5 intro; CIP06 §6).

**[CIP06]** (CCC 2006, author-hosted PDF read directly this session, SHA-256 `77d53411…`): §6: "Lemma 1 … gave f(k,ε), called the sparsification constant, as roughly (8k²/ε)^{2^{k−1}} … We will outline how this can be reduced to (k/ε)^{3k}." §6.3 (new analysis): β_c = O(α)^c, "we now choose α = O(k²/ε · lg(k/ε)). Our new bound on the sparsification constant is the sum of the θ_i, which is roughly β_k, which is ≤ (k/ε)^{3k} for ε sufficiently small." §6.4 Lemma 19 prints the density form s_k ≤ s_{k,(k/ε)^{3k}} + ε with no O(·). The §6 proof sketch, however, is explicitly asymptotic ("roughly", "within a constant factor of", "for ε sufficiently small", α = O(·)). Lemma 19 as printed therefore overstates exactness for arbitrary ε > 0; the dissertation is the full proof of the same material ("A sketch of this proof also appeared in [CIP06]", dissertation Ch. 5; acknowledgements: Ch. 5, 10 material appeared in CCC 2006).

**Calabro dissertation (2009), Theorem 5.15:** algorithm A_{k,ε} outputs φ₁…φ_s, s ≤ 2^{εn}, sol(φ) = ⋃ sol(φ_i), each disjunction of h literals occurs ≤ O(k/ε)^{3(k−h)} times; (a) each literal occurs ≤ O(k/ε)^{3k} times ("this is our new sparsification constant"); (b) |φ_i| ≤ O(k/ε)^{3k}·n. **Lemma 10.1:** ∀k, ε > 0 ∃f ≤ O(k/ε)^{3k}: s_k ≤ c_{k-SAT ∩ f-Freq-SAT} + ε. Ch. 5 intro: "We will bring this down to O(k/ε)^{3k}". The O(·) is in the author's own theorem statements. The proof (Lemma 5.14, eq. 5.4) gives the explicit chain: frequency ≤ 2 + 4α(32α)^{k−h−1} = O(k²/ε · lg(k/ε))^{k−h} ≤ O(k/ε)^{3(k−h)}, with "The last inequality is slightly loose to get a simpler expression."

**Secondary sources** print the tidied equality: Cygan et al. §3.1 "the best known bound is c(k,ε) = (k/ε)^{3k} [Calabro et al. 2006]"; Brand–Dell–Roth §2 identically. This is asymptotic shorthand for the O(·) bound, not a literal ∀ε inequality.

**Conclusion:** what is sourced is c(k,ε) ≤ O((k/ε)^{3k}) — i.e. ∃C₀ with c(k,ε) ≤ C₀·(k/ε)^{3k} — plus the explicit proof chain below. (3/ε)⁹ is the k = 3 specialisation of the shape (k/ε)^{3k} (exponent 9 = 3k); its base k/ε absorbs α = Θ(k²/ε · lg(k/ε)) via the loose step (k²/ε·lg)^{k} ≤ (k/ε)^{3k}. The suppressed factor is exactly the O(·) constant C₀ (CIP06's "roughly / sufficiently small" is the same suppression in sketch form).

### 3.2 Explicit derivation for k = 3 (no O(·) survives)

From the dissertation proof (§5.4, Lemma 5.6, Theorem 5.21):

1. Parameters (k ≥ 3, ε ∈ (0,1]): α = (2(k−1)²/ε)·lg(32(k−1)²/ε). For k = 3: **α₃(ε) = (8/ε)·lg(128/ε)**.
2. β₁ = 2, β_c = Σ_{h=1}^{c−1} 4α·β_{c−h}·β_h (c ≥ 2); θ₀ = 2, θ_c = αβ_c (c ≥ 1). For k = 3 only θ₀, θ₁, θ₂ are needed: β₂ = 4α·β₁·β₁ = 16α, so **θ₀ = 2, θ₁ = 2α, θ₂ = 16α²**. (Theorem 5.21's β_c ≤ 4(32α)^{c−1} is looser; the exact recurrence is used here.)
3. Density (Lemma 5.6(2)): a c-sparsified formula has |ψ_c| < θ_{c−1}·2n/c. Hence for k = 3, every sparsified output φ_i on n variables satisfies
   m(φ_i) < 4n + 2α₃n + (32/3)α₃²n.
4. **Resolved explicit bound:** for ε ∈ (0,1],
   **C(3,ε) ≤ C_exp(ε) := 4 + 2α₃(ε) + (32/3)·α₃(ε)²,  α₃(ε) = (8/ε)·lg(128/ε).**
   (For ε > 1 use the ε = 1 bound; sparsification is only needed for ε = 1/k ≤ 1.) Frequency form: each literal occurs ≤ 2 + 2α₃ + 16α₃² times (sum of θ₀+θ₁+θ₂, Lemma 5.6(1) via (5.4)).
5. **C₀ form:** α₃(ε) ≤ 56/ε² on (0,1], since lg(128/ε) = 7 + lg(1/ε) ≤ 7/ε (as lg x ≤ x). Then C_exp ≤ 4 + 112/ε² + (32/3)·56²/ε⁴ = 4 + 112/ε² + 33,450.7/ε⁴ ≤ 33,566.7/ε⁹ < 39,366/ε⁹ = 2·(3/ε)⁹ (using ε ≤ 1). Hence
   **C(3,ε) ≤ 2·(3/ε)⁹ for all ε ∈ (0,1], with named constant C₀ = 2.**
   Numerically C_exp/(3/ε)⁹ peaks at ≈1.706 (ε = 1) and drops below 1 for ε < 0.923 (bisection on the closed forms); the analytic C₀ = 2 covers the whole interval without case-splitting. The adopted exact (3/ε)⁹ (C₀ = 1) is therefore **false as a ∀ε bound** (at ε = 1: C_exp = 33,566.7 > 19,683 = 3⁹) and must not be used for explicit finite-n claims.

### 3.3 Resolved explicit N bound and effect on the contradiction

With sparsified m ≤ C_exp(ε)·v (or the looser 2(3/ε)⁹·v), Step 0 gives c′ = 4C+1, n′ ≤ v+3, and

N ≤ n′(k′+1) + 4 + c′n′(3k′+4) ≤ (v+3)(log₂(v+3)+2) + 4 + (4C_exp(ε)+1)(v+3)(3log₂(v+3)+7),

so N/log₂N ≤ (3c′+1+o(1))·v with c′ = 4C_exp(ε)+1 fully explicit. Every constant is now sourced: 59/25 (S2), the encoding coefficients (S2 §2, verified), C_exp (dissertation proof above). **No unsourced constant survives.**

The asymptotic contradiction is unaffected: it needs only that C(3,ε) is finite for each ε (so c′ is a fixed finite constant for fixed k in B_k, and ε = 1/k → 0 through the dovetailing). Replacing (3/ε)⁹ by C_exp(ε) or 2(3/ε)⁹ changes only finite-n constants in N, never the exponent (1/k + o_k(1)). Paper A's 26 Nov decision to "keep the exact working value (3/ε)⁹ with the O(·) caveat" should be superseded by the C_exp / C₀ = 2 form above wherever an explicit bound is stated; the caveat-only form is not a usable explicit bound.

---

## 4. Timing: Lemma 4.1 and Lemma 4.2

### 4.1 Lemma 4.1 (simulation + ACC timing)

**Verdict: timing formula verified; lemma correctly stated as conditional on the well-formedness/boundary-safety invariant.**

- Formula: first ACC at cell 0 at t_a + 1 + min(p+1, N−p−1), p = accepting head's tape position (ring cell p+1). Derivation checked: ACC flag created at the head cell at t_a+1 (centre-only case (3) on a valid neighbourhood); on valid neighbourhoods ACC is sticky and spreads one cell per step in both directions (radius-1 light cone gives the matching lower bound); ring distance from cell p+1 to cell 0 is min(p+1, N−p−1). ✓ The earlier ring-coordinate form t_a+1+min(p,N−p) is the same formula under p_ring = p+1; the naive tape-coordinate substitution is refuted (0/86), correctly recorded.
- Re-run in this session: `lemma41_d4.py` reproduces its log exactly — D4 CA check 119 instances, outcomes {ACC_OK: 95, NO_ACC: 24}, failures 0; extreme-position cases ACC_OK. The script's boundary tape symbol None vs S2's filler B[0] is immaterial (δ never reads boundary cells on these trajectories; V1–V4 do not inspect neighbour tape symbols). The recheck inherits the D8 identity (package rule = §3 rule); D8 itself is outside Agent C's scope.
- For M_SAT acceptance is at tape position L−1 (the $ cell), giving uniform arrival t_a+3 (min(N−2, 2) = 2) ✓ consistent with the 86/86 record. For M* acceptance is at h = 0 (BTAT, f = 1), arrival t_a+2.
- Conditionality is honest and necessary: one CA step equals one machine step only while neighbourhoods stay valid, which requires the machine never to move the head onto a boundary cell and never to read an undefined pair. For M_SAT this is Lemma 5.2 (proved hand proof on encoded tapes). For M* it is the φ_M ERR-freedom positional hand proof (§4.3/S1 §7) — supplied as hand proof, not machine-checked or specialist-audited. Lemma 4.1 must continue to be cited with that conditionality for φ_M.

### 4.2 Lemma 4.2 (configuration bound / horizon)

**Verdict: statement true; proof missing from Paper A text (C-5, Minor). Proof supplied here.**

Paper A §4.1 prints only the statement; §9 calls it "Hand proof in this draft". The proof is standard and short: on a trajectory before first ACC, flags are all OK (ACC-free start; ERR excluded by the applicable ERR-freedom lemma), markers are fixed (L, INT,…, R), so a configuration is determined by head position (≤ N choices), head state (|Q|), and tape contents (|Γ|^L ≤ |Γ|^N): at most N|Q||Γ|^N configurations. A deterministic accepting run visits distinct configurations c₀…c_{t_a} (a repeat before acceptance would cycle forever without accepting), so t_a + 1 ≤ N|Q||Γ|^N, i.e. t_a ≤ N|Q||Γ|^N − 1. ACC then reaches cell 0 within a further 1 + N/2 steps < N, giving horizon T_N = N|Q||Γ|^N + N. ∎ Termination itself (that the machine halts) comes from the machines' correctness proofs, not from Lemma 4.2; the lemma bounds the length of an accepting run given that it accepts. The two counts N|Q||Γ|^N (Lemma 4.2, well-formed/ACC-free configurations) and |Σ|^N (membership counter, all configurations) are correctly distinguished in §4.2.

Machine-bound cross-check: M* runs in O(2ⁿm²n²) (S1 §7: 2ⁿ leaves × O(m²n²) leaf evaluation; L = (m+1)(n+1)). The Lemma 4.2 horizon for M* is N·43·44^N + N with N = L+2 — exponentially larger (e.g. n = m = 100: log₂ runtime bound ≈ 127 vs log₂ horizon ≈ 55,721). Horizon sufficiency has wide margin; no tension between the machine bound and Lemma 4.2. M_SAT similarly enumerates 2ⁿ assignments with poly(n) work each, far below N·59·25^N. ✓

---

## 5. Theorem 4.3 chain (PSPACE-completeness)

### 5.1 Membership — sound, unconditional

Simulate Φ_N with two O(N)-cell buffers and a binary counter truncated at |Σ|^N (N·log₂|Σ| = O(N) work bits; T compared from the read-only input tape). If ACC at cell 0 has not appeared within |Σ|^N steps, a global configuration repeats and the deterministic trajectory cycles, so it never appears; simulate min(T, |Σ|^N) steps. Work space O(N) ⊆ poly(|x|). This holds for CA-PRED_φ for any fixed φ on all inputs (the problem is not a promise problem, §2). ✓ (Off-by-one in the truncation point is immaterial.)

### 5.2 Hardness — sound modulo M* hand proofs and gap C-6

Chain as written: TQBF → (M* in space L, c = 1, c₀ = 0 in encoded length |ψ| = L) → initial ring N = L+2 in linear time (S1 §2, timed linear) → horizon N|Q||Γ|^N + N (|Q| = 43, |Γ| = 44) → ACC at cell 0 ⇔ M* accepts ⇔ QBF true (Lemmas 4.1/4.2 + φ_M ERR-freedom). Polynomial-time many-one reduction. ✓ in structure.

- **Stockmeyer–Meyer correctly invoked.** Stockmeyer & Meyer (1973), "Word problems requiring exponential time (Preliminary Report)", STOC 1–9, DOI 10.1145/800125.804029, is the standard citation for TQBF PSPACE-completeness (membership by recursive evaluation; hardness by Savitch-style reachability encoding). Paper A uses the hardness direction (TQBF hard ⇒ CA-PRED hard); CA-PRED membership is proved directly (§5.1 above), so both directions of PSPACE-completeness are present and correctly sourced. Reference entry verified (title, venue, pages, DOI).
- **C-6 (Moderate): S1-form TQBF completeness + edge cases.** M* decides QBFs in S1 form only: prenex prefix, matrix a conjunction of clauses, each clause a set of literals with each variable at most once per clause (column entry 0/P/N), n ≥ 1, m ≥ 1. S1 §5 explicitly excludes m = 0 and n = 0 (encode() produces no $ terminator / no variable cells; run() walks off the tape — the recorded m = 0 defect), and a tautological clause (x∨¬x) has no S1 row. Paper A §4.2's reduction ("reduce TQBF by choosing N…") does not address conversion from general TQBF to S1 form or these cases; S1 §2's claim that any standard notation converts in linear time covers only already-CNF matrices. The gap is fillable by standard facts, which should be stated: (i) TQBF with CNF matrix is PSPACE-complete — via Tseitin: matrix φ(x) ↔ ∃y·ψ(x,y) with ψ CNF, and Qx·φ(x) ↔ Qx∃y·ψ(x,y) with the new existential block appended at the end of the prefix (evaluated after all x are assigned), polynomial blowup; (ii) per-clause literal deduplication and dropping tautological clauses preserve truth under any prefix; (iii) m = 0 (empty conjunction, true) and n = 0 (constant matrix) map to fixed accepting/rejecting CA instances (e.g. the ring encoding ∃x₀(x₀) for true). With (i)–(iii) the restricted problem (n ≥ 1, m ≥ 1, S1 rows) is PSPACE-hard and M*'s domain suffices.
- **C-7 (Minor):** Theorem 4.3's "space at most cn + c₀" leaves n undefined in the statement; S1 §4 fixes n := |ψ| = L (no such constants exist for the variable-count reading). The statement should define n. N = max(3, cn+c₀+2) vs N = L+2 coincide on the domain (L ≥ 4 for n,m ≥ 1).
- Conditionality (honest in Paper A): hardness rests on M* all-size correctness + halting (S1 §7 hand proof: leaf-evaluation lemma + quantifier-tree induction, O(2ⁿm²n²)) and φ_M ERR-freedom (mark-presence half proved at control-graph level + 17-case positional hand proof). Neither is Lean-checked or specialist-audited; independent replication outstanding. Theorem 4.3 is therefore conditional as stated.

---

## 6. Final statements as they can honestly stand

**Theorem 5.1 (ETH-conditional, hand proof — conditional).** Fix φ_SAT = φ* (§3, six V3 triples, per-cell V4, centre-only ACC creation) instantiated with δ_{M_SAT} (59 states, 25 symbols). Let the Theorem 5.1 problem be: given a ring configuration of N = L+2 cells encoding a strict sparse 3-CNF formula ψ′ (exactly 3 literals per clause over distinct variables, distinct clauses, 1 ≤ m′ ≤ c′n′ for some finite constant c′ — the family is the union over all c′), tape on cells 1..L, markers L/R, one head at cell 1, ACC-free at t = 0, together with a binary-encoded horizon T, decide whether ACC reaches cell 0 at some t ≤ T. **Assuming ETH in the little-o form (no deterministic algorithm decides 3-SAT on v variables in time 2^{o(v)}), no standard deterministic multi-tape Turing machine decides this problem in time 2^{o(N/log N)}.** Proof: the §5.1 conversion (Step 0 padding/deduplication; one predictor invocation at horizon T_N = N·59·25^N + N; costing poly(n) + 2^{o(N/log N)} + O(1) = 2^{o(n)} since N = Θ(n log n)) composed with sparsification at ε = 1/k with explicit constant C(3,ε) ≤ C_exp(ε) = 4 + 2α₃ + (32/3)α₃² ≤ 2(3/ε)⁹, α₃ = (8/ε)lg(128/ε), and uniform dovetailing over k. **Status:** hand proof; conditional on M_SAT all-size correctness (S2 §7B), Lemma 5.2, D8 identity, specialist complexity audit, Lean 4 formalisation, and independent replication. The 2^{o(N)} bound is not claimed. Must not be quoted as proved.

**Theorem 4.3 (PSPACE-completeness — conditional).** Let M* be the exhibited 43-state, 44-symbol machine (Supplementary Table S1) deciding S1-form TQBF (n ≥ 1, m ≥ 1) in space exactly L = n+1+m(n+1), and φ_M its §3 radius-one rule. **Then CA-PRED_{φ_M} is PSPACE-complete:** membership by O(N)-space simulation with a |Σ|^N-truncated counter (unconditional); hardness by polynomial-time reduction from TQBF (PSPACE-complete, Stockmeyer–Meyer 1973; CNF-matrix form via end-∃ Tseitin, with m = 0 / n = 0 / tautology cases mapped to fixed instances) through M* at horizon N·43·44^N + N. **Status:** conditional on M* all-size correctness/halting and φ_M ERR-freedom (hand proofs, S1 §7; mark-presence half proved at control-graph level), pending Lean 4 formalisation, specialist audit, and independent replication.

---

## 7. Primary-source URLs

- Calabro dissertation (2009): https://cseweb.ucsd.edu//~ccalabro/thesis.pdf (Thm 5.15 p. 46; Lemma 5.14/(5.4) p. 46; α choice p. 45; Lemma 10.1 Ch. 10; Ch. 5 intro p. 38)
- [CIP06] author-hosted PDF: https://cseweb.ucsd.edu/~ccalabro/cip.pdf (§6, §6.3, Lemma 19; SHA-256 77d53411b4b3c8f5f512cfa54fa904cdbbb8fe3e7f5cd07a475adab643eff8b9)
- Cygan et al. §3.1 (secondary restatement): https://pure.royalholloway.ac.uk/ws/portalfiles/portal/26656184/seth_almost_certainly_final.pdf
- Brand–Dell–Roth §2 (secondary restatement): https://ora.ox.ac.uk/objects/uuid:24873dca-8cae-41f1-9d7e-6332846f86b8/files/mf47d232ccab1b71e7a88c2abf745cafc
- Stockmeyer–Meyer attribution checks: https://algorithm.tamnd.com/qsat/ ; https://basics.sjtu.edu.cn/~yuxi/teaching/complexity/slides/2.Space-Complexity.pdf
- ETH s₃ vs little-o distinction: https://en.wikipedia.org/wiki/Exponential_time_hypothesis (definition section; s₃ = 0 without a single 2^{o(n)} algorithm is consistent a priori — the reason dovetailing is needed)

*Verification method note:* dissertation and [CIP06] PDFs were downloaded and read directly in this session (text extraction plus rendered-page inspection for the mathematical statements, since the [CIP06] PDF's math glyphs do not extract as text). lemma41_d4.py was re-run; output identical to the filed log. Constant arithmetic (C_exp, C₀ = 2, crossover ε ≈ 0.923, N-ratio checks) was recomputed from the closed forms.

# WS-E corrections log — every Gemini draft error found, and the fix shipped

Draft: `cycle22-work/shared-doc-verdict-livefix.txt` lines 2088–2333.
Shipped: `model/learn_guide.py`. Evidence detail in `verification-report.md`.

## A. Rendering / format errors

1. **LaTeX `$…$` throughout** (e.g. `$a^{p-1} \equiv 1 \pmod p$`, `$\sqrt2$` forms,
   `$x_{n_k}$`). The app renders Unicode maths with no MathJax; dollars would show
   literally. **Fix:** all maths rewritten in model Unicode forms (a^(p−1), xⁿ, ₖ…).
2. **Hardcoded counts** ("0 of 26", implied 26-theorem framing). **Fix:** all counts via
   `stats` (theorem_count / l4_absent / lab_count / established_count).

## B. Part 1 factual errors

3. **"Every glowing cyan theorem"** unconditional. Cyan = Established gate only; amber
   Under-challenge exists. **Fix:** gate-phrased, stats-filled.
4. **"We do not host conjectures"** absolute. **Fix:** "Nothing unproved is counted as
   Established" (Lab separation stated).
5. **Concept labels** shortened/incomplete ("Prime numbers", "Inner products", missing
   Right angle & area). **Fix:** all 7 exact labels.
6. **Pin-a-Path description** ("concepts top, lemmas middle, theorem bottom";
   "isolate"). **Fix:** longest-path layers over prerequisite cone per `pinPathLayout`;
   panel behaviour (Path to …, clickable, Close path) described.
7. **Structured Proof tab** claimed to include alternative routes. **Fix:** tab =
   Journey levels only; alternatives + Cycle 23 comparator on full page. Also fixed
   implied "main proof = Level 2" (√2: main parity proof is Level 1; Level 2 is the
   valuation route).
8. **Level names** paraphrased ("high-school / early undergrad", "formal/research
   specification"). **Fix:** exact LEVEL_NAMES (Intuition / Informal proof / Rigorous
   proof / Formal statement / Lean code).
9. **Formal tab** "Copy Lean button" + missing Lean Centre/boundary/companions.
   **Fix:** exact button/link labels from `formalHTML`.
10. **L1** "two independent published or academic sources". **Fix:** ≥2 distinct source
    parties; peer-reviewed = sub-badge.
11. **L3** "standard axioms only" vague. **Fix:** subset of {propext, Classical.choice,
    Quot.sound}; zero-axiom cases named (Cantor, Well-Ordering).
12. **L5** "thousands of concrete instances using exact arithmetic". **Fix:** stated
    finite ranges, exhaustive where finite; labelled floating-point exceptions;
    Cantor renormalisation explained.
13. **Filter names** generic. **Fix:** exact controls/options enumerated.
14. **Keyboard** "Enter to inspect or expand" loose. **Fix:** mirror-list semantics +
    Cycle 23 double-Escape (knockout exit first).
15. **Missing Cycle 23 features:** knockout simulator, route comparator, Collapse
    all/Expand all. **Fix:** added (flagged for coordinator if wiring changes).

## C. Glossary occurrence errors (example not in cited theorem)

16. ∃! → Division (symbol absent everywhere). Demoted to general.
17. ∄ → √2 (absent). Demoted.
18. ∴ → "√2 proof steps" (absent; steps end ∎). Demoted.
19. ∵ (absent). Demoted.
20. ∏ p_i → FTA (∏ absent in FTA; present in Euler). Re-cited; List.prod entry added.
21. H_n → ∞ → Harmonic (absent). Replaced with real "grow without bound (H_{2^k} ≥ 1 + k/2)".
22. x_{n_k} → c → BW (absent). Replaced with Tendsto (x ∘ φ) form.
23. n = ⌊x⌋ + 1 "L5 check" (⌊ absent; code writes floor(x)+1). Demoted; ⌈ split out as model.
24. Wilson Lean form "(n-1)! ≡ -1" (formal is ZMod equality). Both forms now quoted correctly.
25. p ∣ a ∨ p ∣ b (wrong variables). → p ∣ m ∨ p ∣ n.
26. ∀ x : ℝ… (missing parens). → ∀ (x : ℝ), ∃ n : ℕ, x < n.
27. ∀ s : Set ℝ (missing implicit braces). → ∀ {s : Set ℝ}, …
28. 0 ≤ r < n → Division (string absent). → definitions form 0 ≤ r < |b|.
29. ∑_{i=0}^{n-1} r^i (absent; x + Finset.range in model). Replaced.
30. ∩/⋂ conflated at BW. Split: ∩ → IVT (ℚ ∩ [1, 2]); ⋂ → BW (⋂Iₖ).
31. ∪ implied present (absent). Demoted; ⋃ kept.
32. ∠ △ ⊥ ∥ → geometry theorems (absent in learner text). Demoted with real forms named.
33. ℂ "noted alongside ℝ" (absent everywhere). Demoted; 𝕜 added.
34. ↦ "across Analysis" (actually CRT). Re-cited as model.
35. |⟨x, y⟩| ≤ ‖x‖ · ‖y‖ spacing/vars. → |⟨u, v⟩| ≤ ‖u‖·‖v‖.
36. ¬Function.Surjective spacing. → ¬ Function.Surjective f.
37. □/Q.E.D. "closes every proof" (absent). Demoted; ∎ cited.
38. m = n·q + r presented as Division formal (formal uses n * q). Kept dot form only
    where model uses it (Bézout a·x + b·y); ∧ example uses exact formal string.
39. a^{p-1} caret-brace LaTeX. → a^(p−1) model form.

## D. Glossary meaning / completeness errors

40. ⊂ convention note incomplete. **Fix:** ISO-proper vs textbook-⊆ ambiguity stated;
    MATHNET ⊆/⊊ discipline.
41. ≡ senses listed without the "(mod n) tag" rule or Lean [MOD n]/ZMod bridge. **Fix:** added.
42. sup/inf/max/min lumped; max/min model examples missing. **Fix:** split entries
    (sup, IsLUB, inf-general, max/min with min(b, c + δ)); sup≠max taught.
43. Intervals: only [a,b]/(a,b) sketched; no Set.Icc/Ioo, no half-open. **Fix:** full entry pair.
44. φ single-use (totient only). **Fix:** warns φ is also BW index map. Same treatment:
    → (3 uses), ⟨⟩ (inner product vs pair), ′ (x′ vs f′), |x| (distance vs size).
45. ≃+* left unexplained inside ZMod example. **Fix:** dedicated ring-isomorphism entry.
46. Missing symbols added: ≢ ⊄ ∫ Σ ⇒ ≃+* ≅ [MOD n] P(A) f''S closure 𝒟 𝕜 binders
    := => List.prod Fintype.card Nat.find Surjective Tendsto/nhds BddAbove ContinuousOn
    StrictMono Summable Irrational dist (n choose k) ± ° θ γ α/β discipline
    sub/superscripts … ✓ ½ {x|P(x)} deriv IsMaxOn 𝓝 (Cycle 23).
47. Floor/ceiling lumped under floor example. **Fix:** split (⌈ε⁻¹⌉ is the model hit).
48. "Closes every structured proof" for ∎ overstated scope (journey levels too).
    **Fix:** "closes structured proof steps and journey levels".

## E. Part 2/3 content errors

49. Definition example paraphrased with $p>1$ LaTeX. **Fix:** model definition quoted.
50. Lemma example correct but unanchored. **Fix:** FTA prerequisite link stated (MN-DEP chain).
51. Corollary had no MATHNET example. **Fix:** Archimedean −m < y < n (Zakon Corollary 1).
52. Conjecture "billions of examples" hyperbole. **Fix:** "supported by examples or computation".
53. Fermat anatomy: LaTeX quote; [Fact p.Prime]/ZMod p meaning unexplained.
    **Fix:** model informal + formal quoted; instance/ZMod gloss; counterchecks recomputed.
54. Technique 1 geom-sum "multiply S by r" (model: x). **Fix:** x, with x ≠ 1 justification.
55. Technique 2 primes as contradiction (main = construction). **Fix:** variant labelled.
56. Technique 6 FTA as extremal main proof (main = Gauss cancellation). **Fix:** precise
    L1/L2 extremal attribution.
57. Walkthrough: lowest-terms justification "any common factor can be cancelled until
    gcd=1" asserts termination without reason; model correspondence unstated.
    **Fix:** termination via decreasing denominator (Well-Ordering), labelled as
    expansion; MN-PRF-000005 p/q ↔ a/b correspondence stated; parity lemma proved.
58. Mistake 2 generic circularity. **Fix:** anchored to MN-PRF-000039's own warning.
59. Exercises: all answers were correct; shipped with fuller justifications
    (Ex.4 minimality 3,5,7 prime; Ex.2 bound role). n²+n+41 claim verified for all
    n=0..39 computationally before retaining.

## F. Items verified correct (kept)

Ask four examples (Node PASS); L6 5+5; L4-absent honesty + "human checked" negation;
Guided Path names + motivating-link label; View-in-Lean labels; Lab 39 + banner
(count now stats-driven); K ⊊ M; M = ⋃_{L∈X} L; {x ∈ ℚ : x² ≤ 2}; √2 ≈ 1.414;
ZMod CRT form; f : α → Set α; 1/n < ε; φ(10)=4; Cantor zero axioms; all five
exercise answers; Fermat hypothesis-failure logic (p=15, a=2p).

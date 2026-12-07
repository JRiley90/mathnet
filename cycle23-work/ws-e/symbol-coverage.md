# MATHNET Cycle 23 — Learn symbol-coverage analysis (WS-E)

**Scope (stated exactly):** non-ASCII characters extracted from model-JSON learner text only —
theorems (`informal_statement`, `formal_statement`, `plain`, `definitions`), proofs
(`proof`, `mistakes`), journey `levels` (objectives, steps title/body/why, misconceptions,
provenance), `guided_paths` (title, lede, steps notes, closing), and `concepts`
(label, sub, definition). HTML tags stripped, entities decoded. 1,661 fragments, 100 distinct
non-ASCII characters. Formal-tab Lean source (`formal_proofs.lean_source`) is analysed
separately below; computational-check summaries are out of this scope (see note).

**Result:** every non-ASCII character in scope is either a glossary key (or listed in an
entry's `also_covers`) in `model/learn_guide.py`, or allowlisted punctuation with rationale.
Zero uncovered. Reproduce with `cycle23-work/ws-e/test_learn_guide.py` (coverage section)
against `learn_guide.glossary_keys()` + `learn_guide.COVERAGE_ALLOWLIST`.

## Coverage table (primary scope)

| Symbol | Codepoint | Count | Example theorem | Covered by |
|---|---|---:|---|---|
| — | U+2014 EM DASH | 443 | MN-THM-000001 | allowlist: em dash (prose punctuation) |
| − | U+2212 MINUS SIGN | 426 | MN-THM-000005 | `−` (Minus / negative) |
| ² | U+00B2 SUPERSCRIPT TWO | 208 | MN-THM-000002 | `^` (Powers (exponents)) |
| → | U+2192 RIGHTWARDS ARROW | 159 | MN-THM-000001 | `→` (Implication arrow (also function arrow)) |
| × | U+00D7 MULTIPLICATION SIGN | 150 | MN-THM-000001 | `×` (Multiplication) |
| ∈ | U+2208 ELEMENT OF | 138 | MN-THM-000003 | `∈` (Set membership) |
| ≡ | U+2261 IDENTICAL TO | 131 | MN-THM-000008 | `≡` (Congruence (triple bar)) |
| ‖ | U+2016 DOUBLE VERTICAL LINE | 124 | MN-THM-000021 | `‖` (Norm (length)) |
| √ | U+221A SQUARE ROOT | 123 | MN-THM-000002 | `√` (Square root) |
| ≤ | U+2264 LESS-THAN OR EQUAL TO | 98 | MN-THM-000005 | `≤` (Less than or equal to) |
| · | U+00B7 MIDDLE DOT | 97 | MN-THM-000001 | `·` (Multiplication dot) |
| … | U+2026 HORIZONTAL ELLIPSIS | 87 | MN-THM-000001 | `…` (Ellipsis (and so on)) |
| ⁿ | U+207F SUPERSCRIPT LATIN SMALL LETTER N | 84 | MN-THM-000010 | `^` (Powers (exponents)) |
| ₙ | U+2099 LATIN SUBSCRIPT SMALL LETTER N | 74 | MN-THM-000001 | `ₙ` (Subscripts (labels)) |
| ∎ | U+220E END OF PROOF | 73 | MN-THM-000001 | `∎` (End-of-proof mark) |
| ≥ | U+2265 GREATER-THAN OR EQUAL TO | 68 | MN-THM-000005 | `≥` (Greater than or equal to) |
| ₁ | U+2081 SUBSCRIPT ONE | 63 | MN-THM-000001 | `ₙ` (Subscripts (labels)) |
| ℝ | U+211D DOUBLE-STRUCK CAPITAL R | 61 | MN-THM-000009 | `ℝ` (Real numbers) |
| ∣ | U+2223 DIVIDES | 58 | MN-THM-000002 | `∣` (Divides) |
| ₀ | U+2080 SUBSCRIPT ZERO | 55 | MN-THM-000012 | `ₙ` (Subscripts (labels)) |
| ₖ | U+2096 LATIN SUBSCRIPT SMALL LETTER K | 53 | MN-THM-000012 | `ₙ` (Subscripts (labels)) |
| ℚ | U+211A DOUBLE-STRUCK CAPITAL Q | 49 | MN-THM-000002 | `ℚ` (Rational numbers) |
| φ | U+03C6 GREEK SMALL LETTER PHI | 47 | MN-THM-000019 | `φ` (Euler's totient (and φ as an index map)) |
| ℕ | U+2115 DOUBLE-STRUCK CAPITAL N | 46 | MN-THM-000001 | `ℕ` (Natural numbers) |
| ₂ | U+2082 SUBSCRIPT TWO | 43 | MN-THM-000001 | `ₙ` (Subscripts (labels)) |
| ° | U+00B0 DEGREE SIGN | 39 | MN-THM-000009 | `°` (Degrees) |
| ≠ | U+2260 NOT EQUAL TO | 35 | MN-THM-000002 | `≠` (Inequality (not equal)) |
| é | U+00E9 LATIN SMALL LETTER E WITH ACUTE | 34 | MN-THM-000005 | allowlist: accented letter in names (Bézout) |
| ∀ | U+2200 FOR ALL | 31 | MN-THM-000005 | `∀` (Universal quantifier) |
| ᵢ | U+1D62 LATIN SUBSCRIPT SMALL LETTER I | 30 | MN-THM-000014 | `ₙ` (Subscripts (labels)) |
| ⟨ | U+27E8 MATHEMATICAL LEFT ANGLE BRACKET | 29 | MN-THM-000021 | `⟨` (Inner product (and Lean pairs)) |
| ⟩ | U+27E9 MATHEMATICAL RIGHT ANGLE BRACKET | 29 | MN-THM-000021 | `⟨` (Inner product (and Lean pairs)) |
| ∉ | U+2209 NOT AN ELEMENT OF | 28 | MN-THM-000002 | `∉` (Non-membership) |
| ℤ | U+2124 DOUBLE-STRUCK CAPITAL Z | 26 | MN-THM-000002 | `ℤ` (Integers) |
| ⁻ | U+207B SUPERSCRIPT MINUS | 24 | MN-THM-000010 | `^` (Powers (exponents)) |
| ᵏ | U+1D4F MODIFIER LETTER SMALL K | 24 | MN-THM-000012 | `^` (Powers (exponents)) |
| ± | U+00B1 PLUS-MINUS SIGN | 23 | MN-THM-000005 | `±` (Plus-or-minus) |
| – | U+2013 EN DASH | 22 | MN-THM-000006 | allowlist: en dash (ranges and names, e.g. Bolzano–Weierstrass) |
| ¹ | U+00B9 SUPERSCRIPT ONE | 21 | MN-THM-000010 | `^` (Powers (exponents)) |
| ⊆ | U+2286 SUBSET OF OR EQUAL TO | 20 | MN-THM-000013 | `⊆` (Subset) |
| ′ | U+2032 PRIME | 20 | MN-THM-000018 | `′` (Prime mark (another value; derivative)) |
| Σ | U+03A3 GREEK CAPITAL LETTER SIGMA | 16 | MN-THM-000012 | `Σ` (Summation (prose form)) |
| ⱼ | U+2C7C LATIN SUBSCRIPT SMALL LETTER J | 14 | MN-THM-000005 | `ₙ` (Subscripts (labels)) |
| α | U+03B1 GREEK SMALL LETTER ALPHA | 14 | MN-THM-000011 | `α` (Alpha — a variable type (or a real endpoint)) |
| ∃ | U+2203 THERE EXISTS | 13 | MN-THM-000011 | `∃` (Existential quantifier) |
| ε | U+03B5 GREEK SMALL LETTER EPSILON | 13 | MN-THM-000016 | `ε` (Epsilon — a small tolerance) |
| ∏ | U+220F N-ARY PRODUCT | 13 | MN-THM-000019 | `∏` (Product) |
| δ | U+03B4 GREEK SMALL LETTER DELTA | 12 | MN-THM-000016 | `δ` (Delta — an input tolerance) |
| ₃ | U+2083 SUBSCRIPT THREE | 11 | MN-THM-000004 | `ₙ` (Subscripts (labels)) |
| ⟹ | U+27F9 LONG RIGHTWARDS DOUBLE ARROW | 10 | MN-THM-000002 | `⟹` (Implication (long prose form)) |
| “ | U+201C LEFT DOUBLE QUOTATION MARK | 10 | MN-THM-000003 | allowlist: opening quotation mark (prose punctuation) |
| ” | U+201D RIGHT DOUBLE QUOTATION MARK | 10 | MN-THM-000003 | allowlist: closing quotation mark (prose punctuation) |
| ⋯ | U+22EF MIDLINE HORIZONTAL ELLIPSIS | 10 | MN-THM-000018 | `…` (Ellipsis (and so on)) |
| ⁴ | U+2074 SUPERSCRIPT FOUR | 9 | MN-THM-000010 | `^` (Powers (exponents)) |
| ∑ | U+2211 N-ARY SUMMATION | 8 | MN-THM-000003 | `∑` (Summation (Lean form)) |
| ³ | U+00B3 SUPERSCRIPT THREE | 8 | MN-THM-000010 | `^` (Powers (exponents)) |
| ⁰ | U+2070 SUPERSCRIPT ZERO | 7 | MN-THM-000012 | `^` (Powers (exponents)) |
| ∞ | U+221E INFINITY | 7 | MN-THM-000014 | `∞` (Infinity) |
| ≢ | U+2262 NOT IDENTICAL TO | 7 | MN-THM-000017 | `≢` (Not congruent) |
| ∤ | U+2224 DOES NOT DIVIDE | 6 | MN-THM-000005 | `∤` (Does not divide) |
| β | U+03B2 GREEK SMALL LETTER BETA | 6 | MN-THM-000011 | `β` (Beta — a second variable type) |
| ∧ | U+2227 LOGICAL AND | 6 | MN-THM-000011 | `∧` (Logical AND) |
| ⇒ | U+21D2 RIGHTWARDS DOUBLE ARROW | 6 | MN-THM-000020 | `⇒` (Implication (prose form)) |
| ⁺ | U+207A SUPERSCRIPT PLUS SIGN | 5 | MN-THM-000012 | `^` (Powers (exponents)) |
| ✓ | U+2713 CHECK MARK | 4 | MN-THM-000003 | `✓` (Checked tick) |
| ∅ | U+2205 EMPTY SET | 4 | MN-THM-000005 | `∅` (Empty set) |
| π | U+03C0 GREEK SMALL LETTER PI | 4 | MN-THM-000009 | `π` (Pi) |
| 𝒟 | U+1D49F MATHEMATICAL SCRIPT CAPITAL D | 4 | MN-THM-000024 | `𝒟` (Script letters as names) |
| ÷ | U+00F7 DIVISION SIGN | 3 | MN-THM-000003 | `÷` (Division sign) |
| ₛ | U+209B LATIN SUBSCRIPT SMALL LETTER S | 3 | MN-THM-000005 | `ₙ` (Subscripts (labels)) |
| ¬ | U+00AC NOT SIGN | 3 | MN-THM-000013 | `¬` (Negation) |
| ∩ | U+2229 INTERSECTION | 3 | MN-THM-000016 | `∩` (Intersection of two sets) |
| ≃ | U+2243 ASYMPTOTICALLY EQUAL TO | 3 | MN-THM-000018 | `≃+*` (Ring isomorphism (Lean)) |
| ₋ | U+208B SUBSCRIPT MINUS | 3 | MN-THM-000020 | `ₙ` (Subscripts (labels)) |
| ≈ | U+2248 ALMOST EQUAL TO | 3 | MN-THM-000024 | `≈` (Approximately equal) |
| ⋃ | U+22C3 N-ARY UNION | 3 | MN-THM-000024 | `⋃` (Union over a family) |
| ∖ | U+2216 SET MINUS | 3 | MN-THM-000024 | `∖` (Set difference) |
| ⊄ | U+2284 NOT A SUBSET OF | 3 | MN-THM-000024 | `⊄` (Not a subset) |
| ∘ | U+2218 RING OPERATOR | 3 | MN-THM-000026 | `∘` (Composition) |
| ∫ | U+222B INTEGRAL | 3 | MN-THM-000014 | `∫` (Integral; ln (natural logarithm)) |
| ↔ | U+2194 LEFT RIGHT ARROW | 2 | MN-THM-000004 | `↔` (Biconditional) |
| ᵣ | U+1D63 LATIN SUBSCRIPT SMALL LETTER R | 2 | MN-THM-000005 | `ₙ` (Subscripts (labels)) |
| ₌ | U+208C SUBSCRIPT EQUALS SIGN | 2 | MN-THM-000012 | `ₙ` (Subscripts (labels)) |
| ⟺ | U+27FA LONG LEFT RIGHT DOUBLE ARROW | 2 | MN-THM-000013 | `⟺` (Biconditional (long prose form)) |
| ˣ | U+02E3 MODIFIER LETTER SMALL X | 2 | MN-THM-000019 | `^` (Powers (exponents)) |
| ∨ | U+2228 LOGICAL OR | 1 | MN-THM-000006 | `∨` (Logical OR) |
| ⁶ | U+2076 SUPERSCRIPT SIX | 1 | MN-THM-000008 | `^` (Powers (exponents)) |
| ≅ | U+2245 APPROXIMATELY EQUAL TO | 1 | MN-THM-000018 | `≅` (Isomorphic (prose form)) |
| ₊ | U+208A SUBSCRIPT PLUS SIGN | 1 | MN-THM-000018 | `ₙ` (Subscripts (labels)) |
| ↦ | U+21A6 RIGHTWARDS ARROW FROM BAR | 1 | MN-THM-000018 | `↦` (Maps-to) |
| ⁹ | U+2079 SUPERSCRIPT NINE | 1 | MN-THM-000019 | `^` (Powers (exponents)) |
| θ | U+03B8 GREEK SMALL LETTER THETA | 1 | MN-THM-000021 | `θ` (Theta — an angle; cos) |
| § | U+00A7 SECTION SIGN | 1 | MN-THM-000024 | allowlist: section sign in source citations (e.g. §8.5) |
| ⊊ | U+228A SUBSET OF WITH NOT EQUAL TO | 1 | MN-THM-000024 | `⊊` (Proper (strict) subset) |
| ⋂ | U+22C2 N-ARY INTERSECTION | 1 | MN-THM-000026 | `⋂` (Intersection over a family) |
| γ | U+03B3 GREEK SMALL LETTER GAMMA | 1 | MN-THM-000014 | `γ` (Gamma — Euler–Mascheroni constant) |
| ½ | U+00BD VULGAR FRACTION ONE HALF | 1 | MN-THM-000021 | `½` (One half (vulgar fraction)) |
| ⌈ | U+2308 LEFT CEILING | 1 | MN-THM-000024 | `⌈` (Ceiling) |
| ⌉ | U+2309 RIGHT CEILING | 1 | MN-THM-000024 | `⌈` (Ceiling) |
| ₘ | U+2098 LATIN SUBSCRIPT SMALL LETTER M | 1 | MN-THM-000026 | `ₙ` (Subscripts (labels)) |

Distinct: 100; fragments: 1661

## Allowlist rationale

Allowlisted characters are punctuation or citation furniture, not mathematics a beginner
must decode: — (em dash), – (en dash in ranges/names), “ ” (quotation marks),
§ (section sign in source citations such as §8.5), é (accent in Bézout).
Everything else — including easily-missed items Gemini's draft omitted (≢, ⊄, ∫, Σ vs ∑,
⇒, ≃+*, ≅, ′, °, ±, 𝒟, ˣ, γ, θ, ✓, ½, sub/superscript systems) — has a glossary entry.

Greek letters: all eight in scope have entries (α, β as type variables; γ Euler–Mascheroni;
δ/ε tolerances; θ angle; π constant; φ totient *and* subsequence index — the entry warns
about the double use). No Greek letter is allowlisted.

Sub/superscripts: one Powers entry (`^`) covers ² ³ ⁴ ⁶ ⁹ ⁰ ¹ ⁿ ᵏ ⁻ ⁺ ˣ via `also_covers`;
one Subscripts entry (`ₙ`) covers ₀ ₁ ₂ ₃ ₖ ᵢ ⱼ ₛ ᵣ ₋ ₊ ₘ ₌. The guard should match
against `key` ∪ `also_covers` (`learn_guide.glossary_keys()`), not `key` alone.

## Lean-source scope (Formal tab)

`formal_proofs.lean_source` introduces exactly one non-ASCII symbol absent from the primary
scope: 𝕜 (U+1D55C, RCLike field in MN-FML-000005, Pythagoras companion). It has a glossary
entry (category C). All other Lean-source symbols already occur in the primary scope.
ASCII Lean notation learners meet in the Formal tab also has entries: `:=`, `=>`/`fun`,
binders `{s : Set ℕ}` / `[Fact p.Prime]` / `Type*`, `^`, `*`, `[MOD n]`, `Set.Icc`,
`List.prod`/`List.Perm`/`Nat.primeFactorsList`, `Nat.Prime`/`Nat.find`,
`Function.Surjective`, `Tendsto`/`nhds`, `IsLUB`, `BddAbove`/`Nonempty`, `ContinuousOn`,
`StrictMono`, `Summable`, `Irrational`, `dist`, `f '' S`, `closure`, `ZMod`, `≃+*`.

## Out-of-scope learner text (checked anyway)

Ancestry-tab descriptions and Computation-tab summaries are learner-visible but outside the
primary scope above. Two glossary examples rest on them and are flagged in the verification
report: `lim` (“x = lim f, f rational Cauchy”, MN-PRF-000046 ancestry) and `max`
(IVT Level 2 `min(b, c + δ)` is in primary scope; `max(0, floor(x)+1)` is computation-tab).
The ⌊x⌋ entry is marked general: the Archimedean L5 check writes `floor(x)+1` in words
(`model/run_comp_checks.py` `_floor_frac`), and the ⌊ symbol itself occurs nowhere in the
model. R28c should keep the primary scope; these entries are safe under it (extra keys
never fail a coverage guard).

## Cycle 23 anticipatory coverage

New admissions (#27 √p; Wave 4 Rolle/MVT/Squeeze/EVT) are expected to add: √ (covered),
`deriv`/`f′` (entry added, occurrence general/Cycle 23), `Set.Ioo` (intervals entry;
`Set.Icc` already model), `IsMaxOn`/`IsMinOn` (entry added, general/Cycle 23),
`Tendsto`/`nhds` (covered), `𝓝` (entry added, general — Mathlib docs printing).
**Coordinator must re-run coverage on the final Cycle 23 model (R28c)** — any new symbol
(e.g. a fresh subscript form or `𝓝` in a statement) needs a key or an allowlist rationale
before shipping. Glossary keys are exact strings for that re-run.

## Symbols Gemini listed that do NOT occur (demoted to general)

∃!, ∄, ∴, ∵, ⊂ (bare), ∪, ⌊, ℂ, △, ⊥, ∥, □, Q.E.D. — plus ∠ (occurs only in a
non-rendered `mathlib_line_note`). Each keeps an entry marked general notation with the
plain wording required, so beginners still learn the symbol without MATHNET claiming to
use it. See verification-report.md §2 for the per-symbol evidence.

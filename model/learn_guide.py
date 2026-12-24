#!/usr/bin/env python3
"""MATHNET Beginner's Guide ("Learn") — content + renderer (Cycle 23, WS-E).

Pure data + render functions. No file I/O. The coordinator imports
``render_learn_html`` in build_prototype.py and places the returned
string inside ``<section id="view-learn">``.

Integration contract
--------------------
* ``render_learn_html(link_fn, stats)`` returns the *inner* HTML for
  the Learn section (no surrounding <section> tag).
* ``link_fn(mn_id, label)`` must return clickable-button HTML for a
  theorem link. The convention the coordinator wires is::

      <button class="tl-link" data-learn-goto="MN-THM-000005">label</button>

  with a delegated click handler calling ``openDetail`` for the
  theorem whose MN id matches ``data-learn-goto``. If ``link_fn`` is
  None the renderer emits exactly that button shape itself.
* ``stats`` supplies every model-derived number (never hardcoded in
  prose). Required keys: ``theorem_count``, ``l4_absent``,
  ``lab_count``. Optional: ``established_count``, ``concept_count``.
  Missing keys degrade to number-free phrasing, never to a stale
  count.
* Exercises render with ``<details><summary>Reveal answer</summary>``
  for keyboard/tap accessibility.
* All data text is escaped with ``html.escape``; the only markup in
  the output is renderer-authored (<code>, <em>, headings, tables).

Verification: every glossary example marked ``occurrence: "model"``
was checked to occur verbatim in the cited theorem's learner-visible
model text (statements, definitions, proof steps, journey levels,
guided-path notes, ancestry/computation tabs, or the Formal tab's
Lean source). Examples marked ``"general"`` are standard notation
that MATHNET's current statements do not use, and say so plainly.
See cycle23-work/ws-e/verification-report.md.
"""

import html

GLOSSARY_CATEGORIES = [
    ("A", "Logic & Quantifiers"),
    ("B", "Sets & Relations"),
    ("C", "Number Systems"),
    ("D", "Arithmetic, Algebra & Operators"),
    ("E", "Functions, Analysis, Geometry & Proof Endings"),
]

_GENERAL = ("General notation — not used in MATHNET's current "
            "theorem statements.")

# Each entry: category, symbol (display), key (canonical match
# string for the coverage guard), also_covers (further exact strings
# this entry explains), name, read_aloud, meaning, convention_note
# ("" if none), example {text, theorem_id (MN-THM-... or None),
# occurrence "model"|"general"}.
GLOSSARY = [
    # ---------------- A. Logic & Quantifiers ----------------
    {"category": "A", "symbol": "∀", "key": "∀", "also_covers": [],
     "name": "Universal quantifier", "read_aloud": "for all / for every",
     "meaning": "The claim holds for every object of the stated kind. "
                "“∀ x ∈ s, P x” is shorthand for “for every x, if x is "
                "in s then P x”.",
     "convention_note": "",
     "example": {"text": "∀ (x : ℝ), ∃ n : ℕ, x < n",
                 "theorem_id": "MN-THM-000025", "occurrence": "model"}},
    {"category": "A", "symbol": "∃", "key": "∃", "also_covers": [],
     "name": "Existential quantifier",
     "read_aloud": "there exists / there is at least one",
     "meaning": "At least one object with the stated property exists. "
                "“∃ a ∈ s, …” means “there is an a in s such that …”.",
     "convention_note": "",
     "example": {"text": "∃ a ∈ s, ∀ x ∈ s, a ≤ x",
                 "theorem_id": "MN-THM-000022", "occurrence": "model"}},
    {"category": "A", "symbol": "∃!", "key": "∃!", "also_covers": [],
     "name": "Unique existence",
     "read_aloud": "there exists a unique",
     "meaning": "Exactly one such object exists: it exists, and no "
                "different second one does. MATHNET does not use this "
                "symbol; where uniqueness matters it is written out in "
                "full (the Division Algorithm, MN-THM-000023, adds a "
                "“for every other pair …” clause instead).",
     "convention_note": _GENERAL,
     "example": {"text": "∃! (q, r), m = nq + r and 0 ≤ r < n",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "A", "symbol": "∄", "key": "∄", "also_covers": [],
     "name": "Non-existence", "read_aloud": "there does not exist",
     "meaning": "No object satisfies the stated property. It means "
                "the same as ¬∃ (“not: there exists”). MATHNET writes "
                "the negation out or states the impossibility in words.",
     "convention_note": _GENERAL,
     "example": {"text": "∄ a b : ℤ, b ≠ 0 and (a/b)² = 2",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "A", "symbol": "→", "key": "→", "also_covers": [],
     "name": "Implication arrow (also function arrow)",
     "read_aloud": "implies / if … then … (between statements); "
                   "maps … to … (between types)",
     "meaning": "Between statements, “P → Q” means: if P is true then "
                "Q must be true. Between types, “f : A → B” means f "
                "takes inputs from A to outputs in B (see the function "
                "entry in Part E). Lean uses → for both.",
     "convention_note": "",
     "example": {"text": "0 < n → ∃ q r : ℕ, m = n * q + r ∧ r < n",
                 "theorem_id": "MN-THM-000023", "occurrence": "model"}},
    {"category": "A", "symbol": "⇒", "key": "⇒", "also_covers": [],
     "name": "Implication (prose form)",
     "read_aloud": "implies / therefore it follows that",
     "meaning": "The same implication as →, used in written-out proof "
                "steps to mark “this step forces the next”.",
     "convention_note": "",
     "example": {"text": "p ∣ a₀qⁿ ⇒ p ∣ a₀",
                 "theorem_id": "MN-THM-000020", "occurrence": "model"}},
    {"category": "A", "symbol": "⟹", "key": "⟹", "also_covers": [],
     "name": "Implication (long prose form)",
     "read_aloud": "implies / forces",
     "meaning": "A longer form of ⇒ with the same meaning, used in "
                "MATHNET's journey levels for the key forcing step of "
                "an argument.",
     "convention_note": "",
     "example": {"text": "a² even ⟹ a even",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "A", "symbol": "↔", "key": "↔", "also_covers": [],
     "name": "Biconditional", "read_aloud": "if and only if (iff)",
     "meaning": "Both directions hold: each side implies the other, "
                "so the two statements are equivalent. Proving an ↔ "
                "means proving two implications.",
     "convention_note": "",
     "example": {"text": "Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1)",
                 "theorem_id": "MN-THM-000017", "occurrence": "model"}},
    {"category": "A", "symbol": "⟺", "key": "⟺", "also_covers": [],
     "name": "Biconditional (long prose form)",
     "read_aloud": "if and only if",
     "meaning": "The long form of ↔, used in written-out steps. In "
                "Cantor's proof it exposes the self-contradiction: b "
                "is in D exactly when b is not in D.",
     "convention_note": "",
     "example": {"text": "b ∈ D ⟺ b ∉ f(b) = D",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "A", "symbol": "¬", "key": "¬", "also_covers": [],
     "name": "Negation", "read_aloud": "not",
     "meaning": "Flips truth to falsehood: ¬P is true exactly when P "
                "is false.",
     "convention_note": "",
     "example": {"text": "¬ Function.Surjective f",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "A", "symbol": "∧", "key": "∧", "also_covers": [],
     "name": "Logical AND", "read_aloud": "and",
     "meaning": "True only when both sides are true.",
     "convention_note": "",
     "example": {"text": "m = n * q + r ∧ r < n",
                 "theorem_id": "MN-THM-000023", "occurrence": "model"}},
    {"category": "A", "symbol": "∨", "key": "∨", "also_covers": [],
     "name": "Logical OR", "read_aloud": "or (inclusive)",
     "meaning": "True when at least one side is true — including "
                "when both are. Euclid's Lemma says a prime dividing "
                "a product divides one factor or the other (or both).",
     "convention_note": "",
     "example": {"text": "p ∣ m ∨ p ∣ n",
                 "theorem_id": "MN-THM-000006", "occurrence": "model"}},
    {"category": "A", "symbol": "∴", "key": "∴", "also_covers": [],
     "name": "Therefore", "read_aloud": "therefore",
     "meaning": "Introduces a conclusion drawn from the steps before "
                "it. MATHNET's proofs draw conclusions in words and "
                "close with ∎ instead.",
     "convention_note": _GENERAL,
     "example": {"text": "a² = 2b², a even; ∴ b even",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "A", "symbol": "∵", "key": "∵", "also_covers": [],
     "name": "Because", "read_aloud": "because / since",
     "meaning": "Introduces the reason justifying a step; the "
                "companion of ∴ in classical proof prose. MATHNET "
                "gives reasons in words (“Why this step?” in the "
                "journey levels).",
     "convention_note": _GENERAL,
     "example": {"text": "∵ a is odd, a² is odd",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "A", "symbol": ":=", "key": ":=", "also_covers": [],
     "name": "Defined as / proved by (Lean)",
     "read_aloud": "is defined as / is proved by",
     "meaning": "In Lean code, “theorem … := proof” introduces the "
                "proof (or definition) of what stands on the left. "
                "You meet it at the end of every Formal-tab statement.",
     "convention_note": "",
     "example": {"text": "c := sup S",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "A", "symbol": "=>", "key": "=>", "also_covers": ["fun"],
     "name": "Function builder (Lean)", "read_aloud": "maps to",
     "meaning": "“fun n => 1 / n” is the function that sends each n "
                "to 1/n. The word fun starts the function; => separates "
                "the input from the output rule.",
     "convention_note": "",
     "example": {"text": "¬ Summable (fun n => 1 / n : ℕ → ℝ)",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    {"category": "A", "symbol": "{s : Set ℕ} / [Fact p.Prime]",
     "key": "Fact", "also_covers": ["Type*"],
     "name": "Lean binders: explicit, implicit, instance",
     "read_aloud": "for (implicit) s … / given that p is prime",
     "meaning": "Lean marks how each ingredient is supplied: round "
                "brackets (x : ℝ) are given explicitly; curly braces "
                "{s : Set ℕ} are implicit (Lean works them out from "
                "context); square brackets [Fact p.Prime] are instance "
                "hypotheses Lean must find automatically — here, the "
                "fact that p is prime. “Type*” means “some type” (a "
                "kind of object, left general).",
     "convention_note": "",
     "example": {"text": "∀ (p : ℕ) [Fact p.Prime] {a : ZMod p}, a ≠ 0 → a ^ (p - 1) = 1",
                 "theorem_id": "MN-THM-000008", "occurrence": "model"}},
    # ---------------- B. Sets & Relations ----------------
    {"category": "B", "symbol": "∈", "key": "∈", "also_covers": [],
     "name": "Set membership", "read_aloud": "is in / belongs to",
     "meaning": "The object on the left is a member (element) of the "
                "set on the right. It is also used for sums and lists: "
                "“∑ i ∈ Finset.range n, …” adds over the i in that "
                "finite range.",
     "convention_note": "",
     "example": {"text": "∃ a ∈ s, ∀ x ∈ s, a ≤ x",
                 "theorem_id": "MN-THM-000022", "occurrence": "model"}},
    {"category": "B", "symbol": "∉", "key": "∉", "also_covers": [],
     "name": "Non-membership", "read_aloud": "is not in",
     "meaning": "The object on the left is not a member of the set on "
                "the right.",
     "convention_note": "",
     "example": {"text": "√2 ∉ ℚ",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "B", "symbol": "{x ∈ A : P(x)}", "key": "{x :",
     "also_covers": ["{x ∈"],
     "name": "Set-builder notation (colon form)",
     "read_aloud": "the set of all x in A such that P(x)",
     "meaning": "Defines a set by a rule its members must satisfy. "
                "Read the colon as “such that”.",
     "convention_note": "ISO 80000-2 allows the colon as the "
                         "“such that” separator; MATHNET uses it in "
                         "prose set-builder notation.",
     "example": {"text": "{x ∈ ℚ : x² ≤ 2}",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "{x | P(x)}", "key": "{x |",
     "also_covers": [],
     "name": "Set-builder notation (bar form)",
     "read_aloud": "the set of all x such that P(x)",
     "meaning": "The same set-builder idea with a vertical bar "
                "instead of a colon. Lean's set notation uses the bar. "
                "Do not confuse this bar with ∣ (divides) or |x| "
                "(absolute value): position tells them apart.",
     "convention_note": "",
     "example": {"text": "{ p : ℕ | Nat.Prime p }.Infinite",
                 "theorem_id": "MN-THM-000001", "occurrence": "model"}},
    {"category": "B", "symbol": "⊆", "key": "⊆", "also_covers": [],
     "name": "Subset", "read_aloud": "is a subset of",
     "meaning": "Every element of the left set is also in the right "
                "set. Equality is allowed: A ⊆ A is true.",
     "convention_note": "",
     "example": {"text": "S ⊆ ℕ",
                 "theorem_id": "MN-THM-000022", "occurrence": "model"}},
    {"category": "B", "symbol": "⊊", "key": "⊊", "also_covers": [],
     "name": "Proper (strict) subset",
     "read_aloud": "is a proper subset of",
     "meaning": "A subset that is strictly smaller: everything in the "
                "left set is in the right set, and the two sets are "
                "not equal.",
     "convention_note": "MATHNET writes ⊆ when equality is allowed "
                         "and ⊊ for strict containment, so the two "
                         "can never be confused.",
     "example": {"text": "K ⊊ M",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "⊂", "key": "⊂", "also_covers": [],
     "name": "Subset (ambiguous bare form)",
     "read_aloud": "is a subset of / is a proper subset of "
                   "(depends on the author)",
     "meaning": "The bare ⊂ is ambiguous: ISO 80000-2 designates it "
                "as proper inclusion and Lean uses it for proper "
                "subsets, but many textbooks use it where MATHNET "
                "writes ⊆. Because of the clash, MATHNET's own text "
                "avoids bare ⊂ and writes ⊆ or ⊊.",
     "convention_note": _GENERAL,
     "example": {"text": "A ⊂ B (check the author's convention)",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "B", "symbol": "⊄", "key": "⊄", "also_covers": [],
     "name": "Not a subset", "read_aloud": "is not a subset of",
     "meaning": "The left set is not contained in the right set: "
                "some element of the left lies outside the right.",
     "convention_note": "",
     "example": {"text": "L₀ ⊄ K",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "∪", "key": "∪", "also_covers": [],
     "name": "Union of two sets", "read_aloud": "union",
     "meaning": "Combines two sets: A ∪ B contains everything that is "
                "in A, in B, or in both. MATHNET's current proofs "
                "need the family form ⋃ below rather than ∪.",
     "convention_note": _GENERAL,
     "example": {"text": "A ∪ B",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "B", "symbol": "⋃", "key": "⋃", "also_covers": [],
     "name": "Union over a family", "read_aloud": "union over",
     "meaning": "Combines a whole family of sets at once: "
                "⋃_{L∈X} L is the set of everything that lies in at "
                "least one of the sets L in the family X. In "
                "Completeness, the union of Dedekind cuts is the "
                "supremum.",
     "convention_note": "",
     "example": {"text": "M = ⋃_{L∈X} L",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "∩", "key": "∩", "also_covers": [],
     "name": "Intersection of two sets", "read_aloud": "intersection",
     "meaning": "The overlap: A ∩ B contains exactly the elements "
                "that are in both A and B.",
     "convention_note": "",
     "example": {"text": "S ∩ (c−δ, c] = ∅",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "B", "symbol": "⋂", "key": "⋂", "also_covers": [],
     "name": "Intersection over a family",
     "read_aloud": "intersection over",
     "meaning": "The elements common to every set in a family. In "
                "Bolzano–Weierstrass, the nested intervals Iₖ shrink "
                "onto a common point: ⋂Iₖ contains that point.",
     "convention_note": "",
     "example": {"text": "⋂Iₖ contains a point c",
                 "theorem_id": "MN-THM-000026", "occurrence": "model"}},
    {"category": "B", "symbol": "∅", "key": "∅", "also_covers": [],
     "name": "Empty set", "read_aloud": "the empty set",
     "meaning": "The unique set containing zero elements. “S ≠ ∅” "
                "means S has at least one member.",
     "convention_note": "",
     "example": {"text": "S = ∅",
                 "theorem_id": "MN-THM-000022", "occurrence": "model"}},
    {"category": "B", "symbol": "∖", "key": "∖", "also_covers": [],
     "name": "Set difference", "read_aloud": "minus / without",
     "meaning": "M∖K is what remains of M after removing everything "
                "in K: the elements of M that are not in K.",
     "convention_note": "",
     "example": {"text": "a ∈ M∖K",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "P(A)", "key": "P(A)",
     "also_covers": ["Set α"],
     "name": "Power set", "read_aloud": "the power set of A",
     "meaning": "The set of all subsets of A. Cantor's theorem says "
                "P(A) is always strictly bigger than A itself. In "
                "Lean the power set of a type α is written Set α "
                "(the type of subsets of α).",
     "convention_note": "",
     "example": {"text": "f : A → P(A)",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "B", "symbol": "f '' S", "key": "''",
     "also_covers": [],
     "name": "Image of a set (Lean)", "read_aloud": "the image of S under f",
     "meaning": "f '' S is the set of outputs f(x) as x ranges over "
                "S. The Intermediate Value Theorem says the interval "
                "between f(a) and f(b) is contained in the image of "
                "[a, b].",
     "convention_note": "",
     "example": {"text": "Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "B", "symbol": "closure s", "key": "closure",
     "also_covers": [],
     "name": "Closure (Lean)", "read_aloud": "the closure of s",
     "meaning": "s together with all its limit points — every point "
                "that terms of s crowd arbitrarily close to. "
                "Bolzano–Weierstrass finds its limit in the closure; "
                "for s = (0, 1) the limit 0 lies in the closure but "
                "not in s itself.",
     "convention_note": "",
     "example": {"text": "∃ a ∈ closure s",
                 "theorem_id": "MN-THM-000026", "occurrence": "model"}},
    {"category": "B", "symbol": "𝒟", "key": "𝒟", "also_covers": [],
     "name": "Script letters as names",
     "read_aloud": "script D",
     "meaning": "Fancy script capitals are just names for particular "
                "collections. In Completeness, 𝒟 is the set of all "
                "Dedekind cuts of ℚ — the construction of ℝ itself.",
     "convention_note": "",
     "example": {"text": "Let 𝒟 be the set of Dedekind cuts of ℚ",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "B", "symbol": "∣", "key": "∣", "also_covers": [],
     "name": "Divides", "read_aloud": "divides",
     "meaning": "“a ∣ b” means b is an exact multiple of a: "
                "b = a·k for some integer k, remainder 0. This is a "
                "statement, not a calculation — do not confuse it "
                "with the fraction slash /.",
     "convention_note": "",
     "example": {"text": "p ∣ m * n → p ∣ m ∨ p ∣ n",
                 "theorem_id": "MN-THM-000006", "occurrence": "model"}},
    {"category": "B", "symbol": "∤", "key": "∤", "also_covers": [],
     "name": "Does not divide", "read_aloud": "does not divide",
     "meaning": "“a ∤ b” means b is not an exact integer multiple "
                "of a.",
     "convention_note": "",
     "example": {"text": "p ∤ a",
                 "theorem_id": "MN-THM-000008", "occurrence": "model"}},
    {"category": "B", "symbol": "≡", "key": "≡", "also_covers": [],
     "name": "Congruence (triple bar)", "read_aloud": "is congruent to",
     "meaning": "In MATHNET, “a ≡ b (mod n)” means a and b leave "
                "the same remainder when divided by n — equivalently, "
                "n divides a − b. This is the symbol's main MATHNET "
                "use.",
     "convention_note": "≡ has other standard senses elsewhere: "
                         "“identically equal” (true for every value "
                         "of the variable) and “defined as”. The "
                         "“(mod n)” tag always signals congruence; "
                         "MATHNET's Formal tab writes the same idea "
                         "as [MOD n] or as equality inside ZMod n.",
     "example": {"text": "a^(p−1) ≡ 1 (mod p)",
                 "theorem_id": "MN-THM-000008", "occurrence": "model"}},
    {"category": "B", "symbol": "≢", "key": "≢", "also_covers": [],
     "name": "Not congruent", "read_aloud": "is not congruent to",
     "meaning": "The negated triple bar: the two sides do not leave "
                "the same remainder modulo n.",
     "convention_note": "",
     "example": {"text": "(n−1)! ≢ −1 (mod n)",
                 "theorem_id": "MN-THM-000017", "occurrence": "model"}},
    {"category": "B", "symbol": "=", "key": "=", "also_covers": [],
     "name": "Equality", "read_aloud": "equals",
     "meaning": "The two sides have exactly the same value.",
     "convention_note": "",
     "example": {"text": "a² + b² = c²",
                 "theorem_id": "MN-THM-000004", "occurrence": "model"}},
    {"category": "B", "symbol": "≠", "key": "≠", "also_covers": [],
     "name": "Inequality (not equal)", "read_aloud": "does not equal",
     "meaning": "The two sides have different values. Hypotheses "
                "like x ≠ 1 are load-bearing: the geometric-series "
                "formula divides by (x − 1), so x = 1 is excluded.",
     "convention_note": "",
     "example": {"text": "x ≠ 1",
                 "theorem_id": "MN-THM-000010", "occurrence": "model"}},
    {"category": "B", "symbol": "<", "key": "<", "also_covers": [">"],
     "name": "Less than / greater than",
     "read_aloud": "less than / greater than",
     "meaning": "Strict comparison of sizes. Chained forms like "
                "0 ≤ r < n mean both comparisons at once.",
     "convention_note": "",
     "example": {"text": "0 ≤ r < |b|",
                 "theorem_id": "MN-THM-000023", "occurrence": "model"}},
    {"category": "B", "symbol": "≤", "key": "≤", "also_covers": [],
     "name": "Less than or equal to", "read_aloud": "at most",
     "meaning": "Smaller than, or exactly equal. AM–GM says the "
                "geometric mean is at most the arithmetic mean, with "
                "equality exactly when a = b.",
     "convention_note": "",
     "example": {"text": "√(ab) ≤ (a + b)/2",
                 "theorem_id": "MN-THM-000015", "occurrence": "model"}},
    {"category": "B", "symbol": "≥", "key": "≥", "also_covers": [],
     "name": "Greater than or equal to", "read_aloud": "at least",
     "meaning": "Larger than, or exactly equal.",
     "convention_note": "",
     "example": {"text": "Every integer n ≥ 2",
                 "theorem_id": "MN-THM-000005", "occurrence": "model"}},
    {"category": "B", "symbol": "≈", "key": "≈", "also_covers": [],
     "name": "Approximately equal", "read_aloud": "is approximately",
     "meaning": "A numerical approximation, never a substitute for "
                "an exact equality in a proof. 1.414 is close to √2; "
                "it is not √2.",
     "convention_note": "",
     "example": {"text": "√2 ≈ 1.414",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    # ---------------- C. Number Systems ----------------
    {"category": "C", "symbol": "ℕ", "key": "ℕ", "also_covers": [],
     "name": "Natural numbers", "read_aloud": "the naturals",
     "meaning": "The counting numbers {0, 1, 2, 3, …}.",
     "convention_note": "Lean, Mathlib and MATHNET include 0 in ℕ "
                         "(0 ∈ ℕ); some older textbooks start at 1. "
                         "When a theorem needs positive naturals it "
                         "says so, e.g. 0 < n.",
     "example": {"text": "∀ (m n : ℕ), 0 < n → ∃ q r : ℕ",
                 "theorem_id": "MN-THM-000023", "occurrence": "model"}},
    {"category": "C", "symbol": "ℤ", "key": "ℤ", "also_covers": [],
     "name": "Integers", "read_aloud": "the integers",
     "meaning": "Whole numbers including negatives: "
                "{…, −2, −1, 0, 1, 2, …}. The letter comes from the "
                "German Zahlen (numbers). Bézout's coefficients x, y "
                "must be allowed to be negative, which is why ℤ "
                "appears.",
     "convention_note": "",
     "example": {"text": "∀ x y : ℤ, (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y",
                 "theorem_id": "MN-THM-000007", "occurrence": "model"}},
    {"category": "C", "symbol": "ℚ", "key": "ℚ", "also_covers": [],
     "name": "Rational numbers", "read_aloud": "the rationals",
     "meaning": "Fractions p/q with p, q ∈ ℤ and q ≠ 0. The letter "
                "comes from “quotient”.",
     "convention_note": "",
     "example": {"text": "√2 ∉ ℚ",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "C", "symbol": "ℝ", "key": "ℝ", "also_covers": ["Real.sqrt"],
     "name": "Real numbers", "read_aloud": "the reals",
     "meaning": "All points on the continuous number line: rationals "
                "plus irrationals (√2, π, …), with no gaps. Filling "
                "the gaps is exactly what Completeness guarantees. "
                "In Lean, Real.sqrt 2 is √2.",
     "convention_note": "",
     "example": {"text": "∀ {s : Set ℝ}, s.Nonempty → BddAbove s → ∃ x, IsLUB s x",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "C", "symbol": "ℂ", "key": "ℂ", "also_covers": [],
     "name": "Complex numbers", "read_aloud": "the complex numbers",
     "meaning": "Numbers a + bi with a, b ∈ ℝ and i² = −1. "
                "The Riemann Hypothesis (MN-THM-000032) is a "
                "statement about complex zeros, so ℂ appears in "
                "its formal statement; MATHNET's Cauchy–Schwarz "
                "record is the real form (the general field 𝕜 "
                "below is how Lean leaves the choice open).",
     "convention_note": "",
     "example": {"text": "s : ℂ",
                 "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "C", "symbol": "𝕜", "key": "𝕜", "also_covers": ["RCLike"],
     "name": "General number field (Lean)",
     "read_aloud": "k (a general field)",
     "meaning": "A placeholder for “ℝ or ℂ, whichever fits”: "
                "RCLike 𝕜 means 𝕜 behaves like the reals or the "
                "complex numbers. It appears in the companion "
                "Pythagoras formalisation (norms in a general inner "
                "product space).",
     "convention_note": "",
     "example": {"text": "[RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]",
                 "theorem_id": "MN-THM-000004", "occurrence": "model"}},
    {"category": "C", "symbol": "ZMod n", "key": "ZMod", "also_covers": [],
     "name": "Integers modulo n (Lean)",
     "read_aloud": "Z mod n",
     "meaning": "Clock arithmetic with n remainders {0, 1, …, n−1}: "
                "two integers that differ by a multiple of n count "
                "as the same element. It is Lean's type for ℤ/nℤ, "
                "and equality inside ZMod n is congruence mod n.",
     "convention_note": "",
     "example": {"text": "(Nat.factorial (n - 1) : ZMod n) = -1",
                 "theorem_id": "MN-THM-000017", "occurrence": "model"}},
    {"category": "C", "symbol": "≃+*", "key": "≃+*", "also_covers": ["≃"],
     "name": "Ring isomorphism (Lean)",
     "read_aloud": "is ring-isomorphic to",
     "meaning": "A perfect dictionary between two rings: a bijection "
                "that preserves addition and multiplication, so "
                "arithmetic on one side mirrors arithmetic on the "
                "other. The Chinese Remainder Theorem says ZMod (m·n) "
                "is the same ring as pairs from ZMod m and ZMod n.",
     "convention_note": "",
     "example": {"text": "ZMod (m * n) ≃+* ZMod m × ZMod n",
                 "theorem_id": "MN-THM-000018", "occurrence": "model"}},
    {"category": "C", "symbol": "≅", "key": "≅", "also_covers": [],
     "name": "Isomorphic (prose form)",
     "read_aloud": "is isomorphic to",
     "meaning": "The prose counterpart of ≃+*: the two structures "
                "are the same up to renaming. (In geometry texts ≅ "
                "can also mean congruent figures; MATHNET's use is "
                "the algebraic one.)",
     "convention_note": "",
     "example": {"text": "ZMod (m·n) ≅ ZMod m × ZMod n",
                 "theorem_id": "MN-THM-000018", "occurrence": "model"}},
    {"category": "C", "symbol": "α", "key": "α", "also_covers": [],
     "name": "Alpha — a variable type (or a real endpoint)",
     "read_aloud": "alpha",
     "meaning": "Greek letters are ordinary variable names. In Lean "
                "statements α usually stands for an arbitrary type "
                "(a kind of object): f : α → Set α works for every "
                "α at once. In Completeness prose α is instead a "
                "real endpoint of an interval — context decides.",
     "convention_note": "",
     "example": {"text": "(f : α → Set α)",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "C", "symbol": "β", "key": "β", "also_covers": [],
     "name": "Beta — a second variable type",
     "read_aloud": "beta",
     "meaning": "A second arbitrary type, paired with α. The "
                "Pigeonhole Principle compares their sizes: |β| < "
                "|α| means β has fewer elements than α.",
     "convention_note": "",
     "example": {"text": "any function f from a finite set α to a finite set β with |β| < |α|",
                 "theorem_id": "MN-THM-000011", "occurrence": "model"}},
    # ---------------- D. Arithmetic, Algebra & Operators ----------------
    {"category": "D", "symbol": "+", "key": "+", "also_covers": [],
     "name": "Addition", "read_aloud": "plus",
     "meaning": "Ordinary addition.",
     "convention_note": "",
     "example": {"text": "√(ab) ≤ (a + b)/2",
                 "theorem_id": "MN-THM-000015", "occurrence": "model"}},
    {"category": "D", "symbol": "−", "key": "−", "also_covers": [],
     "name": "Minus / negative", "read_aloud": "minus",
     "meaning": "Subtraction, or the negative of a number (−1 is one "
                "less than zero). MATHNET typesets it as −; Lean code "
                "and plain keyboards use the hyphen - for the same "
                "idea.",
     "convention_note": "",
     "example": {"text": "(n − 1)! ≡ −1 (mod n)",
                 "theorem_id": "MN-THM-000017", "occurrence": "model"}},
    {"category": "D", "symbol": "×", "key": "×", "also_covers": ["*"],
     "name": "Multiplication", "read_aloud": "times",
     "meaning": "Ordinary multiplication. Lean code writes * for "
                "numbers (n * q) and × for pairing types "
                "(ZMod m × ZMod n is pairs).",
     "convention_note": "",
     "example": {"text": "2 × 2 × 3",
                 "theorem_id": "MN-THM-000005", "occurrence": "model"}},
    {"category": "D", "symbol": "·", "key": "·", "also_covers": [],
     "name": "Multiplication dot", "read_aloud": "times",
     "meaning": "A centred dot also means multiplication, and plain "
                "juxtaposition does too: ab, a·b and a × b are the "
                "same product.",
     "convention_note": "",
     "example": {"text": "a·x + b·y = gcd(a, b)",
                 "theorem_id": "MN-THM-000007", "occurrence": "model"}},
    {"category": "D", "symbol": "÷", "key": "÷", "also_covers": [],
     "name": "Division sign", "read_aloud": "divided by",
     "meaning": "Ordinary division, written ÷ in prose.",
     "convention_note": "",
     "example": {"text": "100 × 101 ÷ 2 = 5,050",
                 "theorem_id": "MN-THM-000003", "occurrence": "model"}},
    {"category": "D", "symbol": "/", "key": "/", "also_covers": [],
     "name": "Division slash / fraction",
     "read_aloud": "divided by / over",
     "meaning": "a/b is a divided by b — the same as the fraction "
                "with a over b. Division by zero is undefined: every "
                "division step needs its denominator known non-zero.",
     "convention_note": "",
     "example": {"text": "S = (xⁿ − 1) / (x − 1)",
                 "theorem_id": "MN-THM-000010", "occurrence": "model"}},
    {"category": "D", "symbol": "^ / superscripts (x², xⁿ)",
     "key": "^",
     "also_covers": ["²", "³", "⁴", "⁶", "⁹", "⁰", "¹", "ⁿ", "ᵏ",
                     "⁻", "⁺", "ˣ"],
     "name": "Powers (exponents)",
     "read_aloud": "to the power … / squared / cubed",
     "meaning": "x² is x·x, x³ is x·x·x, xⁿ is x multiplied by "
                "itself n times. Lean and plain text write the same "
                "idea with a caret: x ^ n. Superscript minus means a "
                "reciprocal power (xⁿ⁻¹ is x to the n−1); the ˣ in "
                "(ZMod n)ˣ marks the units (invertible residues).",
     "convention_note": "",
     "example": {"text": "a^(p−1) ≡ 1 (mod p)",
                 "theorem_id": "MN-THM-000008", "occurrence": "model"}},
    {"category": "D", "symbol": "subscripts (xₙ, p₁, aₖ)",
     "key": "ₙ",
     "also_covers": ["₁", "₂", "₃", "₀", "ₖ", "ᵢ", "ⱼ", "ₛ", "ᵣ",
                     "₋", "₊", "ₘ", "₌"],
     "name": "Subscripts (labels)",
     "read_aloud": "x sub n / p one",
     "meaning": "A lowered label naming one member of a family: "
                "xₙ is the n-th term of a sequence, p₁, p₂, …, pₙ "
                "are the first n primes on a list, H_{2^k} is a "
                "partial sum. Subscripts label; they never multiply.",
     "convention_note": "",
     "example": {"text": "p₁, p₂, …, pₙ",
                 "theorem_id": "MN-THM-000001", "occurrence": "model"}},
    {"category": "D", "symbol": "√", "key": "√", "also_covers": [],
     "name": "Square root", "read_aloud": "the square root of",
     "meaning": "√x is the non-negative number whose square is x: "
                "(√2)² = 2. The non-negative choice is part of the "
                "definition, which is why √(ab) = √a·√b needs "
                "a, b ≥ 0.",
     "convention_note": "",
     "example": {"text": "√2 is irrational",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "D", "symbol": "π", "key": "π", "also_covers": ["Real.pi"],
     "name": "Pi", "read_aloud": "pi",
     "meaning": "The ratio of a circle's circumference to its "
                "diameter, ≈ 3.14159…. As an angle it is a straight "
                "angle: 180 degrees = π radians. Lean writes "
                "Real.pi.",
     "convention_note": "",
     "example": {"text": "a straight angle, 180 degrees, π radians",
                 "theorem_id": "MN-THM-000009", "occurrence": "model"}},
    {"category": "D", "symbol": "ζ", "key": "ζ",
     "also_covers": ["riemannZeta"],
     "name": "Zeta — the Riemann zeta function",
     "read_aloud": "zeta (of s)",
     "meaning": "ζ(s) = 1 + 1/2^s + 1/3^s + … for Re(s) > 1, "
                "extended to the whole complex plane (except "
                "s = 1) by analytic continuation. Its zeros "
                "encode the distribution of the primes; the "
                "Riemann Hypothesis says every nontrivial zero "
                "lies on the line Re(s) = 1/2. Lean writes "
                "riemannZeta.",
     "convention_note": "ζ(2) = π²/6 (the Basel problem); "
                        "ζ has a pole at s = 1, the analytic "
                        "shadow of the harmonic series' "
                        "divergence.",
     "example": {"text": "ζ(s) = 0", "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "χ", "key": "χ",
     "also_covers": ["DirichletCharacter"],
     "name": "Chi — Dirichlet character",
     "read_aloud": "chi",
     "meaning": "A periodic, completely multiplicative arithmetic "
                "function mod q that turns congruence classes "
                "coprime to q into roots of unity (and sends "
                "non-coprime numbers to 0). Used to twist prime "
                "sums and build Dirichlet L-functions L(χ, s). "
                "Lean writes DirichletCharacter.",
     "convention_note": "",
     "example": {"text": "χ_K", "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "L(s, χ)", "key": "L(s, χ)",
     "also_covers": ["DirichletCharacter.LFunction"],
     "name": "Dirichlet L-function",
     "read_aloud": "L of s, chi",
     "meaning": "For a Dirichlet character χ mod q, L(s, χ) = "
                "Σ χ(n)/n^s sums the character against powers "
                "of n — the Riemann zeta function ζ(s) is the "
                "case of the trivial character. Dirichlet's "
                "theorem turns on L(1, χ) ≠ 0 for every "
                "non-trivial χ: if some L(1, χ) vanished, a "
                "whole residue class could run out of primes. "
                "Lean writes DirichletCharacter.LFunction.",
     "convention_note": "",
     "example": {"text": "L(s, χ)", "theorem_id": "MN-THM-000042",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "~[atTop]", "key": "~[atTop]",
     "also_covers": ["∼", "≍", "IsEquivalent"],
     "name": "Asymptotic equivalence",
     "read_aloud": "is asymptotic to (as x tends to infinity)",
     "meaning": "f ~[atTop] g means the ratio f(x)/g(x) tends "
                "to 1 as x → ∞: the two functions agree to "
                "within a vanishing relative error, not "
                "exactly. The Prime Number Theorem "
                "π(x) ~ x/log x is of this form. The weaker "
                "relation f ≍ g (same order of magnitude) "
                "only traps the ratio between two positive "
                "constants — Chebyshev's bounds give θ(x) ≍ x, "
                "which is strictly weaker than θ(x) ~ x. Lean "
                "writes Asymptotics.IsEquivalent Filter.atTop.",
     "convention_note": "",
     "example": {"text": "π(⌊x⌋₊) ~[atTop] x / log x",
                 "theorem_id": "MN-THM-000041",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "Λ(n)", "key": "Λ", "also_covers": [],
     "name": "Lambda — von Mangoldt function",
     "read_aloud": "capital lambda of n",
     "meaning": "Λ(n) = log p when n = p^k is a prime power, and "
                "0 otherwise. It weights prime powers cleanly so "
                "prime-counting sums link directly to the "
                "logarithmic derivative −ζ′(s)/ζ(s). Lean writes "
                "ArithmeticFunction.vonMangoldt, notation Λ.",
     "convention_note": "",
     "example": {"text": "Λ(n)", "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "E", "symbol": "λ", "key": "λ", "also_covers": [],
     "name": "Lambda — eigenvalue scalar",
     "read_aloud": "lambda",
     "meaning": "λ is a scalar (a plain number) naming an "
                "eigenvalue: a nonzero vector v with "
                "A × v = λ • v is only stretched by λ, never "
                "turned. For a Hermitian matrix every such λ "
                "is real. Not the von Mangoldt Λ(n) — case "
                "and context separate them.",
     "convention_note": "",
     "example": {"text": "λ • v", "theorem_id": "MN-THM-000068",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "θ(x)", "key": "θ(x)",
     "also_covers": ["Chebyshev.theta"],
     "name": "Chebyshev theta function",
     "read_aloud": "theta of x",
     "meaning": "θ(x) adds up log p over every prime p ≤ x: "
                "θ(x) = Σ_{p≤x} log p. It weighs the primes "
                "logarithmically, so θ(x) ≈ x says the primes "
                "up to x carry total logarithmic weight x. Not "
                "the angle θ — same letter, different job; the "
                "(x) and the prime sum give it away. Lean "
                "writes Chebyshev.theta, notation θ.",
     "convention_note": "",
     "example": {"text": "θ(x)", "theorem_id": "MN-THM-000039",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "ψ(x)", "key": "ψ",
     "also_covers": ["Chebyshev.psi"],
     "name": "Chebyshev psi function",
     "read_aloud": "psi of x",
     "meaning": "ψ(x) adds up Λ(n) over every n ≤ x: "
                "ψ(x) = Σ_{n≤x} Λ(n), so prime powers count "
                "too (ψ(x) − θ(x) is exactly the prime-square, "
                "prime-cube, … contribution). e^{ψ(x)} is "
                "lcm(1, …, ⌊x⌋). Lean writes Chebyshev.psi, "
                "notation ψ.",
     "convention_note": "",
     "example": {"text": "ψ(x)", "theorem_id": "MN-THM-000039",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "π(x)", "key": "π(x)",
     "also_covers": ["Nat.primeCounting"],
     "name": "Prime-counting function",
     "read_aloud": "pi of x",
     "meaning": "π(x) counts the primes up to x: π(10) = 4 "
                "(2, 3, 5, 7). It is NOT the circle constant "
                "π ≈ 3.14159… — the (x) marks it as a counting "
                "function of x, and the two never appear in "
                "the same breath without the context making "
                "the meaning plain. Lean writes "
                "Nat.primeCounting, notation π.",
     "convention_note": "",
     "example": {"text": "π(x)", "theorem_id": "MN-THM-000039",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "∏′", "key": "∏′",
     "also_covers": ["tprod"],
     "name": "Infinite product",
     "read_aloud": "the product over all …",
     "meaning": "∏′ multiplies infinitely many factors: "
                "∏′_p (1 − p^{−s})^{−1} is the limit of the "
                "finite products over primes p ≤ N as N grows. "
                "The prime mark (′) is the tell that the "
                "product is infinite. Lean writes tprod, "
                "notation ∏′.",
     "convention_note": "",
     "example": {"text": "∏′", "theorem_id": "MN-THM-000036",
                 "occurrence": "model"}},
    {"category": "E", "symbol": "HasSum", "key": "HasSum",
     "also_covers": [],
     "name": "HasSum (Lean)",
     "read_aloud": "has sum",
     "meaning": "HasSum f a means the infinite sum of f's "
                "terms converges to a: the partial sums over "
                "ever larger finite sets settle on a. It is "
                "the exact Lean form of Σ f = a, strong "
                "enough to name the value, not just claim "
                "convergence (that weaker claim is Summable).",
     "convention_note": "",
     "example": {"text": "HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2)",
                 "theorem_id": "MN-THM-000037",
                 "occurrence": "model"}},
    {"category": "E", "symbol": "HasProd", "key": "HasProd",
     "also_covers": [],
     "name": "HasProd (Lean)",
     "read_aloud": "has product",
     "meaning": "HasProd f a means the infinite product of "
                "f's factors converges to a: the finite "
                "partial products settle on a. The product "
                "analogue of HasSum — Euler's product is "
                "HasProd (fun p ↦ (1 − p^{−s})^{−1}) (ζ s) "
                "for Re s > 1.",
     "convention_note": "",
     "example": {"text": "HasProd (fun p : Nat.Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹)",
                 "theorem_id": "MN-THM-000036",
                 "occurrence": "model"}},
    {"category": "E", "symbol": "Re(s)", "key": "Re(",
     "also_covers": ["s.re"],
     "name": "Real part of a complex number",
     "read_aloud": "the real part of s",
     "meaning": "For s = σ + it with σ, t ∈ ℝ, Re(s) = σ (Lean: "
                "s.re). The critical strip is 0 < Re(s) < 1 and "
                "the critical line is Re(s) = 1/2.",
     "convention_note": "",
     "example": {"text": "s.re = 1 / 2", "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "σ", "key": "σ",
     "also_covers": [],
     "name": "Sigma — sum of divisors σ(n)",
     "read_aloud": "sigma (of n)",
     "meaning": "σ(n) is the sum of all positive divisors of n "
                "(including 1 and n itself). Robin's inequality "
                "σ(n) < e^γ n ln ln n, for n > 5040, is "
                "equivalent to the Riemann Hypothesis — now "
                "that RH is proved, the inequality holds "
                "unconditionally.",
     "convention_note": "σ(5040) = 19344 is the last failure "
                        "of Robin's inequality; σ(5041) = 5113 "
                        "satisfies it.",
     "example": {"text": "σ(n) is the sum of divisors",
                 "theorem_id": "MN-THM-000032",
                 "occurrence": "model"}},
    {"category": "D", "symbol": "θ", "key": "θ", "also_covers": ["cos"],
     "name": "Theta — an angle; cos",
     "read_aloud": "theta; cosine of theta",
     "meaning": "θ is the usual variable name for an angle. cos θ "
                "is its cosine; Cauchy–Schwarz says the cosine "
                "formula ⟨u, v⟩/(‖u‖‖v‖) can never exceed 1.",
     "convention_note": "",
     "example": {"text": "cos θ = ⟨u, v⟩/(‖u‖‖v‖)",
                 "theorem_id": "MN-THM-000021", "occurrence": "model"}},
    {"category": "D", "symbol": "γ", "key": "γ", "also_covers": [],
     "name": "Gamma — Euler–Mascheroni constant",
     "read_aloud": "gamma",
     "meaning": "The constant γ ≈ 0.577 that the harmonic sums "
                "overshoot ln(k+1) by. It appears in a cautionary "
                "note, not in any admitted statement.",
     "convention_note": "",
     "example": {"text": "Euler–Mascheroni constant γ ≈ 0.577",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    {"category": "D", "symbol": "!", "key": "!", "also_covers": ["Nat.factorial"],
     "name": "Factorial", "read_aloud": "n factorial",
     "meaning": "n! = 1 × 2 × … × n, the product of all whole "
                "numbers from 1 to n. By definition 0! = 1 (the "
                "empty product). Lean writes Nat.factorial n.",
     "convention_note": "",
     "example": {"text": "(n − 1)! ≡ −1 (mod n)",
                 "theorem_id": "MN-THM-000017", "occurrence": "model"}},
    {"category": "D", "symbol": "∑", "key": "∑", "also_covers": ["Finset.range"],
     "name": "Summation (Lean form)", "read_aloud": "the sum of",
     "meaning": "Adds a family of terms: ∑ i ∈ Finset.range n, x ^ i "
                "adds x^i for i = 0, …, n−1 (Finset.range n is "
                "{0, …, n−1}). The index and its range sit under "
                "and beside the sign.",
     "convention_note": "",
     "example": {"text": "∑ i ∈ Finset.range n, x ^ i = (x ^ n - 1) / (x - 1)",
                 "theorem_id": "MN-THM-000010", "occurrence": "model"}},
    {"category": "D", "symbol": "Σ", "key": "Σ", "also_covers": [],
     "name": "Summation (prose form)", "read_aloud": "the sum of",
     "meaning": "The same summation as ∑, typeset with a capital "
                "sigma and subscript limits in prose: Σₖ₌₀ⁿ adds the "
                "terms for k = 0 to n. MATHNET prose uses Σ; Lean "
                "statements use ∑.",
     "convention_note": "",
     "example": {"text": "Σₖ₌₀ⁿ (n choose k) xⁿ⁻ᵏ yᵏ",
                 "theorem_id": "MN-THM-000012", "occurrence": "model"}},
    {"category": "D", "symbol": "∏", "key": "∏", "also_covers": [],
     "name": "Product", "read_aloud": "the product of",
     "meaning": "Multiplies a family of terms together, as ∑ adds "
                "them. Euler's proof multiplies all coprime residues "
                "at once: ∏rᵢ. (The Fundamental Theorem of Arithmetic "
                "writes its products as p₁···pᵣ and, in Lean, as "
                "List.prod.)",
     "convention_note": "",
     "example": {"text": "∏(arᵢ) ≡ ∏rᵢ (mod n)",
                 "theorem_id": "MN-THM-000019", "occurrence": "model"}},
    {"category": "D", "symbol": "List.prod / primeFactorsList",
     "key": "List.prod", "also_covers": ["Nat.primeFactorsList",
                                         "List.Perm"],
     "name": "List product & prime factor list (Lean)",
     "read_aloud": "the product of the list / the prime factors list",
     "meaning": "List.prod l multiplies every entry of the list l. "
                "Nat.primeFactorsList n is n's canonical list of "
                "prime factors; List.Perm says two lists hold the "
                "same entries in some order — Lean's way of stating "
                "“unique up to order” for factorisation.",
     "convention_note": "",
     "example": {"text": "List.prod l = n → (∀ p ∈ l, Nat.Prime p) → List.Perm l (Nat.primeFactorsList n)",
                 "theorem_id": "MN-THM-000005", "occurrence": "model"}},
    {"category": "D", "symbol": "∞", "key": "∞", "also_covers": [],
     "name": "Infinity", "read_aloud": "infinity",
     "meaning": "Unbounded growth, not a real number: “∑ₙ₌₁^∞ 1/n” "
                "means keep adding forever, and “H_N grows without "
                "bound” means the partial sums pass every ceiling. "
                "Infinity cannot be plugged into ordinary arithmetic.",
     "convention_note": "",
     "example": {"text": "∑ₙ₌₁^∞ 1/n = 1 + 1/2 + 1/3 + 1/4 + … diverges",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    {"category": "D", "symbol": "|x|", "key": "|x|",
     "also_covers": ["Fintype.card"],
     "name": "Absolute value / size",
     "read_aloud": "the absolute value of x / the size of S",
     "meaning": "For a number, |x| is its distance from 0 (|-3| = 3). "
                "For a finite set, |S| is its number of elements — "
                "Lean's Fintype.card. Context tells the two apart: "
                "|r'−r| is a distance, |β| < |α| compares sizes.",
     "convention_note": "",
     "example": {"text": "|r'−r| < n",
                 "theorem_id": "MN-THM-000023", "occurrence": "model"}},
    {"category": "D", "symbol": "⌊x⌋", "key": "⌊", "also_covers": ["⌋"],
     "name": "Floor", "read_aloud": "the floor of x",
     "meaning": "The greatest integer ≤ x: ⌊3.7⌋ = 3, ⌊−1.2⌋ = −2. "
                "MATHNET's Archimedean computer check writes this "
                "as floor(x) and uses floor(x)+1 as the least integer "
                "strictly above x; the bracket symbol itself does "
                "not appear in current statements.",
     "convention_note": _GENERAL,
     "example": {"text": "⌊3.7⌋ = 3",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "D", "symbol": "⌈x⌉", "key": "⌈", "also_covers": ["⌉"],
     "name": "Ceiling", "read_aloud": "the ceiling of x",
     "meaning": "The least integer ≥ x: ⌈3.2⌉ = 4. The Cauchy-route "
                "proof of Completeness uses ⌈ε⁻¹⌉ — the first whole "
                "number at or beyond 1/ε.",
     "convention_note": "",
     "example": {"text": "j, k ≥ ⌈ε⁻¹⌉",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "D", "symbol": "gcd(a, b)", "key": "gcd",
     "also_covers": ["Int.gcd", "Coprime"],
     "name": "Greatest common divisor",
     "read_aloud": "g-c-d of a and b",
     "meaning": "The largest positive integer dividing both a and b. "
                "a and b are coprime when gcd(a, b) = 1 (Lean: "
                "Nat.Coprime). In Lean/Mathlib gcd(0, 0) = 0 by "
                "definition.",
     "convention_note": "",
     "example": {"text": "a·x + b·y = gcd(a, b)",
                 "theorem_id": "MN-THM-000007", "occurrence": "model"}},
    {"category": "D", "symbol": "(mod n) / [MOD n]", "key": "[MOD",
     "also_covers": ["(mod "],
     "name": "Modulo", "read_aloud": "mod n",
     "meaning": "“a ≡ b (mod n)” compares remainders after division "
                "by n. Lean writes the same congruence [MOD n]. "
                "“x mod m” on its own means the remainder of x on "
                "division by m.",
     "convention_note": "",
     "example": {"text": "x ^ Nat.totient n ≡ 1 [MOD n]",
                 "theorem_id": "MN-THM-000019", "occurrence": "model"}},
    {"category": "D", "symbol": "φ(n)", "key": "φ",
     "also_covers": ["Nat.totient"],
     "name": "Euler's totient (and φ as an index map)",
     "read_aloud": "phi of n",
     "meaning": "φ(n) counts the integers from 1 to n that share no "
                "factor > 1 with n: φ(10) = 4 (1, 3, 7, 9). "
                "Warning: φ is also used as a plain variable name — "
                "in Bolzano–Weierstrass, φ : ℕ → ℕ is the index map "
                "picking a subsequence. The (n) after φ signals the "
                "totient.",
     "convention_note": "",
     "example": {"text": "φ(10) = 4",
                 "theorem_id": "MN-THM-000019", "occurrence": "model"}},
    {"category": "D", "symbol": "(n choose k)", "key": "choose",
     "also_covers": ["n.choose"],
     "name": "Binomial coefficient", "read_aloud": "n choose k",
     "meaning": "The number of ways to choose k of n factors: "
                "(n choose k) = n! / (k!(n−k)!). It is the "
                "coefficient of xᵏyⁿ⁻ᵏ in (x + y)ⁿ. Lean writes "
                "n.choose k.",
     "convention_note": "",
     "example": {"text": "(n choose k) = n! / (k!(n−k)!)",
                 "theorem_id": "MN-THM-000012", "occurrence": "model"}},
    {"category": "D", "symbol": "±", "key": "±", "also_covers": [],
     "name": "Plus-or-minus", "read_aloud": "plus or minus",
     "meaning": "Both signs at once: 1±√−5 stands for the two "
                "numbers 1+√−5 and 1−√−5 (the Fundamental Theorem's "
                "cautionary example of a ring where factorisation is "
                "not unique).",
     "convention_note": "",
     "example": {"text": "1±√−5",
                 "theorem_id": "MN-THM-000005", "occurrence": "model"}},
    {"category": "D", "symbol": "°", "key": "°", "also_covers": [],
     "name": "Degrees", "read_aloud": "degrees",
     "meaning": "Angle measure in degrees: a straight angle is "
                "180°, a right angle 90°. π radians = 180°.",
     "convention_note": "",
     "example": {"text": "50°, 60° and 70°",
                 "theorem_id": "MN-THM-000009", "occurrence": "model"}},
    {"category": "D", "symbol": "′", "key": "′", "also_covers": [],
     "name": "Prime mark (another value; derivative)",
     "read_aloud": "x prime",
     "meaning": "In MATHNET's current proofs x′ means “another value "
                "of the same kind” (a second solution x′ alongside "
                "x). In calculus f′ means the derivative of f — that "
                "sense arrives with the Cycle 23 analysis theorems; "
                "the surrounding words always say which is meant.",
     "convention_note": "",
     "example": {"text": "If x and x′ both work",
                 "theorem_id": "MN-THM-000018", "occurrence": "model"}},
    {"category": "D", "symbol": "∫", "key": "∫", "also_covers": ["ln"],
     "name": "Integral; ln (natural logarithm)",
     "read_aloud": "the integral of … / log",
     "meaning": "∫_1^{k+1} dx/x is the area under the curve y = 1/x "
                "from 1 to k+1. That area equals ln(k+1), the "
                "natural logarithm. The harmonic series beats this "
                "area, so its sums outgrow ln(k+1) and diverge. "
                "The interval form ∫ x in a..b, f x is the signed "
                "area under f between a and b — the accumulation "
                "the Fundamental Theorem of Calculus "
                "differentiates and evaluates.",
     "convention_note": "",
     "example": {"text": "∫_1^{k+1} dx/x = ln(k+1)",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    {"category": "D", "symbol": "½", "key": "½", "also_covers": [],
     "name": "One half (vulgar fraction)",
     "read_aloud": "one half",
     "meaning": "The single-character fraction ½ = 1/2. It appears "
                "in Lagrange's identity, the sum-of-squares form "
                "behind Cauchy–Schwarz: the gap ‖u‖²‖v‖² − (u·v)² "
                "equals ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)².",
     "convention_note": "",
     "example": {"text": "‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)²",
                 "theorem_id": "MN-THM-000021", "occurrence": "model"}},
    {"category": "D", "symbol": "…", "key": "…", "also_covers": ["⋯"],
     "name": "Ellipsis (and so on)", "read_aloud": "dot dot dot",
     "meaning": "“And so on in the same pattern”: p₁, …, pₙ is the "
                "list from p₁ to pₙ; 1 + 1/2 + 1/3 + … continues "
                "forever. The midline form ⋯ does the same job "
                "between products.",
     "convention_note": "",
     "example": {"text": "1 + 1/2 + 1/3 + 1/4 + …",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    # ---------------- E. Functions, Analysis, Geometry & Proof Endings ----------------
    {"category": "E", "symbol": "f : A → B", "key": "f :",
     "also_covers": ["→ ℝ", "→ Set"],
     "name": "Function signature", "read_aloud": "f maps A to B",
     "meaning": "f is a rule assigning each input in the domain A a "
                "single output in the codomain B. “x : ℕ → ℝ” is a "
                "sequence: it assigns a real number x n to each "
                "natural n.",
     "convention_note": "",
     "example": {"text": "f : α → Set α",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "E", "symbol": "↦", "key": "↦", "also_covers": [],
     "name": "Maps-to", "read_aloud": "maps to",
     "meaning": "Shows what a function does to one specific input: "
                "x ↦ (x mod m, x mod n) sends each x to its pair of "
                "remainders. The arrow → describes the whole "
                "function; ↦ follows a single input.",
     "convention_note": "",
     "example": {"text": "x ↦ (x mod m, x mod n)",
                 "theorem_id": "MN-THM-000018", "occurrence": "model"}},
    {"category": "E", "symbol": "∘", "key": "∘", "also_covers": [],
     "name": "Composition", "read_aloud": "composed with",
     "meaning": "(x ∘ φ)(k) = x(φ(k)): apply φ first, then x. A "
                "subsequence is a composition — φ picks the indices, "
                "x supplies the terms.",
     "convention_note": "",
     "example": {"text": "Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)",
                 "theorem_id": "MN-THM-000026", "occurrence": "model"}},
    {"category": "E", "symbol": "→ (limit)", "key": "→ 0",
     "also_covers": ["→ ∞"],
     "name": "Tends to (limit arrow)",
     "read_aloud": "tends to / converges to",
     "meaning": "“1/n → 0” means the values 1/n approach 0 "
                "arbitrarily closely as n grows. The same arrow "
                "means implication between statements and functions "
                "between types — what stands on each side tells you "
                "which reading applies.",
     "convention_note": "",
     "example": {"text": "1/n → 0",
                 "theorem_id": "MN-THM-000025", "occurrence": "model"}},
    {"category": "E", "symbol": "lim", "key": "lim", "also_covers": [],
     "name": "Limit (classical notation)",
     "read_aloud": "the limit of",
     "meaning": "“lim xₙ = c” is the classical way to write that "
                "xₙ converges to c. MATHNET's statements write the "
                "same idea as xₙ → c in prose and Filter.Tendsto in "
                "Lean; you meet lim in ancestry descriptions of "
                "Cauchy-sequence constructions.",
     "convention_note": "",
     "example": {"text": "lim g = lim h = L forces lim f = L",
                 "theorem_id": "MN-THM-000030", "occurrence": "model"}},
    {"category": "E", "symbol": "Tendsto / nhds", "key": "Tendsto",
     "also_covers": ["nhds", "Filter.atTop"],
     "name": "Convergence (Lean: Filter.Tendsto, nhds)",
     "read_aloud": "tends to … within the neighbourhoods of a",
     "meaning": "Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) is "
                "Lean's exact form of “the subsequence x ∘ φ "
                "converges to a”: Filter.atTop means “as the index "
                "grows without bound” and nhds a is the collection "
                "of neighbourhoods of a (Mathlib also prints nhds "
                "as 𝓝).",
     "convention_note": "",
     "example": {"text": "Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)",
                 "theorem_id": "MN-THM-000026", "occurrence": "model"}},
    {"category": "E", "symbol": "𝓝", "key": "𝓝", "also_covers": [],
     "name": "Neighbourhood filter (Mathlib printing)",
     "read_aloud": "nhds",
     "meaning": "Mathlib's documentation prints nhds a as 𝓝 a. "
                "MATHNET's Lean source spells it nhds; the two are "
                "the same object.",
     "convention_note": _GENERAL,
     "example": {"text": "𝓝 a",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "ε", "key": "ε", "also_covers": [],
     "name": "Epsilon — a small tolerance", "read_aloud": "epsilon",
     "meaning": "The standard name for a small positive tolerance "
                "that makes “arbitrarily close” exact: 1/n < ε says "
                "the term 1/n is within ε of 0. Given any ε > 0, a "
                "large enough n achieves it — that is convergence.",
     "convention_note": "",
     "example": {"text": "1/n < ε",
                 "theorem_id": "MN-THM-000025", "occurrence": "model"}},
    {"category": "E", "symbol": "ξ", "key": "ξ", "also_covers": [],
     "name": "Xi (unknown intermediate point)", "read_aloud": "xi",
     "meaning": "A point asserted to exist strictly between two endpoints, "
                "as in Taylor's theorem: the remainder is evaluated at "
                "some ξ between a and x, without saying exactly where.",
     "convention_note": "",
     "example": {"text": "f⁽ⁿ⁺¹⁾(ξ)(x−a)ⁿ⁺¹/(n+1)!",
                 "theorem_id": "MN-THM-000047", "occurrence": "model"}},
    {"category": "E", "symbol": "δ", "key": "δ", "also_covers": [],
     "name": "Delta — an input tolerance", "read_aloud": "delta",
     "meaning": "The partner of ε: in ε–δ continuity, δ is how "
                "close inputs must stay so outputs stay within ε. "
                "In the IVT proof, c − δ is a point a δ-step left "
                "of the crossing point c.",
     "convention_note": "",
     "example": {"text": "points of S stay below c − δ",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "sup", "key": "sup", "also_covers": [],
     "name": "Supremum (least upper bound)", "read_aloud": "sup",
     "meaning": "The smallest number that is ≥ every member of the "
                "set: the tightest ceiling. A supremum need not "
                "belong to the set — sup{x : x < 2} = 2, but 2 is "
                "not in the set. That is the difference from max.",
     "convention_note": "",
     "example": {"text": "c = sup{x ∈ [a,b] : f(x) < s}",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "IsLUB", "key": "IsLUB",
     "also_covers": [],
     "name": "Is a least upper bound (Lean)",
     "read_aloud": "is L-U-B",
     "meaning": "IsLUB s x is Lean's predicate “x is a least upper "
                "bound of s” — x = sup s, stated as a property to "
                "prove rather than a value to compute.",
     "convention_note": "",
     "example": {"text": "∃ x, IsLUB s x",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "E", "symbol": "BddAbove / Nonempty",
     "key": "BddAbove", "also_covers": ["Nonempty"],
     "name": "Bounded above; non-empty (Lean)",
     "read_aloud": "bounded above; nonempty",
     "meaning": "BddAbove s means s has at least one upper bound "
                "(some ceiling at or above every member). "
                "s.Nonempty means s has at least one member. "
                "Completeness needs both: a non-empty, bounded-above "
                "set of reals always has a supremum.",
     "convention_note": "",
     "example": {"text": "s.Nonempty → BddAbove s → ∃ x, IsLUB s x",
                 "theorem_id": "MN-THM-000024", "occurrence": "model"}},
    {"category": "E", "symbol": "inf", "key": "inf", "also_covers": [],
     "name": "Infimum (greatest lower bound)",
     "read_aloud": "inf",
     "meaning": "The mirror of sup: the largest number that is ≤ "
                "every member of the set — the tightest floor. Like "
                "sup, it need not belong to the set. MATHNET states "
                "completeness with sup; inf is the dual notion you "
                "will meet in analysis texts.",
     "convention_note": _GENERAL,
     "example": {"text": "inf{1/n : n ≥ 1} = 0",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "max / min", "key": "max",
     "also_covers": ["min"],
     "name": "Maximum / minimum",
     "read_aloud": "max / min",
     "meaning": "The largest (max) or smallest (min) member — it "
                "must belong to the set, unlike sup/inf. A finite "
                "set's sup equals its max; an open interval like "
                "(0, 1) has sup 1 but no max. min(b, c + δ) means "
                "whichever of the two is smaller.",
     "convention_note": "",
     "example": {"text": "min(b, c + δ)",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "[a, b] / Set.Icc", "key": "Set.Icc",
     "also_covers": ["[a, b]", "[a,b]"],
     "name": "Closed interval",
     "read_aloud": "the closed interval a to b",
     "meaning": "All reals from a to b, endpoints included. Lean "
                "writes it Set.Icc a b (Icc: Interval Closed "
                "Closed). The IVT lives on [a, b]: continuity there "
                "forces every intermediate value to occur.",
     "convention_note": "",
     "example": {"text": "f is continuous on the closed interval [a, b]",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "(a, b) / Set.Ioo", "key": "Set.Ioo",
     "also_covers": ["(0, 1)", "(c − δ, c]"],
     "name": "Open and half-open intervals",
     "read_aloud": "the open interval a to b",
     "meaning": "(a, b) is all reals strictly between a and b, "
                "endpoints excluded (Lean: Set.Ioo a b). Mixed "
                "forms include one end: (c − δ, c] excludes c − δ "
                "but includes c. Rolle's theorem and the Mean Value "
                "Theorem (Cycle 23) state their conclusions inside "
                "(a, b).",
     "convention_note": "",
     "example": {"text": "S ∩ (c−δ, c] = ∅",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "ContinuousOn", "key": "ContinuousOn",
     "also_covers": [],
     "name": "Continuous on a set (Lean)",
     "read_aloud": "continuous on",
     "meaning": "ContinuousOn f (Set.Icc a b) says f has no jumps "
                "on [a, b]: small changes in input give small "
                "changes in output (the ε–δ idea). It is the IVT's "
                "key hypothesis.",
     "convention_note": "",
     "example": {"text": "ContinuousOn f (Set.Icc a b)",
                 "theorem_id": "MN-THM-000016", "occurrence": "model"}},
    {"category": "E", "symbol": "StrictMono", "key": "StrictMono",
     "also_covers": [],
     "name": "Strictly increasing (Lean)",
     "read_aloud": "strictly monotone",
     "meaning": "StrictMono φ means φ preserves strict order: "
                "bigger inputs give bigger outputs. A subsequence "
                "index map must be StrictMono so the picked terms "
                "stay in order and keep advancing.",
     "convention_note": "",
     "example": {"text": "StrictMono φ ∧ Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)",
                 "theorem_id": "MN-THM-000026", "occurrence": "model"}},
    {"category": "E", "symbol": "Summable", "key": "Summable",
     "also_covers": [],
     "name": "Summable (Lean)", "read_aloud": "summable",
     "meaning": "Summable f means the infinite sum of f's terms "
                "converges to a finite total. The harmonic series "
                "fails it: ¬ Summable (fun n => 1 / n) — its partial "
                "sums grow without bound.",
     "convention_note": "",
     "example": {"text": "¬ Summable (fun n => 1 / n : ℕ → ℝ)",
                 "theorem_id": "MN-THM-000014", "occurrence": "model"}},
    {"category": "E", "symbol": "Irrational", "key": "Irrational",
     "also_covers": [],
     "name": "Irrational (Lean)", "read_aloud": "irrational",
     "meaning": "Irrational x means x is not rational: no fraction "
                "equals it. Lean defines it directly as “there is "
                "no rational q with x = q”.",
     "convention_note": "",
     "example": {"text": "Irrational (Real.sqrt 2)",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "E", "symbol": "Nat.Prime / Nat.find",
     "key": "Nat.Prime", "also_covers": ["Nat.find"],
     "name": "Prime predicate; least witness (Lean)",
     "read_aloud": "Nat prime; Nat find",
     "meaning": "Nat.Prime p is Lean's predicate “p is prime”. "
                "Nat.find turns “s is non-empty” into a concrete "
                "least element of s — the Well-Ordering Principle "
                "made computational (Nat.find_spec says the result "
                "lies in s; Nat.find_min' says nothing in s is "
                "smaller).",
     "convention_note": "",
     "example": {"text": "⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩",
                 "theorem_id": "MN-THM-000022", "occurrence": "model"}},
    {"category": "E", "symbol": "Function.Surjective",
     "key": "Function.Surjective", "also_covers": [],
     "name": "Surjective (onto) (Lean)",
     "read_aloud": "surjective",
     "meaning": "Function.Surjective f means f reaches every "
                "possible output: nothing in the codomain is "
                "missed. Cantor's theorem is that no f : α → Set α "
                "is surjective — the diagonal set is always missed.",
     "convention_note": "",
     "example": {"text": "¬ Function.Surjective f",
                 "theorem_id": "MN-THM-000013", "occurrence": "model"}},
    {"category": "E", "symbol": "deriv f / f′", "key": "deriv",
     "also_covers": ["f′", "HasDerivAt"],
     "name": "Derivative",
     "read_aloud": "the derivative of f / f prime",
     "meaning": "deriv f x (also written f′(x)) is the slope of f "
                "at x: the limit of (f(x+h) − f(x))/h as h → 0. "
                "HasDerivAt f (f′ c) c is Lean's exact predicate "
                "that f has derivative f′(c) at c. Rolle's theorem "
                "finds a point where f′(c) = 0; the Mean Value "
                "Theorem matches f′(c) to the average slope.",
     "convention_note": "",
     "example": {"text": "∃ c ∈ Set.Ioo a b, f' c = 0",
                 "theorem_id": "MN-THM-000028", "occurrence": "model"}},
    {"category": "E", "symbol": "IsMaxOn / IsMinOn",
     "key": "IsMaxOn", "also_covers": ["IsMinOn"],
     "name": "Attains a maximum / minimum (Lean)",
     "read_aloud": "is max on / is min on",
     "meaning": "IsMaxOn f s a means f(a) is at least f(x) for "
                "every x in s: f attains its largest value on s at a "
                "(IsMinOn is the minimum). The Extreme Value Theorem "
                "says a continuous f on [a, b] attains both a max "
                "and a min — unlike (0, 1), where sup 1 is never "
                "reached.",
     "convention_note": "",
     "example": {"text": "IsMaxOn f (Set.Icc a b) x",
                 "theorem_id": "MN-THM-000031", "occurrence": "model"}},
    {"category": "E", "symbol": "∠", "key": "∠",
     "also_covers": ["EuclideanGeometry.angle"],
     "name": "Angle",
     "read_aloud": "angle",
     "meaning": "∠ABC is the angle at B formed by A–B–C. MATHNET "
                "writes angles in words (“right angle”, 180°) and, "
                "in Lean, as EuclideanGeometry.angle p₁ p₂ p₃ = "
                "Real.pi / 2 for a right angle; the ∠ symbol itself "
                "does not appear in current statements.",
     "convention_note": _GENERAL,
     "example": {"text": "∠ABC",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "△", "key": "△", "also_covers": [],
     "name": "Triangle",
     "read_aloud": "triangle",
     "meaning": "△ABC is the triangle with corners A, B, C. "
                "MATHNET writes “triangle ABC” in words.",
     "convention_note": _GENERAL,
     "example": {"text": "△ABC",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "⊥", "key": "⊥", "also_covers": [],
     "name": "Perpendicular",
     "read_aloud": "perpendicular to",
     "meaning": "Two lines or sides meeting at a right angle. "
                "MATHNET expresses this as “right angle” in prose "
                "and angle = Real.pi / 2 in Lean.",
     "convention_note": _GENERAL,
     "example": {"text": "AB ⊥ BC",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "∥", "key": "∥", "also_covers": [],
     "name": "Parallel",
     "read_aloud": "parallel to",
     "meaning": "Two lines in the same plane that never meet. The "
                "angle-sum proof draws a line through C parallel "
                "to the base AB — in words, without the symbol.",
     "convention_note": _GENERAL,
     "example": {"text": "DE ∥ AB",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "⟨u, v⟩", "key": "⟨", "also_covers": ["⟩"],
     "name": "Inner product (and Lean pairs)",
     "read_aloud": "inner product of u and v",
     "meaning": "⟨u, v⟩ measures how much two vectors overlap — "
                "the generalised dot product (Σuᵢvᵢ for lists of "
                "numbers). Caution: in Lean code ⟨x, y⟩ also builds "
                "an ordinary pair/tuple. In Cauchy–Schwarz it is "
                "the inner product; in “⟨Nat.find hs, …⟩” it is a "
                "pair being assembled. Context decides.",
     "convention_note": "",
     "example": {"text": "|⟨u, v⟩| ≤ ‖u‖·‖v‖",
                 "theorem_id": "MN-THM-000021", "occurrence": "model"}},
    {"category": "E", "symbol": "‖u‖", "key": "‖", "also_covers": [],
     "name": "Norm (length)",
     "read_aloud": "the norm of u",
     "meaning": "The length of a vector: ‖u‖ = √⟨u, u⟩. Double "
                "bars are lengths; single bars |x| are absolute "
                "values or sizes.",
     "convention_note": "",
     "example": {"text": "|⟨u, v⟩| ≤ ‖u‖·‖v‖",
                 "theorem_id": "MN-THM-000021", "occurrence": "model"}},
    {"category": "E", "symbol": "dist", "key": "dist", "also_covers": [],
     "name": "Distance (Lean)", "read_aloud": "distance",
     "meaning": "dist p₁ p₃ is the distance between points p₁ and "
                "p₃. Pythagoras in Lean equates squared distances: "
                "dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ "
                "+ dist p₃ p₂ * dist p₃ p₂ exactly when the angle "
                "at p₂ is a right angle.",
     "convention_note": "",
     "example": {"text": "dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂",
                 "theorem_id": "MN-THM-000004", "occurrence": "model"}},
    {"category": "E", "symbol": "∎", "key": "∎", "also_covers": [],
     "name": "End-of-proof mark",
     "read_aloud": "Q-E-D / end of proof",
     "meaning": "Signals the proof is complete — the tombstone. It "
                "closes MATHNET's structured proof steps and journey "
                "levels. Q.E.D. (Quod Erat Demonstrandum, “which "
                "was to be demonstrated”) is the same sign-off in "
                "words.",
     "convention_note": "",
     "example": {"text": "No such fraction exists, and √2 is irrational. ∎",
                 "theorem_id": "MN-THM-000002", "occurrence": "model"}},
    {"category": "E", "symbol": "□ / Q.E.D.", "key": "□",
     "also_covers": ["Q.E.D."],
     "name": "Hollow tombstone; Q.E.D.",
     "read_aloud": "Q-E-D",
     "meaning": "The hollow square □ and the letters Q.E.D. are "
                "the classical end-of-proof marks. MATHNET uses the "
                "filled ∎ instead.",
     "convention_note": _GENERAL,
     "example": {"text": "…therefore √2 is irrational. □",
                 "theorem_id": None, "occurrence": "general"}},
    {"category": "E", "symbol": "✓", "key": "✓", "also_covers": [],
     "name": "Checked tick",
     "read_aloud": "checked",
     "meaning": "A step-local “this checks out” mark inside worked "
                "examples (for instance a base case verified by "
                "direct computation). It is punctuation for the "
                "reader, not part of any statement.",
     "convention_note": "",
     "example": {"text": "1 × 2 / 2 = 1. ✓",
                 "theorem_id": "MN-THM-000003", "occurrence": "model"}},
]

STRUCTURAL_TERMS = [
    {"term": "Axiom",
     "definition": "A foundational starting assumption accepted "
                   "without proof inside a system — the ground rules "
                   "every proof in that system may use for free.",
     "mathnet_note": "In MATHNET you meet axioms as the Lean axiom "
                     "lists in the Formal tab: most proofs rest only "
                     "on propext, Classical.choice and Quot.sound (or "
                     "a subset; a few use none). Completeness is "
                     "proved from Dedekind cuts here; in synthetic "
                     "treatments the same property is taken as an "
                     "axiom instead — the record says which.",
     "theorem_id": None},
    {"term": "Definition",
     "definition": "A precise agreement on what a word or symbol "
                   "means. Definitions are neither true nor false — "
                   "they fix the language proofs are written in.",
     "mathnet_note": "MATHNET's prime-number definition: “A whole "
                     "number greater than 1 whose only divisors are "
                     "1 and itself.” Silver concept nodes in the graph "
                     "are definitions and methods.",
     "theorem_id": None},
    {"term": "Theorem",
     "definition": "A mathematical statement that has been proved "
                   "logically from axioms, definitions and earlier "
                   "theorems.",
     "mathnet_note": "Every cyan node is a theorem with an "
                     "inspectable evidence trail (Part 1).",
     "theorem_id": None},
    {"term": "Lemma",
     "definition": "A proved helper statement whose main job is to "
                   "support a larger theorem.",
     "mathnet_note": "Euclid's Lemma (MN-THM-000006) is the key "
                     "stepping stone to the Fundamental Theorem of "
                     "Arithmetic (MN-THM-000005): the FTA record lists "
                     "it as a direct prerequisite.",
     "theorem_id": "MN-THM-000006"},
    {"term": "Corollary",
     "definition": "A proved statement that follows almost "
                   "immediately from a theorem just established.",
     "mathnet_note": "From the Archimedean Property, the two-sided "
                     "bound −m < y < n (Zakon Corollary 1) follows by "
                     "applying the result to −y as well as y.",
     "theorem_id": "MN-THM-000025"},
    {"term": "Proof",
     "definition": "A complete, gap-free chain of logical "
                   "deductions showing that whenever the hypotheses "
                   "hold, the conclusion must follow.",
     "mathnet_note": "Part 3 shows how to build one; the √2 "
                     "walkthrough checks every link.",
     "theorem_id": None},
    {"term": "Counterexample",
     "definition": "A single concrete case showing a claim is "
                   "false. One counterexample disproves a “for all” "
                   "claim outright.",
     "mathnet_note": "Exercise 4 uses 9 = 3 × 3 to kill “every odd "
                     "number > 2 is prime”.",
     "theorem_id": None},
    {"term": "Conjecture",
     "definition": "A mathematical statement believed to be true — "
                   "often supported by examples or computation — "
                   "that has not yet been proved.",
     "mathnet_note": "MATHNET's Established collection contains no "
                     "conjectures: nothing unproved is counted as "
                     "Established. Unrefereed working material lives "
                     "only in the Research Lab, labelled as such.",
     "theorem_id": None},
]

ANATOMY = {
    "theorem_id": "MN-THM-000008",
    "title": "Fermat's Little Theorem",
    "statement_informal": "For any prime p and any integer a not "
                          "divisible by p, a^(p−1) ≡ 1 (mod p) — "
                          "raising a to the power p−1 and dividing "
                          "by p always leaves remainder 1.",
    "statement_formal": "∀ (p : ℕ) [Fact p.Prime] {a : ZMod p}, "
                        "a ≠ 0 → a ^ (p - 1) = 1",
    "quantifiers": "“For any prime p and any integer a …” names the "
                   "objects: a prime p and an integer a. In Lean, "
                   "[Fact p.Prime] carries “p is prime” as an "
                   "instance hypothesis, and a lives in ZMod p, so "
                   "a ≠ 0 there says exactly p ∤ a.",
    "hypotheses": [
        "p is prime.",
        "p does not divide a (p ∤ a; in Lean, a ≠ 0 in ZMod p).",
    ],
    "hypothesis_failures": "If either condition fails, the theorem "
                           "promises nothing. With p = 15 (composite) "
                           "and a = 2, 2^14 leaves remainder 4 on "
                           "division by 15, not 1. With a = 2p, "
                           "a^(p−1) is a multiple of p and leaves "
                           "remainder 0. Neither case contradicts the "
                           "theorem — its hypotheses simply do not "
                           "hold.",
    "conclusion": "a^(p−1) leaves remainder 1 when divided by p. "
                  "Check it: p = 7, a = 2 gives 2^6 = 64 = 9×7 + 1.",
}

TECHNIQUES = [
    {"n": 1, "name": "Direct Proof",
     "idea": "Assume the hypotheses and deduce the conclusion step "
             "by step using algebra, definitions and known theorems.",
     "mathnet": [
         {"theorem_id": "MN-THM-000015",
          "note": "AM–GM: start from (√a − √b)² ≥ 0 (a square is "
                  "never negative), expand, and rearrange."},
         {"theorem_id": "MN-THM-000010",
          "note": "Geometric series: write S = 1 + x + … + xⁿ⁻¹, "
                  "multiply by x, subtract S from xS so the middle "
                  "terms cancel, then divide by (x − 1) — legal "
                  "because x ≠ 1."},
     ]},
    {"n": 2, "name": "Proof by Contradiction (Reductio ad Absurdum)",
     "idea": "Assume the hypotheses hold and the conclusion is "
             "false, then deduce an impossible contradiction (like "
             "1 = 0, or a number both even and odd). The assumption "
             "destroys itself, so the conclusion must be true.",
     "mathnet": [
         {"theorem_id": "MN-THM-000002",
          "note": "Irrationality of √2: a lowest-terms fraction "
                  "forces numerator and denominator both even "
                  "(full walkthrough in 3.3)."},
         {"theorem_id": "MN-THM-000025",
          "note": "Archimedean Property: if every nx stayed ≤ y, "
                  "sup{nx} would have a smaller upper bound "
                  "beneath it — impossible."},
         {"theorem_id": "MN-THM-000001",
          "note": "Infinitude of Primes: Euclid's main route is a "
                  "construction (multiply the listed primes and "
                  "add 1); the textbook contradiction telling — "
                  "“suppose there are only finitely many” — is "
                  "recorded as a variant route."},
     ]},
    {"n": 3, "name": "Mathematical Induction (and Strong Induction)",
     "idea": "Like knocking down an infinite row of dominoes: "
             "prove the base case, then prove the step (if it holds "
             "for k — or, in strong induction, for every m < k — "
             "then it holds for k + 1). Both parts are essential.",
     "mathnet": [
         {"theorem_id": "MN-THM-000003",
          "note": "Sum of the First n Numbers: base n = 1, then add "
                  "k + 1 to both sides."},
         {"theorem_id": "MN-THM-000012",
          "note": "Binomial Theorem (main route): Pascal's rule "
                  "carries the coefficients from n to n + 1."},
         {"theorem_id": "MN-THM-000022",
          "note": "Well-Ordering Principle: strong induction by "
                  "contradiction — if S had no least element, "
                  "every n would stay outside S."},
     ]},
    {"n": 4, "name": "Constructive Proof",
     "idea": "Prove something exists by building it explicitly and "
             "verifying it satisfies every required property.",
     "mathnet": [
         {"theorem_id": "MN-THM-000018",
          "note": "Chinese Remainder Theorem: Bézout gives "
                  "um + vn = 1, and x = a·vn + b·um meets both "
                  "congruences at once."},
         {"theorem_id": "MN-THM-000024",
          "note": "Completeness of ℝ: the supremum is built as "
                  "the union M = ⋃_{L∈X} L of Dedekind cuts."},
     ]},
    {"n": 5, "name": "Counting & Pigeonhole Arguments",
     "idea": "Count the same collection in two ways, or compare "
             "the sizes of two finite sets to force a collision.",
     "mathnet": [
         {"theorem_id": "MN-THM-000011",
          "note": "Pigeonhole Principle: with n > k, some hole "
                  "must hold more than one pigeon."},
         {"theorem_id": "MN-THM-000012",
          "note": "Binomial Theorem (counting route): the "
                  "coefficient of xᵏyⁿ⁻ᵏ counts the ways to choose "
                  "which k factors contribute x."},
     ]},
    {"n": 6, "name": "Well-Ordering / Extremal Principle (Smallest Counterexample)",
     "idea": "Take the smallest (or largest) object with a "
             "property. If a smaller one is forced to exist, you "
             "have a contradiction — so the extremal object settles "
             "the claim.",
     "mathnet": [
         {"theorem_id": "MN-THM-000023",
          "note": "Division Algorithm: among all candidate "
                  "remainders m − nq, take the least; it must be "
                  "< n."},
         {"theorem_id": "MN-THM-000005",
          "note": "Fundamental Theorem of Arithmetic: existence "
                  "by the least unfactorable number; uniqueness by "
                  "the smallest counterexample, cancelled prime by "
                  "prime via Euclid's Lemma."},
     ]},
    {"n": 7, "name": "Diagonalisation",
     "idea": "Given any proposed list or mapping, construct a new "
             "object that deliberately differs from the k-th item "
             "at position k, proving the list was incomplete.",
     "mathnet": [
         {"theorem_id": "MN-THM-000013",
          "note": "Cantor's Theorem: the diagonal set "
                  "D = {x ∈ A : x ∉ f(x)} is missed by every f. "
                  "Its Lean proof uses zero axioms."},
     ]},
]

WALKTHROUGH = {
    "theorem_id": "MN-THM-000002",
    "title": "Proving √2 Is Irrational",
    "goal": "Prove there are no integers a, b with b ≠ 0 such that "
            "(a/b)² = 2 — equivalently, √2 ∉ ℚ.",
    "model_note": "This walkthrough follows MATHNET's recorded main "
                  "proof (MN-PRF-000005, which writes the fraction "
                  "p/q) and its Level 1 journey steps (which write "
                  "a/b). The Level 2 journey presents a second, "
                  "prime-factorisation route; the parity route "
                  "below is the classic main proof.",
    "steps": [
        {"title": "Step 1 — Set up for contradiction, in lowest terms",
         "body": "Suppose for contradiction that √2 is rational. "
                 "Then √2 = a/b for positive integers a, b in "
                 "lowest terms: gcd(a, b) = 1, so a and b share "
                 "no common factor > 1 (in particular they are "
                 "not both even).",
         "why": "Why is lowest terms allowed? Start from any "
                "fraction equal to √2 and cancel common factors. "
                "Each cancellation replaces b by a smaller "
                "positive integer, and positive integers cannot "
                "decrease forever (that is the Well-Ordering "
                "Principle, MN-THM-000022), so cancelling must "
                "stop — at a fraction with gcd(a, b) = 1. "
                "MATHNET's proof records this as “written in "
                "lowest terms — the fraction fully cancelled "
                "down”; the termination reason is spelled out "
                "here so no link is skipped."},
        {"title": "Step 2 — Clear fractions",
         "body": "Squaring both sides gives 2 = a²/b², so "
                 "a² = 2b². Hence a² is even.",
         "why": "Multiplying through by b² moves the equation "
                "into integers, where even/odd applies."},
        {"title": "Step 3 — The parity lemma: a must be even",
         "body": "Claim: if a² is even then a is even. Proof: if a "
                 "were odd, a = 2k + 1, then "
                 "a² = (2k + 1)² = 4k² + 4k + 1 = 2(2k² + 2k) + 1, "
                 "which is odd — contradiction. So a cannot be "
                 "odd; every integer is even or odd (division by "
                 "2 leaves remainder 0 or 1), hence a is even.",
         "why": "This lemma is the hinge of the proof and is "
                "proved, not assumed: odd squares are odd, so an "
                "even square cannot come from an odd number."},
        {"title": "Step 4 — Substitute back",
         "body": "Write a = 2m. Then (2m)² = 2b², i.e. 4m² = 2b². "
                 "Dividing by 2 gives b² = 2m², so b² is even.",
         "why": "Dividing by 2 is safe: 2 ≠ 0. The same shape "
                "reappears with a and b swapped."},
        {"title": "Step 5 — b is even too: contradiction",
         "body": "By the same parity lemma, b is even. Now a and "
                 "b are both even, so 2 divides gcd(a, b) = 1 — "
                 "impossible. The supposition was false: no such "
                 "fraction exists, and √2 is irrational. ∎",
         "why": "The contradiction is exactly with Step 1: the "
                "fraction was chosen fully cancelled, yet 2 "
                "cancels from it. Without the lowest-terms setup "
                "there would be no contradiction — both even "
                "would be harmless."},
    ],
}

MISTAKES = [
    {"title": "Testing examples and calling it a proof",
     "body": "Checking n = 1, 2, 3, …, 100 builds intuition (that "
             "is what MATHNET's Layer 5 checks do), but never "
             "proves a statement for all n. Classic warning: "
             "n² + n + 41 is prime for every n = 0, 1, …, 39 — "
             "then fails at n = 40: 40² + 40 + 41 = 1681 = 41².",
     "theorem_id": None},
    {"title": "Circular reasoning (assuming what you want to prove)",
     "body": "Never use the conclusion inside its own proof. "
             "MATHNET's Well-Ordering record warns about exactly "
             "this: “take the least element” cannot be used inside "
             "the proof that least elements exist — the recorded "
             "proof earns least elements from induction instead.",
     "theorem_id": "MN-THM-000022"},
    {"title": "Confusing a statement with its converse",
     "body": "P ⟹ Q does not mean Q ⟹ P. Every square is a "
             "rectangle, but not every rectangle is a square. "
             "Exercise 4 tests this trap directly.",
     "theorem_id": None},
    {"title": "Hidden division by zero",
     "body": "Before cancelling a factor (x − y) from both sides "
             "of an equation, you must know x ≠ y. Cancelling "
             "zero can “prove” 1 = 2 (Exercise 1). The geometric "
             "series record flags the same slip: its formula "
             "divides by (x − 1), so x = 1 needs separate "
             "handling.",
     "theorem_id": "MN-THM-000010"},
    {"title": "Forgetting the base case in induction",
     "body": "The step P(k) ⟹ P(k+1) can be perfectly valid even "
             "for a false statement — n = n + 1 implies "
             "n + 1 = n + 2 (add 1 to both sides) — if the first "
             "domino never falls. No base case, no proof.",
     "theorem_id": None},
]

EXERCISES = [
    {"n": 1, "title": "Spot the hidden flaw",
     "prompt": "Suppose a = b = 1. Then a² = ab, so "
               "a² − b² = ab − b². Factoring gives "
               "(a − b)(a + b) = b(a − b). Cancelling (a − b) "
               "gives a + b = b, so 2 = 1. Which exact step is "
               "illegal?",
     "answer": "Cancelling (a − b) divides both sides by "
               "a − b = 1 − 1 = 0, which is undefined (division "
               "by zero). Every earlier step is correct; the "
               "cancellation is the illegal move.",
     "theorem_id": None},
    {"n": 2, "title": "Division Algorithm",
     "prompt": "For m = 47 and n = 6, find the unique quotient q "
               "and remainder r with 47 = 6q + r and 0 ≤ r < 6. "
               "Why is q = 6, r = 11 not allowed?",
     "answer": "q = 7, r = 5, since 6 × 7 + 5 = 42 + 5 = 47 and "
               "0 ≤ 5 < 6. The pair (6, 11) also satisfies "
               "6 × 6 + 11 = 47 but violates the remainder bound "
               "r < 6 (11 ≥ 6) — the bound is what makes the pair "
               "unique.",
     "theorem_id": "MN-THM-000023"},
    {"n": 3, "title": "Direct proof: the parity lemma",
     "prompt": "Prove directly that the square of any odd integer "
               "n is odd. (This is Step 3 of the √2 walkthrough, "
               "standing on its own.)",
     "answer": "If n is odd, n = 2k + 1 for some integer k. "
               "Squaring: n² = (2k + 1)² = 4k² + 4k + 1 = "
               "2(2k² + 2k) + 1. Since 2k² + 2k is an integer, n² "
               "has the form 2m + 1, so n² is odd. ∎",
     "theorem_id": "MN-THM-000002"},
    {"n": 4, "title": "Converse trap",
     "prompt": "The statement “If p > 2 is prime, then p is odd” "
               "is true. Write its converse and say whether the "
               "converse is true or false, with the smallest "
               "counterexample if false.",
     "answer": "Converse: “If n > 2 is odd, then n is prime.” "
               "False. The smallest counterexample is n = 9: "
               "9 > 2 is odd, yet 9 = 3 × 3 is composite "
               "(3, 5 and 7 are prime, so no smaller odd n > 2 "
               "works as a counterexample).",
     "theorem_id": None},
    {"n": 5, "title": "Pigeonhole Principle: matching socks",
     "prompt": "A dark drawer contains loose black socks and "
               "white socks (2 colours). What is the minimum "
               "number of socks you must pull out to guarantee a "
               "matching pair?",
     "answer": "3 socks. With m = 2 colours, pulling 2 socks "
               "could give one black and one white; pulling "
               "3 > 2 socks guarantees some colour has ≥ 2 socks "
               "by the Pigeonhole Principle.",
     "theorem_id": "MN-THM-000011"},
]

PART1_INTRO = [
    "MATHNET is a living map of proven, checkable mathematics. "
    "The Established collection holds classical results only, each "
    "with an inspectable trail of sources, proofs, machine checks "
    "and computational tests. Nothing unproved is counted as "
    "Established.",
    "A theorem glows cyan only when it passes the Established "
    "gate: layers L1, L2 and L3 present and no open critical "
    "challenge. A theorem with an open critical challenge renders "
    "amber (Under challenge) and is not counted as Established. "
    "[[ESTABLISHED_PHRASE]]",
]

PART1_GRAPH = [
    {"label": "Node colours",
     "text": "Cyan nodes are Established proven results (for "
             "example the Pythagorean Theorem, the Fundamental "
             "Theorem of Arithmetic and Bolzano–Weierstrass). "
             "Amber means Under challenge. Silver nodes are "
             "supporting ideas and definitions: Prime number; "
             "Divisibility & parity; Proof by contradiction; "
             "Induction; Right angle & area; Continuity & "
             "completeness; Inner products & norms; "
             "Limits & convergence.",
     "see": [("MN-THM-000004", "Pythagorean Theorem"),
             ("MN-THM-000005", "Fundamental Theorem of Arithmetic"),
             ("MN-THM-000026", "Bolzano–Weierstrass Theorem")]},
    {"label": "Arrows (edges)",
     "text": "Each arrow points from a theorem to what it rests "
             "on. The label names the real relationship: depends "
             "on, uses, proved by, or generalises (one edge reads "
             "“modern telling uses”). Labels appear on hover, "
             "when a chain is highlighted, or when zoomed in; "
             "selecting an arrow shows its relationship and the "
             "source it was recorded from.",
     "see": []},
    {"label": "Selecting a theorem",
     "text": "Clicking (or tapping) a theorem opens its inspector "
             "and highlights two cones: the bright cone is what "
             "it rests on (its prerequisites), the pale cone is "
             "what rests on it (its dependents). The banner above "
             "the graph says the same in words.",
     "see": []},
    {"label": "Field clusters",
     "text": "Chips below the graph collapse any field (Number "
             "theory, Analysis, Algebra & series, Geometry, Set "
             "theory & logic, Combinatorics) into a single pill "
             "at its centre, so the map stays readable as the "
             "library grows; Collapse all / Expand all do every "
             "field at once. Concepts never collapse. The counter "
             "keeps the arithmetic honest (“Showing X of N "
             "theorems (Y in collapsed clusters)”), and searching "
             "automatically expands any field holding a hit.",
     "see": []},
    {"label": "Filters & live search",
     "text": "Five filters narrow the graph: area of maths; proof "
             "technique (Contradiction, Induction, Direct / "
             "Constructive, Counting / Combinatorial, Modular / "
             "Algebraic, Geometric, Diagonalisation); evidence "
             "strength (≥ 60, ≥ 75, ≥ 90, has L5, has L4); "
             "formalisation status (Lean verified, zero-axiom "
             "constructive, formalisation queued); and "
             "foundational depth (1, 2, 3+). Typing in the search "
             "box (“Search theorems, people, ideas…”) filters "
             "live; pressing Enter focuses the first match that "
             "is actually visible under the current filters.",
     "see": []},
    {"label": "Pin proof tree",
     "text": "Select a theorem, then press Pin proof tree (in the "
             "toolbar, or in the Ancestry tab). A “Path to …” "
             "panel lays out everything the theorem rests on, "
             "layer by layer from the top: the top row holds the "
             "starting points (concepts, and any theorem with no "
             "prerequisites in the tree), each lower row rests on "
             "the rows above it by longest prerequisite chain, "
             "and your chosen theorem sits in the bottom row. "
             "Every node in the panel is a button that selects "
             "that result; Close path dismisses the panel.",
     "see": []},
    {"label": "Simulate removal (Cycle 23)",
     "text": "The inspector's “Simulate removal (what breaks?)” "
             "button runs the knockout simulator: it paints what "
             "would lose its support if the selected result were "
             "removed. It is a simulation only — nothing is "
             "deleted. Escape exits the simulation (a second "
             "Escape clears the selection).",
     "see": []},
    {"label": "Keyboard navigation",
     "text": "Tab moves through every visible theorem and cluster "
             "pill (a hidden mirror list keeps the tab order in "
             "sync with what is drawn). Enter or Space selects a "
             "theorem or expands a pill; Escape clears the "
             "highlight (exiting the knockout simulation first "
             "when one is running).",
     "see": []},
]

INSPECTOR_GUIDE = [
    ("Plain English",
     "The statement itself, a jargon-free explanation of what it "
     "says, and a small table: Technique, Technique family, Area "
     "and Journey level."),
    ("Structured Proof",
     "The Proof Journey: the proof at five depths (Levels 0–4, "
     "see 1.4) with learning objectives, “Why this step?” notes, "
     "common misconceptions, and an optional step-by-step reveal. "
     "The inspector opens at Level 0; the full proof page opens "
     "at Level 2 (Rigorous proof). Alternative proof routes live "
     "on the full proof page, not in this tab (see below)."),
    ("Formal",
     "The exact Lean 4 statement with a Copy Lean statement "
     "button, the declaration name and file:line, the axioms it "
     "relies on, View-in-Lean links and a Lean Centre entry "
     "button, plus the verification boundary in plain words. "
     "Companion or alternative formalisations, where recorded, "
     "appear underneath with their own axiom lists."),
    ("Evidence",
     "The six-layer evidence breakdown (L1–L6): Evidence "
     "Strength out of 100, Layer Depth out of 6, the Established "
     "gate verdict, what each layer's record actually shows, and "
     "the formal verification run history. L4 offers an “Offer "
     "independent verification” button; L6 shows review/challenge "
     "counts with a “Challenge this proof” button."),
    ("Ancestry",
     "Foundational depth (the longest prerequisite chain below "
     "the theorem; concepts sit at depth 0), clickable Builds on "
     "(prerequisites) and Used by (dependents) chips, a Pin "
     "proof tree button, and the logical dependency order — what "
     "the proof rests on, in the order the argument needs it."),
    ("Computation",
     "The Layer 5 computational checks: what was tested, over "
     "what finite range, with the honesty note that testing "
     "examples supports a proof but is not itself a proof. Where "
     "finite testing cannot apply (Cantor's Theorem), the tab "
     "says so plainly instead of faking a pass."),
    ("History",
     "Author, date and primary source as recorded, the "
     "historical discovery order, and the sources on record "
     "with their parties (peer-reviewed sources flagged). Where "
     "no first proof is traced, the author stays “unknown” — "
     "unknown stays unknown."),
]

FULL_PAGE_NOTE = (
    "“Open full proof page” gathers everything on one page: the "
    "Proof Journey, the common mistake, the evidence trail, the "
    "formal statement, computation, ancestry, AI-contribution "
    "scoring (discovery, formalisation and verification scored "
    "separately), historical notes, and Alternative proofs — "
    "every other recorded route with its own ancestry and "
    "evidence. Cycle 23 adds a side-by-side route comparator so "
    "two routes can be read against each other. Where no "
    "alternative is recorded, the page says so honestly rather "
    "than filling the gap."
)

EVIDENCE_GUIDE = [
    ("L1", "Classical / literature proof", "20 pts",
     "The main proof is established in the literature and traced "
     "to at least two independent source parties. A peer-reviewed "
     "source, where present, is shown as a sub-badge — it is not "
     "required and earns no hidden bonus."),
    ("L2", "Structured modern proof", "15 pts",
     "A clear step-by-step modern proof (at least two steps) with "
     "documented common misconceptions and a clickable logical "
     "ancestry."),
    ("L3", "Machine formal verification (Lean)", "25 pts",
     "Verified in Lean 4 with no sorry placeholders and "
     "standard axioms only: {propext, Classical.choice, "
     "Quot.sound} (or a subset; Cantor and Well-Ordering use "
     "none at all). Most theorems are type-checked locally "
     "against the pinned Mathlib library (or Lean core); "
     "community-certified landmarks (such as "
     "[[LANDMARK_EXAMPLES]]) are verified externally by "
     "independent multi-kernel replays and statement "
     "comparators rather than replayed locally by MATHNET."),
    ("L4", "Independent re-verification", "20 pts",
     "Re-verified by an independent external party (a signed "
     "replay attestation) or a second proof assistant. A second "
     "textbook exposition counts as L1, never L4. "
     "[[L4_STATUS]]"),
    ("L5", "Computational instance checks", "10 pts",
     "Deterministic Python tests over stated finite ranges — "
     "exhaustive where the range is finite, from a handful of "
     "worked instances to millions of exact checks. Exact "
     "arithmetic is used wherever possible; the few "
     "floating-point checks are labelled with their tolerance. "
     "Instance testing supports a proof; it is never itself a "
     "proof. For four theorems whose universal statements "
     "cannot be finitely instance-tested in principle — Cantor's "
     "Theorem (MN-THM-000013, arbitrary sets), the Riemann "
     "Hypothesis (MN-THM-000032, all nontrivial zeros of ζ), "
     "the 3D Poincaré Conjecture (MN-THM-000034, arbitrary closed "
     "simply connected 3-manifolds), and the Weil Conjectures "
     "(MN-THM-000051, arbitrary smooth proper varieties over "
     "finite fields) — L5 is honestly marked not "
     "applicable, and the strength score renormalises over 90 "
     "so they are not penalised for a layer that cannot apply."),
    ("L6", "Community challenge log", "5 + 5 pts",
     "A permanent public log for challenges and independent "
     "human reviews. An open log with zero unresolved critical "
     "challenges earns 5 points; at least one independent human "
     "review earns the remaining 5. An open critical challenge "
     "also flips the gate to Under challenge (amber)."),
]

JOURNEY_GUIDE = [
    {"label": "Levels 0–4",
     "text": "Every theorem can be read at five depths: Level 0 "
             "— Intuition; Level 1 — Informal proof; Level 2 — "
             "Rigorous proof; Level 3 — Formal statement (the "
             "theorem in Lean's exact terms, with its declaration "
             "and axiom footprint); Level 4 — Lean code (the "
             "exact code that was type-checked, and how to "
             "re-run it). Levels 3–4 are derived from the formal "
             "record, never hand-written. One honest wrinkle: "
             "for √2, Level 1 carries the classic parity proof "
             "while Level 2 presents the prime-factorisation "
             "(valuation) route — the levels are depths of "
             "reading, and the full page keeps every route.",
     "see": [("MN-THM-000002", "Irrationality of √2")]},
    {"label": "Guided Paths",
     "text": "Curated multi-step journeys through the graph, "
             "walked with Previous step / Next step buttons: The "
             "Road to the Irrationality of √2; From Peano Axioms "
             "to FTA; and Building the Real Numbers. Steps include "
             "concept stops as well as theorems. Where a step is "
             "included for narrative motivation rather than a "
             "direct logical dependency, it is labelled "
             "“motivating link (not a dependency edge)” — the "
             "path never disguises a story link as a proof "
             "dependency.",
     "see": []},
]

ASK_GUIDE = [
    {"label": "Ask MATHNET",
     "text": "A deterministic query box: answers are computed "
             "from MATHNET's verified records only — no "
             "generation, no guessing — and every answer names "
             "the records it came from. Try “What does the "
             "Fundamental Theorem of Arithmetic depend on?”, "
             "“Which theorems depend on Bézout's Identity?”, "
             "“Zero-axiom proofs”, or “Explain fta at level 0”. "
             "Anything outside the catalogue gets the plain "
             "refusal: “Not in the current MATHNET graph — "
             "MATHNET speaks only from verified model records.”",
     "see": [("MN-THM-000005", "Fundamental Theorem of Arithmetic"),
             ("MN-THM-000007", "Bézout's Identity")]},
    {"label": "View in Lean",
     "text": "Lean 4 is a computer proof assistant that checks "
             "every logical step down to the axioms. “View in "
             "Lean (pinned source)” opens the exact GitHub file "
             "and line MATHNET pins; “Mathlib documentation "
             "(online)” (or “Lean core documentation "
             "(online)”) opens the live online docs where "
             "available (Mathlib Wanted statements have no docs "
             "page). For locally checked proofs, the Formal tab "
             "states the local cache boundary; for "
             "community-certified landmarks, it links the "
             "external proof repository and records the "
             "certifying parties and kernels.",
     "see": []},
    {"label": "Research Lab vs Established",
     "text": "The Research Lab (Unrefereed) tab holds "
             "[[LAB_COUNT]] of J. Riley's working preprints "
             "from From Grokking to Geometry, under a permanent "
             "banner: “AUTHOR'S RESEARCH PREPRINTS — NOT "
             "HUMAN-REFEREED.” Lab items are strictly separated "
             "from the Established classical collection, carry "
             "their own check statuses (including falsified or "
             "open parts, labelled as such), and are never "
             "counted in Established totals. If it is not in "
             "the Established collection, MATHNET does not "
             "present it as proved.",
     "see": []},
]

PART3_INTRO = (
    "A proof is not a collection of examples, a persuasive speech, "
    "or a picture alone. Even checking a claim for the first "
    "billion numbers never proves it holds for all numbers. A "
    "proof is a finite chain of justified logical steps starting "
    "from agreed axioms, definitions and previously proved "
    "theorems, ending at the exact statement you want to "
    "establish. Every step must be justified — that is the whole "
    "discipline, and the walkthrough below shows it link by link."
)

# Non-ASCII characters that need no glossary entry: punctuation and
# citation furniture, not mathematics. The coverage guard should
# treat exactly these as allowlisted (see symbol-coverage.md).
COVERAGE_ALLOWLIST = {
    "—": "em dash (prose punctuation)",
    "–": "en dash (ranges and names, e.g. Bolzano–Weierstrass)",
    "“": "opening quotation mark (prose punctuation)",
    "”": "closing quotation mark (prose punctuation)",
    "§": "section sign in source citations (e.g. §8.5)",
    "é": "accented letter in names (Bézout)",
}


def glossary_keys():
    """All exact strings the glossary covers (key + also_covers)."""
    keys = set()
    for e in GLOSSARY:
        keys.add(e["key"])
        keys.update(e.get("also_covers") or [])
    return keys


def _default_link(mn_id, label):
    return ('<button class="tl-link" data-learn-goto="'
            + html.escape(mn_id, quote=True) + '">'
            + html.escape(label) + "</button>")


def _fill_tokens(text, stats):
    """Replace [[...]] tokens with stats-derived phrasing.

    Cycle 23 Fix F9 (Gemini verdict): the partial-L4 branch
    names all three community-certified landmarks (RH, FLT,
    Poincaré), not RH alone.

    Cycle 24 Increment 3 (Gemini app-review Proposal 1): the
    landmark names and ids are derived from
    stats["community_landmarks"] — never hardcoded — so a
    future landmark admission updates the guide by itself.
    [[LANDMARK_EXAMPLES]] renders the titles as a "such as"
    list for the L3 row."""
    landmarks = stats.get("community_landmarks") or [
        ("MN-THM-000032", "Riemann Hypothesis"),
        ("MN-THM-000033", "Fermat's Last Theorem"),
        ("MN-THM-000034", "3D Poincaré Conjecture"),
        ("MN-THM-000051",
         "The Weil Conjectures (Deligne's theorem)")]
    lm_names = ", ".join("%s (%s)" % (title, mid)
                         for mid, title in landmarks)
    _titles = [title for _mid, title in landmarks]
    if len(_titles) > 1:
        lm_examples = (", ".join(_titles[:-1]) + ", and "
                       + _titles[-1])
    else:
        lm_examples = _titles[0] if _titles else "the landmarks"
    theorem_count = stats.get("theorem_count")
    l4_absent = stats.get("l4_absent")
    l4_present = stats.get("l4_present")
    lab_count = stats.get("lab_count")
    established = stats.get("established_count")
    if theorem_count is not None and l4_absent is not None:
        if l4_present is None:
            l4_present = theorem_count - l4_absent
        if l4_absent == theorem_count:
            l4 = ("Honest status: L4 is currently absent for "
                  "every theorem (%s of %s) while MATHNET awaits "
                  "independent external replay — this is why we "
                  "do not label the collection “human checked” "
                  "yet." % (l4_absent, theorem_count))
        elif l4_absent == 0:
            l4 = ("Honest status: every theorem currently carries "
                  "independent re-verification.")
        else:
            l4 = ("Honest status: L4 is currently absent for %s "
                  "of %s theorems while independent external "
                  "replay is awaited for those records. The %s "
                  "community-certified landmark exception(s) "
                  "(%s) carry "
                  "independent machine re-verification by "
                  "external parties — machine re-verification, "
                  "not a human reading of the formalisations "
                  "(independent human reviews in L6 remain 0). "
                  "This is why we do not label the collection "
                  "“human checked” yet."
                  % (l4_absent, theorem_count, l4_present,
                     lm_names))
    else:
        l4 = ("Honest status: each theorem's Evidence tab shows "
              "its own L4 state; until independent replay lands, "
              "the collection is not labelled “human checked”.")
    if lab_count is not None:
        lab = "%s" % lab_count
    else:
        lab = "the"
    if established is not None and theorem_count is not None:
        est = ("Currently %s of %s theorems pass the gate."
               % (established, theorem_count))
    elif theorem_count is not None:
        est = ("The collection currently holds %s theorems; each "
               "Evidence tab shows its gate verdict."
               % theorem_count)
    else:
        est = "Each Evidence tab shows its theorem's gate verdict."
    return (text.replace("[[L4_STATUS]]", l4)
                .replace("[[LAB_COUNT]]", lab)
                .replace("[[ESTABLISHED_PHRASE]]", est)
                .replace("[[LANDMARK_EXAMPLES]]", lm_examples))


def _see_links(link_fn, see):
    if not see:
        return ""
    parts = []
    for mn_id, label in see:
        parts.append(link_fn(mn_id, label))
    return ' <span class="learn-see">See: ' + " · ".join(parts) + "</span>"


def _bullet_list(link_fn, stats, items):
    out = ["<ul>"]
    for it in items:
        out.append(
            "<li><strong>" + html.escape(it["label"]) + ".</strong> "
            + html.escape(_fill_tokens(it["text"], stats))
            + _see_links(link_fn, it.get("see") or []) + "</li>")
    out.append("</ul>")
    return "".join(out)


def render_learn_html(link_fn=None, stats=None, physics=None):
    """Return inner HTML for <section id="view-learn">.

    link_fn(mn_id, label) -> button HTML (see module docstring for
    the data-learn-goto convention). stats: dict with
    theorem_count, l4_absent, lab_count (optional:
    established_count, concept_count).
    """
    if link_fn is None:
        link_fn = _default_link
    stats = dict(stats or {})
    e = html.escape
    out = []
    out.append('<h2 class="block">Learn — The Beginner’s Guide '
               "to MATHNET &amp; Proofs</h2>")
    out.append(
        '<div class="prose"><p>Welcome to MATHNET. Whether you '
        "have never read a formal proof before or you are brushing "
        "up on university mathematics, this guide walks you "
        "through four things: how to use MATHNET, how to read "
        "mathematical statements and symbols, how to build "
        "proofs yourself, and how proof connects to physics "
        "(the physics bridge). Every symbol below is explained against "
        "the notation MATHNET actually uses, and every example "
        "marked as MATHNET's own occurs verbatim in the cited "
        "theorem's record.</p></div>")
    out.append(
        '<nav class="learn-nav" aria-label="Guide contents"><ul>'
        '<li><a href="#learn-part1">Part 1: How to Use MATHNET</a></li>'
        '<li><a href="#learn-part2">Part 2: Reading a Theorem &amp; '
        "Symbol Glossary</a></li>"
        '<li><a href="#learn-part3">Part 3: Doing Proofs '
        "Yourself</a></li>"
        '<li><a href="#learn-part4">Part 4: The Physics '
        "Bridge</a></li></ul></nav>")

    # ---- Part 1 ----
    out.append('<h3 class="block" id="learn-part1">Part 1: How to '
               "Use MATHNET</h3>")
    for para in PART1_INTRO:
        out.append('<div class="prose"><p>'
                   + e(_fill_tokens(para, stats)) + "</p></div>")
    out.append('<h4 class="sub-block">1.1 The Universe Graph</h4>')
    out.append(_bullet_list(link_fn, stats, PART1_GRAPH))
    out.append('<h4 class="sub-block">1.2 The 7-Tab Inspector</h4>')
    out.append('<div class="prose"><p>Selecting any theorem '
               "opens its inspector with seven tabs:</p></div>")
    out.append('<table class="evidence learn-tabs"><thead><tr>'
               "<th>Tab</th><th>What it shows</th></tr></thead>"
               "<tbody>")
    for tab, desc in INSPECTOR_GUIDE:
        out.append("<tr><td>" + e(tab) + "</td><td>" + e(desc)
                   + "</td></tr>")
    out.append("</tbody></table>")
    out.append('<div class="prose"><p>' + e(FULL_PAGE_NOTE)
               + "</p></div>")
    out.append('<h4 class="sub-block">1.3 The Six Evidence Layers '
               "(L1–L6)</h4>")
    out.append('<div class="prose"><p>Every theorem in the '
               "Established collection is graded transparently "
               "across six separate layers — never merged into one "
               "green tick. Evidence Strength adds them up (L1 20, "
               "L2 15, L3 25, L4 20, L5 10, L6 5 + 5) out of 100; "
               "Layer Depth counts how many layers are present, "
               "out of 6.</p></div>")
    out.append('<table class="evidence learn-layers"><thead><tr>'
               "<th>Layer</th><th>Points</th><th>What it means</th>"
               "</tr></thead><tbody>")
    for lid, name, points, desc in EVIDENCE_GUIDE:
        out.append("<tr><td>" + e(lid + " — " + name)
                   + "</td><td>" + e(points) + "</td><td>"
                   + e(_fill_tokens(desc, stats)) + "</td></tr>")
    out.append("</tbody></table>")
    out.append('<h4 class="sub-block">1.4 Proof Journey '
               "(Levels 0–4) &amp; Guided Paths</h4>")
    out.append(_bullet_list(link_fn, stats, JOURNEY_GUIDE))
    out.append('<h4 class="sub-block">1.5 Ask MATHNET, View in '
               "Lean, and Research Lab vs Established</h4>")
    out.append(_bullet_list(link_fn, stats, ASK_GUIDE))

    # ---- Part 2 ----
    out.append('<h3 class="block" id="learn-part2">Part 2: '
               "Reading a Theorem &amp; Complete Symbol "
               "Glossary</h3>")
    out.append('<h4 class="sub-block">2.1 Structural Terms (What '
               "Each Label Means)</h4>")
    out.append('<dl class="learn-terms">')
    for t in STRUCTURAL_TERMS:
        link = ""
        if t.get("theorem_id"):
            link = " " + link_fn(t["theorem_id"],
                                 "See " + t["theorem_id"])
        out.append("<dt>" + e(t["term"]) + "</dt><dd>"
                   + e(t["definition"]) + " "
                   + e(t["mathnet_note"]) + link + "</dd>")
    out.append("</dl>")
    out.append('<h4 class="sub-block">2.2 Anatomy of a Theorem '
               "Statement</h4>")
    out.append('<div class="prose"><p>Almost every theorem has '
               "the same skeleton: Quantifiers + Hypotheses (what "
               "you are given) → Conclusion (what is "
               "guaranteed).</p></div>")
    out.append('<div class="formal"><span class="flabel">'
               + e(ANATOMY["title"]) + " ("
               + e(ANATOMY["theorem_id"]) + ")</span><p>"
               + e(ANATOMY["statement_informal"]) + "</p><p><code>"
               + e(ANATOMY["statement_formal"]) + "</code></p>"
               + link_fn(ANATOMY["theorem_id"],
                         "Open " + ANATOMY["title"]) + "</div>")
    out.append("<ul>")
    out.append("<li><strong>Quantifiers.</strong> "
               + e(ANATOMY["quantifiers"]) + "</li>")
    out.append("<li><strong>Hypotheses (conditions).</strong> "
               + e("; ".join(ANATOMY["hypotheses"])) + " "
               + e(ANATOMY["hypothesis_failures"]) + "</li>")
    out.append("<li><strong>Conclusion.</strong> "
               + e(ANATOMY["conclusion"]) + "</li>")
    out.append("</ul>")
    out.append('<h4 class="sub-block">2.3 Complete Symbol '
               "Glossary (Verified Against MATHNET's Model)</h4>")
    out.append('<div class="prose"><p><em>Note on conventions:</em> '
               "mathematical notation occasionally varies between "
               "textbooks. Where conventions differ — notably "
               "whether 0 ∈ ℕ, whether ⊂ allows equality, and the "
               "meanings of ≡ — the entries below state MATHNET's "
               "exact usage plainly. “In MATHNET” examples occur "
               "verbatim in the cited record; “General notation” "
               "entries are standard symbols current statements "
               "do not use.</p></div>")
    for cat_id, cat_name in GLOSSARY_CATEGORIES:
        out.append('<h5 class="sub-block">'
                   + e(cat_id + ". " + cat_name) + "</h5>")
        out.append('<table class="evidence learn-glossary">'
                   "<thead><tr><th>Symbol</th><th>Name</th>"
                   "<th>What it means</th><th>Example</th></tr>"
                   "</thead><tbody>")
        for g in GLOSSARY:
            if g["category"] != cat_id:
                continue
            ex = g["example"]
            if ex["occurrence"] == "model" and ex.get("theorem_id"):
                ex_html = ("<code>" + e(ex["text"]) + "</code> "
                           + link_fn(ex["theorem_id"],
                                     ex["theorem_id"]))
            else:
                ex_html = ("<code>" + e(ex["text"]) + "</code> "
                           "<em>General notation.</em>")
            note = ""
            if g.get("convention_note"):
                note = (" <span class=\"learn-note\">"
                        + e(g["convention_note"]) + "</span>")
            out.append(
                "<tr><td><code>" + e(g["symbol"]) + "</code></td>"
                "<td>" + e(g["name"]) + "<br><span "
                "class=\"learn-read\">Read: " + e(g["read_aloud"])
                + "</span></td><td>" + e(g["meaning"]) + note
                + "</td><td>" + ex_html + "</td></tr>")
        out.append("</tbody></table>")

    # ---- Part 3 ----
    out.append('<h3 class="block" id="learn-part3">Part 3: Doing '
               "Proofs Yourself</h3>")
    out.append('<h4 class="sub-block">3.1 What a Proof Actually '
               "Is</h4>")
    out.append('<div class="prose"><p>' + e(PART3_INTRO)
               + "</p></div>")
    out.append('<h4 class="sub-block">3.2 The Seven Core Proof '
               "Techniques (Illustrated Inside MATHNET)</h4>")
    out.append("<ol>")
    for t in TECHNIQUES:
        links = []
        for ref in t["mathnet"]:
            links.append(link_fn(ref["theorem_id"],
                                 ref["theorem_id"])
                         + " " + e(ref["note"]))
        out.append("<li><strong>" + e(t["name"]) + ".</strong> "
                   + e(t["idea"])
                   + '<div class="learn-see">See it in MATHNET: '
                   + " ".join(links) + "</div></li>")
    out.append("</ol>")
    out.append('<h4 class="sub-block">3.3 Full Walkthrough: '
               + e(WALKTHROUGH["title"]) + " ("
               + e(WALKTHROUGH["theorem_id"]) + ")</h4>")
    out.append('<div class="prose"><p><strong>Goal:</strong> '
               + e(WALKTHROUGH["goal"]) + "</p><p>"
               + e(WALKTHROUGH["model_note"]) + " "
               + link_fn(WALKTHROUGH["theorem_id"],
                         "Open the √2 record") + "</p></div>")
    out.append("<ol>")
    for s in WALKTHROUGH["steps"]:
        out.append("<li><strong>" + e(s["title"]) + ".</strong> "
                   + e(s["body"])
                   + '<div class="learn-why"><em>Why:</em> '
                   + e(s["why"]) + "</div></li>")
    out.append("</ol>")
    out.append('<h4 class="sub-block">3.4 Five Common Beginner '
               "Mistakes to Avoid</h4>")
    out.append("<ol>")
    for m in MISTAKES:
        link = ""
        if m.get("theorem_id"):
            link = " " + link_fn(m["theorem_id"],
                                 "See " + m["theorem_id"])
        out.append("<li><strong>" + e(m["title"]) + ".</strong> "
                   + e(m["body"]) + link + "</li>")
    out.append("</ol>")
    out.append('<h4 class="sub-block">3.5 Try It Yourself '
               "(5 Checkable Exercises)</h4>")
    out.append("<ol>")
    for x in EXERCISES:
        link = ""
        if x.get("theorem_id"):
            link = " " + link_fn(x["theorem_id"],
                                 "See " + x["theorem_id"])
        out.append(
            "<li><strong>Exercise " + str(x["n"]) + " — "
            + e(x["title"]) + ".</strong> " + e(x["prompt"]) + link
            + '<details class="learn-answer"><summary>Reveal '
              "answer</summary><p>" + e(x["answer"])
            + "</p></details></li>")
    out.append("</ol>")

    # ---- Part 4: Physics Bridge (v44) ----
    # Rendered ONLY from the single canonical
    # model/physics-bridge.json dict passed in by the builder
    # (same dict that renders the PHYS-BRIDGE-001 shelf card
    # in Briefings; drift gate in build_prototype.py + R28c).
    # No physics copy is transcribed here.
    if physics is not None:
        out.append('<h3 class="block" id="learn-part4">Part 4: '
                   "The Physics Bridge — "
                   + e(physics["title"]) + "</h3>")
        out.append('<div class="prose"><p><strong>'
                   + e(physics["honesty_banner"])
                   + "</strong></p></div>")
        for _sec in physics["sections"]:
            out.append('<h4 class="sub-block">4.'
                       + str(_sec["n"]) + " "
                       + e(_sec["heading"]) + "</h4>")
            for _para in _sec["paragraphs"]:
                out.append('<div class="prose"><p>'
                           + e(_para["text"]) + "</p></div>")
        out.append('<h4 class="sub-block">4.10 The Lab theorems '
                   "in assumption / consequence / falsifier "
                   "form</h4>")
        out.append('<div class="prose"><p>Each entry below is '
                   "a Research Lab theorem (not human-refereed, "
                   "no experiments claimed), read as a bridge "
                   "claim: the assumption a real system would "
                   "have to supply, the consequence proof then "
                   "forces, and what would falsify or remedy "
                   "the premise package.</p></div>")
        for _lt in physics["lab_theorems"]:
            assert _lt["human_refereed"] is False
            assert _lt["experiments_claimed"] is False
            out.append(
                '<div class="prose"><p><strong>'
                + e(_lt["lab_id"]) + " · Theorem "
                + e(_lt["theorem"]) + " — "
                + e(_lt["title"]) + "</strong> "
                + "(not human-refereed; no experiments "
                + "claimed)</p>"
                + "<p><strong>Assumption.</strong> "
                + e(_lt["assumption"]) + "</p>"
                + "<p><strong>Consequence.</strong> "
                + e(_lt["consequence"]) + "</p>"
                + "<p><strong>Falsifier or remedy.</strong> "
                + e(_lt["falsifier_or_remedy"]) + "</p>"
                + "<p>Source: " + e(_lt["source"])
                + "</p></div>")
        out.append('<h4 class="sub-block">4.11 Sources for '
                   "Part 4</h4><ul>")
        for _src in physics["sources"]:
            out.append('<li><a href="' + e(_src["url"]) + '">'
                       + e(_src["title"]) + "</a> — "
                       + e(_src["authors"]) + ", "
                       + e(_src["venue"]) + " ("
                       + str(_src["year"]) + ").</li>")
        out.append("</ul>")
    out.append(
        '<div class="prose"><p>Standards followed in this guide: '
        "ISO 80000-2:2019 (mathematical signs and symbols) for "
        "notation conventions; Hammack, <em>Book of Proof</em>, "
        "for proof techniques and common mistakes; Mathlib4 / "
        "Lean 4.36.0 conventions (0 ∈ ℕ, Irrational, IsLUB, "
        "StrictMono, Filter.Tendsto, Nat.find) for the Formal-tab "
        "entries. Where a textbook convention and MATHNET's "
        "usage differ, MATHNET's usage is stated.</p></div>")
    return "".join(out)

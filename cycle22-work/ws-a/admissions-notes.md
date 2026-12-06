# MATHNET Cycle 22 — WS-A admissions notes

Date: 2026-12-06. Workstream: WS-A (admissions bundle), disk-only.
Bundle: `cycle22-work/ws-a/admissions-bundle.json` (built by
`build_bundle22.py`, re-runnable). Staging:
`stage_model22.py`. Validation: `validate_bundle.py` —
**PASS 1011 / FAIL 5** (run 2026-12-06; all 5 FAILs are
the WS-B VerifyClassics whitespace-formatting blocker in
§8 — every bundle-content check passes; see §8 for mode and
honest limits).

Method. Every SRC source below was opened live with
`browser.open` on 2026-12-06 (~19:53–19:54 UTC); quoted lines
are copied from the fetched page text and are also recorded
in each SRC record's `verified_live`. Declarations were
re-verified by local grep: Mathlib at
`lean-test/leantest/.lake/packages/mathlib/` (rev fc4f59e)
and Lean core at the 4.36.0 toolchain sources
(`~/.elan/toolchains/leanprover--lean4---v4.36.0/src/lean/Init/…`,
commit 611c117b). Axiom sets for MN-FML-000028/29/30 and the
Division Algorithm tactic proof are WS-B's observed values
(`cycle22-work/ws-b/axioms-observed.json`,
`cycle22-work/ws-b/divalg-example.final.txt`; WS-B direct
Lean run finished 2026-12-06T20:00:21Z, exit code 0).
Truth bar: no quote, date, or credit below is asserted
without a source opened live or a local grep; where a
coordinator-fixed credit/date could not be fully verified
from opened sources, the verification scope is stated
plainly.

Bundle counts: theorems 5, proofs 10, formal_proofs 7,
sources 10, contributors 4, dependencies 14,
pathways_updated 2, guided_paths 2. Staged totals (after
WS-B mints + coordinator integration): theorems 26,
proofs 48, formal_proofs 30, verification_runs 31,
dependencies 52, sources 68, contributors 26, concepts 7,
pathways 4, guided_paths 3.

---

## 1. MN-THM-000022 — Well-Ordering Principle

Statement: `∀ {s : Set ℕ}, s.Nonempty → ∃ a ∈ s, ∀ x ∈ s, a ≤ x`.
Field "Set theory & logic", level 2, discipline "set theory"
(model has no "foundations" discipline value; Cantor
precedent). Legacy id `well-ordering`.

### Sources opened live

- **MN-SRC-000059** — Wikipedia, "Well-ordering principle",
  https://en.wikipedia.org/wiki/Well-ordering_principle
  (party: Wikipedia community; peer_reviewed "no").
  Statement: "the well-ordering principle states that every
  non-empty subset of nonnegative integers contains a least
  element". Induction link: "in Peano arithmetic … the
  principle is derived from the principle of mathematical
  induction, which is itself taken as basic".
  Smallest-counterexample form: "the set of counterexamples
  is non-empty and thus contains a smallest counterexample
  … This mode of argument is the contrapositive of proof by
  complete induction".
- **MN-SRC-000060** — Brilliant, "The Well-ordering
  Principle", https://brilliant.org/wiki/the-well-ordering-principle/
  (party: Brilliant; page states Updated: 2019-01-08).
  Statement: "Every nonempty subset S of the positive
  integers has a least element". Failure cases: "not true
  for subsets of the integers (in which there are
  arbitrarily small negative numbers) or the positive real
  numbers (in which there are elements arbitrarily close to
  zero)". Equivalence: "First, here is a proof of the
  well-ordering principle using induction" (strong induction
  on the complement), and conversely induction from
  well-ordering via the least counterexample.

Third status party: MN-SRC-000008 (Mathlib), per the
three-party rule; `status_sources` = [59, 60, 8].

### Declaration verification

- `Nat.find_spec`, Mathlib/Data/Nat/Find.lean:70 —
  `protected theorem find_spec : p (Nat.find H)` with
  variables `{p : ℕ → Prop} [DecidablePred p] (H : ∃ n, p n)`;
  doc: "Nat.find_spec is the proof that Nat.find hp
  satisfies p". Axioms: **[]** (WS-B observed: "does not
  depend on any axioms").
- `Nat.find_min'`, Mathlib/Data/Nat/Find.lean:78 —
  `protected theorem find_min' {m : ℕ} (h : p m) : Nat.find H ≤ m`.
  Axioms: **[]**.
- `Nat.find` itself is the protected def at line 67, built
  from `Nat.findX` by well-founded recursion in the same
  file. The example opens `classical` to supply decidability
  for an arbitrary set `s`, takes `a := Nat.find hs`,
  membership from `Nat.find_spec`, minimality from
  `Nat.find_min'`. Two FML records (24, 25) share one
  `lean_source`; MN-FML-000025 is labelled "Companion
  declaration in the same formalisation" in its
  `mathlib_line_note` (Gemini Cycle 21 cosmetic note).
  Main proof MN-PRF-000039 points at MN-FML-000024 so
  derived Level 4 shows the conjunction.
- VRF mapping: MN-VRF-000025↔FML24, MN-VRF-000026↔FML25
  (WS-B mints).

### Credit reasoning

Author: `"unknown"` (Rational Root precedent) with
`author_note`: a classical property of ℕ, equivalent to
induction; no traced first proof is claimed. Both opened
sources present it as a basic/derived principle of Peano
arithmetic, not as a dated discovery. The note also records
the disambiguation from the set-theoretic well-ordering
theorem (every set can be well-ordered, equivalent to the
axiom of choice) — Brilliant's disambiguation — so the two
are never conflated in the app. Date field: "unknown
(classical property of the natural numbers, equivalent to
induction)".

### Proof routes

- MN-PRF-000039 (main): induction ⟹ well-ordering by
  contradiction — strong induction: if S is nonempty with
  no least element, every n ∉ S, contradiction. Author
  unknown.
- MN-PRF-000040 (independent): least-witness construction —
  `Nat.find`'s decidable search finds the least witness;
  classical extension to arbitrary sets. Author unknown.

### Edge reasoning

- MN-DEP-000039 WO→c-induct `proves_using` (SRC-000060):
  main proof is strong induction; Brilliant's equivalence
  proof and Wikipedia's Peano-arithmetic derivation quoted
  in the DEP notes.
- MN-DEP-000040 WO→c-contra `proves_using` (SRC-000060):
  main proof is by contradiction (assume no least element,
  derive S = ∅).
- Prerequisites [] (both edges are to concepts);
  dependents [MN-THM-000023] via MN-DEP-000041.

### Deviations

None. Technique bucket (coordinator to add to
`model/evidence_layers.py`): `well-ordering` → Induction.

---

## 2. MN-THM-000023 — Division Algorithm

Statement: `∀ (m n : ℕ), 0 < n → ∃ q r : ℕ, m = n * q + r ∧ r < n ∧ ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r`
(existence **and** uniqueness, ℕ form). Field "Number
theory", level 2. Legacy id `division-algorithm`.

### Sources opened live

- **MN-SRC-000061** — Wikipedia, "Euclidean division",
  https://en.wikipedia.org/wiki/Euclidean_division
  (party: Wikipedia community). Statement: "Given two
  integers a and b, with b≠0, there exist unique integers q
  and r such that a=bq+r and 0≤r<|b|". History: "Although
  "Euclidean division" is named after Euclid, it seems that
  he did not know the existence and uniqueness theorem, and
  that the only computation method that he knew was the
  division by repeated subtraction". Existence: "Let q and
  r be such a pair of numbers for which r is nonnegative
  and minimal" and "Other proofs use the well-ordering
  principle". Uniqueness: "b(q−q′)=r′−r … |r′−r|<|b| …
  r′−r=0".
- **MN-SRC-000062** — Andrew Lutz, Number Theory Notes
  (University of Oklahoma, Summer 2016),
  https://math.ou.edu/~alutz/andrews-notes-0617.pdf
  (party: Andrew Lutz / University of Oklahoma;
  lecture_notes). The PDF opened successfully — no
  LibreTexts fallback was needed. Statement: "The division
  algorithm for integers says the following: Given two
  positive integers a and b … there exists unique integers
  q and r such that a = qb + r where 0 ≤ r < |b|" (PDF text
  extraction garbles the ≠ and |·| glyphs; only clean
  sentences are quoted in `verified_live`). Example:
  "Given a = 18 and b = 4, we can write 18 = 4 · 4 + 2".
  Bézout link: "The Euclidean algorithm uses the division
  algorithm for integers repeatedly"; "The proof of
  Bezout's identity also follows from the extended
  Euclidean algorithm". Strong induction: "The Second
  Principle of Mathematical Induction … is also sometimes
  called strong induction".

Third status party: MN-SRC-000008 (formal-source party
record; the declarations themselves are Lean core — see
below).

### Declaration verification (Lean core, not Mathlib)

- `Nat.div_add_mod`, Init/Data/Nat/Div/Basic.lean:241 —
  `theorem div_add_mod (m n : Nat) : n * (m / n) + m % n = m`
  (namespace Nat). Axioms: **[propext]** (WS-B observed).
- `Nat.mod_lt`, Init/Prelude.lean:2418 — `x % y < y` when
  `0 < y`. Axioms: **[]**.
- Both FMLs (26, 27) carry `"declaration_home": "lean_core"`,
  `mathlib_file` = the true Init path, and a
  `mathlib_line_note` stating plainly the declaration is
  Lean core (toolchain 4.36.0, commit 611c117b), NOT
  Mathlib, and why: Mathlib has no `EuclideanDomain ℕ`
  instance (verified by grep of Mathlib
  Algebra/EuclideanDomain — no ℕ instance exists), so there
  is no Mathlib declaration stating the ℕ division
  algorithm as existence-plus-uniqueness. Coordinator:
  View-in-Lean permalinks for these two must point at
  lean4 core, not mathlib4 (WS-B's `build_prototype.py`
  update already keys off `declaration_home`).
- `lean_source`: statement is the coordinator-fixed text;
  tactics are WS-B's final
  (`cycle22-work/ws-b/divalg-example.final.txt`, read
  before finalising the bundle; bundle FML lean_source
  equals it verbatim — validator-checked). WS-A's proposal
  (`divalg-example.lean.txt`) had the same statement and
  existence part; WS-B adjusted only the uniqueness
  tactics (via `Nat.div_eq_of_lt_le`, `Nat.mul_add_mod`,
  `Nat.mod_eq_of_lt`). Statement unchanged.
- VRF mapping: MN-VRF-000027↔FML26, MN-VRF-000028↔FML27.

### Credit reasoning

Author: `"unknown"` with `author_note`: division by
repeated subtraction is implicit in Euclid's Elements VII
(c. 300 BCE) — propositions VII.1–2 find the greatest
common measure by anthyphairesis, "the less being
continually subtracted in turn from the greater" (verified
live, §7) — but Wikipedia is explicit Euclid apparently
did not know the existence-and-uniqueness theorem as
stated; the stated theorem with uniqueness is the later
textbook form (the term "Euclidean division" is 20th
century). No first-proof claim. Date field: "unknown
(implicit in Euclid, Elements VII, c. 300 BCE; stated form
later)".

Deviation (source wins): the coordinator brief's clause
about VII.30 was softened — VII.1–2 anthyphairesis is what
was verified live; VII.30 rests on the Book VII gcd
machinery indirectly, and the record says so rather than
claiming VII.30's proof uses the division algorithm
directly.

### Proof routes

- MN-PRF-000041 (main): well-ordering — least element of
  {r : ∃ q, m = nq + r}; uniqueness from the bound
  argument. Author unknown.
- MN-PRF-000042 (independent): strong induction on m
  (m < n trivial; else apply to m − n). Author unknown.

### Edge reasoning

- MN-DEP-000041 Div→WO `proves_using` (SRC-000061):
  main proof takes the least candidate remainder;
  Wikipedia's minimal-remainder existence proof and
  "Other proofs use the well-ordering principle" quoted.
- MN-DEP-000042 Div→c-div `uses_definition` (SRC-000061):
  statement is divisibility language (remainder 0 is exact
  divisibility); same pattern as MN-DEP-000014
  (Bézout→c-div).
- MN-DEP-000043 Div→c-induct `proves_using`, route-scoped
  to the independent route MN-PRF-000042 (SRC-000062
  states the Second Principle / strong induction). The
  main proof does not use induction; the DEP notes say so.
- MN-DEP-000050 Bézout (MN-THM-000007)→Div `proves_using`
  (SRC-000062; authors MN-CON-000006/000007): Bézout's
  recorded main proof MN-PRF-000015 runs the extended
  Euclidean algorithm — repeated division with remainder;
  OU notes: "The Euclidean algorithm uses the division
  algorithm for integers repeatedly".
- Prerequisites [MN-THM-000022]; dependents
  [MN-THM-000007]. Existing update: Bézout prerequisites
  := ["MN-THM-000023"] (dependents unchanged).

### Deviations

Euclid VII.30 softening (above). Technique bucket:
`division-algorithm` → Direct / Constructive.

---

## 3. MN-THM-000024 — Completeness of the Real Numbers

Statement: `∀ {s : Set ℝ}, s.Nonempty → BddAbove s → ∃ x, IsLUB s x`
(least-upper-bound form). Field "Analysis", level 4.
Legacy id `completeness`.

### Sources opened live

- **MN-SRC-000063** — Wikipedia, "Least-upper-bound
  property", https://en.wikipedia.org/wiki/Least-upper-bound_property
  (party: Wikipedia community). Statement: "Every
  non-empty subset M of the real numbers R which is bounded
  from above has a least upper bound". ℚ failure:
  "{x∈Q : x²≤2} … does not have a least upper bound in Q
  (since the square root of two is irrational)". History:
  "The importance of the least-upper-bound property was
  first recognized by Bernard Bolzano in his 1817 paper
  Rein analytischer Beweis". Applications: "It can be used
  to prove many of the fundamental results of real
  analysis, such as the intermediate value theorem, the
  Bolzano–Weierstrass theorem".
- **MN-SRC-000064** — Dumas & McCarthy, *Transition to
  Higher Mathematics*, §8.5 (LibreTexts; party: LibreTexts
  / Dumas & McCarthy; textbook). Definitions: "We say that
  X is bounded above if there is M … such that (∀x∈X)
  x ≤ M"; "M is called the least upper bound for X" when
  M ≤ N for every upper bound N. Theorem 8.3: "If X is a
  non-empty subset of D and is bounded above, then X has a
  least upper bound". Proof: "Let M=⋃_{L∈X} L ⊆ Q …
  Therefore M is a Dedekind cut … It follows that M is the
  least upper bound for X". Significance: "The least upper
  bound property is the essential property of real numbers
  that permits the main theorems of calculus".

Substitution (recorded in SRC-000064 `verified_live`): the
brief's URL
`…/8.05%3A_The_Least_Upper_Bound_Property` returned **404
live** on 2026-12-06; the corrected §8.5 URL
`https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page`
was found by search and opened (same §8.5, Theorem 8.3).
SRC-000064 records the corrected URL.

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `Real.exists_isLUB`,
  Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54 —
  `theorem exists_isLUB (hne : s.Nonempty) (hbdd : BddAbove s) : ∃ x, IsLUB s x`
  (namespace Real). Axioms: **[propext, Classical.choice,
  Quot.sound]** (WS-B observed).
- Route honesty (recorded on MN-FML-000028): Mathlib's
  proof follows the Cauchy-construction route recorded as
  the independent proof MN-PRF-000044 — it builds the
  rational Cauchy sequence g(n) = f(n)/n from greatest
  integers f(n) (`Int.exists_greatest_of_bdd`) and takes
  the supremum to be `mk g`. The proof internally uses
  `exists_int_gt` / `exists_nat_gt`; there is no
  circularity, because `Real.instArchimedean` is proved
  first from Cauchy-sequence boundedness (verified by
  reading the file). The recorded main literature route
  (Dedekind cuts) remains the main proof.
- VRF mapping: MN-VRF-000029↔FML28.

### Credit reasoning

Author: [MN-CON-000016 Bolzano, MN-CON-000023 Dedekind,
MN-CON-000013 Cantor]; date "1817 (Bolzano); 1872
(Dedekind, Cantor)". Roles verified from opened sources:
Bolzano's 1817 *Rein analytischer Beweis* first recognised
the property's importance and rests its intermediate-value
proof on a least-upper-bound principle (SRC-000063).
Dedekind constructed ℝ by cuts in 1872 (*Continuity and
Irrational Numbers*: "to every definite cut there
corresponds a definite rational or irrational number" —
Dedekind cut article, §7). Cantor constructed ℝ by
fundamental (Cauchy) sequences in 1872 (*Mathematische
Annalen* 5, pp. 123–132 — §7). The 1872 constructions turn
completeness from a recognised principle into a theorem
about the constructed ℝ.

Deviation noted, author list unchanged: Joseph Bertrand's
1849 anticipation of cuts (Dedekind cut article, §7) is
recorded in the author note; Bertrand did not construct ℝ,
so he is not added as an author.

New contributor MN-CON-000023: Richard Dedekind,
"Germany, 19th century" (source: Dedekind cut article).

### Proof routes

- MN-PRF-000043 (main): Dedekind cut boundary — the
  supremum is the cut point M = ⋃L; existence from the cut
  construction (Dumas Theorem 8.3 proof). Author
  MN-CON-000023, 1872.
- MN-PRF-000044 (independent): Cauchy-sequence route —
  Mathlib's construction; supremum via Cauchy sequences.
  Author MN-CON-000013, 1872.

### Edge reasoning

- MN-DEP-000044 Comp→c-cont `depends_on` (SRC-000064;
  author MN-CON-000023): completeness is the second half
  of the c-cont concept ("the real numbers have no gaps —
  every non-empty bounded set of reals has a least upper
  bound"); the theorem is that definition made true for ℝ.
- MN-DEP-000051 IVT (MN-THM-000016)→Comp `proves_using`
  (SRC-000063): IVT's recorded main proof MN-PRF-000027
  takes c = sup{x : f(x) < s} — "By completeness of ℝ,
  c = sup S exists"; SRC-000063's applications prove IVT
  the same way.
- Prerequisites [] (concept edge only); dependents
  [MN-THM-000025, MN-THM-000026, MN-THM-000016]. Existing
  update: IVT prerequisites :=
  ["MN-THM-000024", "MN-THM-000025"].

### Deviations

Dumas URL substitution (above); Bertrand 1849 note
(above). Technique bucket: `completeness` → Direct /
Constructive (the main route builds the cut union).

---

## 4. MN-THM-000025 — Archimedean Property

Statement: `∀ (x : ℝ), ∃ n : ℕ, x < n`. Field "Analysis",
level 4. Legacy id `archimedean`.

### Sources opened live

- **MN-SRC-000065** — Wikipedia, "Archimedean property",
  https://en.wikipedia.org/wiki/Archimedean_property
  (party: Wikipedia community). Statement: "Let x be any
  element of K. Then there exists a natural number n such
  that n>x" and "given two positive numbers x and y, there
  is a positive integer n such that nx>y". History:
  "Because Archimedes credited it to Eudoxus of Cnidus it
  is also known as the "Theorem of Eudoxus""; Elements V
  Definition 4: "Magnitudes are said to have a ratio to
  one another which can, when multiplied, exceed one
  another"; "It was Otto Stolz who gave the axiom of
  Archimedes its name because it appears as Axiom V of
  Archimedes' On the Sphere and Cylinder" (named "in the
  1880s"). Completeness route: "the non-existence of
  nonzero infinitesimal real numbers is implied by the
  least upper bound property". Construction route: "By
  this construction, the field of real numbers is
  Archimedean both as an ordered field and as a normed
  field".
- **MN-SRC-000066** — Zakon, *Mathematical Analysis*,
  §2.5 (LibreTexts; party: LibreTexts / Zakon; textbook).
  Theorem 1: "Any complete field F (e.g., E¹) is
  Archimedean … there is a natural n∈F such that nx>y".
  Proof: "(by contradiction) Suppose this fails …
  A={nx | n∈N} … by the assumed completeness of F, A has a
  supremum, say, q=sup A … q−x is another upper bound …
  This is impossible, however, since q=sup A is the least
  upper bound of A". Corollary 1: "(∀y∈F)(∃m,n∈N)
  −m<y<n". Framing: "Archimedes was first to observe that
  even a large distance y can be measured by a small
  yardstick x".

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `exists_nat_gt`,
  Mathlib/Algebra/Order/Archimedean/Defs.lean:76 —
  `theorem exists_nat_gt (x : R) : ∃ n : ℕ, x < n` for
  `[Semiring R] [PartialOrder R] [IsStrictOrderedRing R]
  [Archimedean R]`; the example instantiates R := ℝ.
  Axioms: **[propext, Classical.choice, Quot.sound]**
  (WS-B observed).
- Route honesty (recorded on MN-FML-000029): the ℝ
  instance `Real.instArchimedean` follows the construction
  route recorded as MN-PRF-000046 (`archimedean_iff_rat_le`
  via `CauSeq.bounded'` — a bounded Cauchy sequence has an
  integer bound). The recorded main proof (completeness ⟹
  Archimedean) is the literature route, not Mathlib's.
- VRF mapping: MN-VRF-000030↔FML29.

### Credit reasoning

Author: [MN-CON-000024 Eudoxus, MN-CON-000025
Archimedes]; date "c. 4th century BCE (Eudoxus); c. 225
BCE (Archimedes)". Eudoxus of Cnidus (c. 390–c. 340 BCE,
4th century BCE — §7) is credited by Archimedes himself;
the property is Elements V Definition 4 (SRC-000065).
Archimedes (c. 287–c. 212 BCE — §7) states it as Axiom V
of *On the Sphere and Cylinder* (SRC-000065); Zakon
credits Archimedes as "first to observe" the yardstick
form. Otto Stolz gave it the name "Archimedean" in the
1880s (SRC-000065).

Deviations (source wins, verification scope stated):
- Stolz naming: the coordinator brief said 1883; the
  opened Wikipedia source says Stolz named it "in the
  1880s". The record uses the source wording "in the
  1880s"; 1883 is within the sourced decade but is not
  asserted without a source.
- Archimedes "c. 225 BCE": coordinator-fixed dating of
  *On the Sphere and Cylinder*; what was verified live is
  the lifespan c. 287–212 BCE and the Axiom V attribution.
  The treatise dating itself was not independently
  verified from an opened source and is recorded as
  coordinator-fixed within the verified lifespan.

New contributors: MN-CON-000024 Eudoxus of Cnidus
("4th century BCE"), MN-CON-000025 Archimedes
("3rd century BCE").

### Proof routes

- MN-PRF-000045 (main): from completeness — sup ℕ
  argument by contradiction (Zakon Theorem 1: q = sup A,
  q − x a smaller bound, contradiction). Author unknown
  (the completeness ⟹ Archimedean derivation is standard
  textbook material; no first-proof claim).
- MN-PRF-000046 (independent): construction route — a
  real is a limit of rationals; a bounded Cauchy sequence
  has an integer bound (Mathlib's instance). Author
  MN-CON-000013, 1872.

### Edge reasoning

- MN-DEP-000045 Arch→Comp `proves_using` (SRC-000066):
  main proof derives Archimedean from completeness
  (Zakon Theorem 1 quoted in DEP notes).
- MN-DEP-000046 Arch→c-contra `proves_using`
  (SRC-000066): main proof is by contradiction ("(by
  contradiction) Suppose this fails"). The independent
  construction route does not use contradiction; the edge
  records the main route.
- MN-DEP-000052 IVT→Arch `proves_using`, route-scoped to
  IVT's bisection route MN-PRF-000028 (source
  MN-SRC-000044, UCLA): bisection needs interval lengths
  (b−a)/2ⁿ → 0 so the nested intervals close on one
  point — the Archimedean step. IVT's main proof
  MN-PRF-000027 does not use it; the DEP notes say so
  (MN-DEP-000025 route-scoped precedent).
- Prerequisites [MN-THM-000024]; dependents
  [MN-THM-000026, MN-THM-000016].

### Deviations

Stolz 1880s wording; Archimedes c. 225 BCE scope (both
above). Technique bucket: `archimedean` → Contradiction.

---

## 5. MN-THM-000026 — Bolzano–Weierstrass Theorem

Statement: `∀ {s : Set ℝ}, Bornology.IsBounded s → ∀ {x : ℕ → ℝ}, (∀ n, x n ∈ s) → ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)`.
Field "Analysis", level 4. Legacy id
`bolzano-weierstrass`.

### Sources opened live

- **MN-SRC-000067** — Wikipedia, "Bolzano–Weierstrass
  theorem",
  https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem
  (party: Wikipedia community). Statement: "The theorem
  states that each infinite bounded sequence in ℝn has a
  convergent subsequence". History: "It was actually first
  proved by Bolzano in 1817 as a lemma in the proof of the
  intermediate value theorem. Some fifty years later the
  result was identified as significant in its own right,
  and proven again by Weierstrass". Peak proof: "Every
  infinite sequence (xn) in R has an infinite monotone
  subsequence" via "peak index", then "It follows from the
  monotone convergence theorem that this subsequence
  converges". Nested-intervals proof: "Because we halve
  the length of an interval at each step, the limit of the
  interval's length is zero … Thus there is a subsequence
  of (xn) that converges to x".
- **MN-SRC-000068** — Boman & Rogers, *Real Analysis*,
  §7.3 (LibreTexts; party: LibreTexts / Boman & Rogers;
  textbook). Statement: "Let (xn) be a sequence of real
  numbers such that xn∈[a,b], ∀n. Then there exists
  c∈[a,b] and a subsequence (xnk), such that lim xnk = c".
  Bisection: "either xn∈[a1,m1] for infinitely many n or
  xn∈[m1,b1] for infinitely many n … b2−a2=½(b1−a1)" and
  "lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By properties
  1-5 and the NIP, there exists a unique c". Example:
  "(−1)^n = (−1,1,−1,1,…) does not converge, but the
  subsequence (−1)^{2k} = (1,1,1,…) converges".
  Attribution: "introduced by Bernhard Bolzano and, later,
  independently proven by Karl Weierstrass".

Substitution note: the brief's Chapter 7 URL was opened
and §7.3 opened within it; SRC-000068 records the §7.3
URL
`https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem`.

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `tendsto_subseq_of_bounded`,
  Mathlib/Topology/MetricSpace/Sequences.lean:39 —
  `theorem tendsto_subseq_of_bounded (hs : IsBounded s) {x : ℕ → X} (hx : ∀ n, x n ∈ s) : ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (x ∘ φ) atTop (𝓝 a)`
  for X a proper metric space; doc: "A version of
  Bolzano-Weierstrass: in a proper metric space (e.g.
  ℝ^n), every bounded sequence has a converging
  subsequence". The example instantiates X := ℝ. Axioms:
  **[propext, Classical.choice, Quot.sound]** (WS-B
  observed).
- Route honesty (recorded on MN-FML-000030): Mathlib's
  proof runs through sequential compactness of `closure s`
  (`IsSeqCompact` in a proper space) — neither the
  bisection nor the peak route. The recorded literature
  routes remain the main/independent proofs.
- VRF mapping: MN-VRF-000031↔FML30.

### Credit reasoning

Author: [MN-CON-000016 Bolzano, MN-CON-000026
Weierstrass]; date "1817 (Bolzano); 1860s (Weierstrass)".
Bolzano first proved it in 1817 as a lemma in the
intermediate value theorem; "some fifty years later …
proven again by Weierstrass" (SRC-000067). Weierstrass's
independent proof is dated to the 1860s (coordinator-fixed
dating, consistent with "some fifty years later" than
1817; Boman & Rogers confirm "later, independently proven
by Karl Weierstrass" without a year). New contributor
MN-CON-000026: Karl Weierstrass, "19th century".

### Proof routes

- MN-PRF-000047 (main): bisection — nested intervals;
  completeness gives the point (NIP), Archimedean shrinks
  lengths to 0. Author MN-CON-000016, 1817.
- MN-PRF-000048 (independent): monotone subsequence —
  peak argument + bounded monotone convergence via
  completeness. Author unknown (the peak/monotone route
  is standard textbook material; no first-proof claim).

### Edge reasoning

- MN-DEP-000047 BW→Comp `proves_using` (SRC-000068;
  author MN-CON-000016): bisection obtains the limit
  point from completeness — "By properties 1-5 and the
  NIP, there exists a unique c" (NIP is completeness:
  sup{aₖ}); the monotone route likewise lands via
  completeness.
- MN-DEP-000048 BW→Arch `proves_using` (SRC-000068;
  author MN-CON-000016): interval lengths must shrink to
  0 — "lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0" is the
  Archimedean step (2^{k−1} exceeds any bound).
- MN-DEP-000049 BW→c-cont `depends_on` (SRC-000067;
  author MN-CON-000016): statement is about convergence
  and closure in ℝ — c-cont territory.
- Prerequisites [MN-THM-000024, MN-THM-000025];
  dependents [].

### Deviations

Boman §7.3 URL recorded (above); Weierstrass "1860s"
dating scope (above). Technique bucket:
`bolzano-weierstrass` → Direct / Constructive.

---

## 6. Pathways, guided paths, existing updates

- **MN-PTH-000002** appends [MN-THM-000022, MN-THM-000023]
  (both level 2, matching the pathway level); Division's
  prerequisite Well-Ordering is earlier in the same
  pathway. Full replacement record in the bundle; base
  `revision_history` retained (no hand-bump —
  `regenerate_chain` is the only writer).
- **MN-PTH-000004** steps :=
  [MN-THM-000024, MN-THM-000025, MN-THM-000016,
  MN-THM-000026, MN-THM-000021] (topological: Archimedean
  after Completeness; IVT after both new prerequisites;
  BW after Completeness + Archimedean).
- Pathway-order rule check: every new prerequisite is
  earlier in its pathway or in an earlier pathway (Bézout
  in PTH-000003 gains Division Algorithm from the earlier
  PTH-000002). Pre-existing anomaly untouched and noted
  by the validator: √2 (MN-THM-000002) sits in
  PTH-000002/000003 with prerequisite FTA later in
  PTH-000003 (base state since Cycle 13; not a Cycle 22
  change).
- **MN-GP-000002 "From Peano Axioms to FTA"**: c-induct →
  WO (MN-PRF-000039) → DivAlg (MN-PRF-000041) → Bézout
  (MN-PRF-000015) → Euclid (MN-PRF-000014) → FTA
  (MN-PRF-000013). Every theorem adjacency is DEP-backed
  (DEP-000041, DEP-000050, DEP-000013, DEP-000012); the
  opening step is a concept. Lede, per-step notes, closing
  authored; status PROVED.
- **MN-GP-000003 "Building the Real Numbers"**: √2
  MN-THM-000002 (MN-PRF-000005) → Completeness
  (MN-PRF-000043, link "motivates") → Archimedean
  (MN-PRF-000045) → IVT (MN-PRF-000027) → BW
  (MN-PRF-000047, link "motivates"). Exactly two
  "motivates" links, each labelled in words in its step
  note: Completeness after √2 (the rational gap motivates
  completeness; no DEP Comp→√2 exists) and BW after IVT
  (BW's DEPs are to Completeness + Archimedean, not IVT).
  Arch→Comp (DEP-000045) and IVT→Arch (DEP-000052) back
  the middle adjacencies (T18b).
- Existing updates: Bézout prerequisites :=
  ["MN-THM-000023"]; IVT prerequisites :=
  ["MN-THM-000024", "MN-THM-000025"] (dependents
  unchanged in both). T13f symmetry re-checked across
  the whole staged graph by the validator.
- Graph positions (provisional, for the Cycle 22 layout
  pass to verify): WO {620,430}, DivAlg {300,330},
  Completeness {745,290}, Archimedean {745,410},
  BW {745,540} — near the Cantor/c-induct, Bézout/Euclid,
  and Analysis clusters respectively; all distinct from
  existing coordinates.
- Levels 0–2 authored per theorem with recomputed
  numbers (WO: S={11,3,7,25,3,18} least 3; DivAlg:
  17=3·5+2, 18=4·4+2, remainder chain
  {17,14,11,8,5,2}; Completeness: 1.5²=2.25,
  1.45²=2.1025, 1.42²=2.0164, 1.41²=1.9881; Archimedean:
  101>100.7, 4·0.3=1.2>1, 1/101≈0.0099<0.01; BW: (−1)ⁿ,
  1/1024<0.001, 1/(n+1)→0∉(0,1)). L2 provenance
  "main-proof". `computational_checks` in the bundle is a
  placeholder; `stage_model22.py` refreshes all 26 from
  the WS-B comp run (all five new theorems PASS in
  `cycle22-work/ws-b/comp-checks-run.json`).

## 7. Supplementary verification (not SRC records)

The SRC count is fixed at 10, so the following pages were
opened live for credit/date verification only and are
**not** bundle SRC records; facts taken from them are
recorded in the relevant `author_note` / contributor
records:

- Wikipedia "Completeness of the real numbers",
  "Dedekind cut" (Dedekind 1872: "to every definite cut
  there corresponds a definite rational or irrational
  number"; Bertrand 1849 anticipation), "Construction of
  the real numbers" (Cantor/Méray, Dedekind/Bertrand,
  Weierstrass within a few years).
- Wikipedia "Eudoxus of Cnidus" (c. 390–c. 340 BC;
  "Archimedean property, definition 4 of Elements Book V,
  was credited to Eudoxus by Archimedes") and "Archimedes"
  (c. 287–c. 212 BC).
- Cantor 1872 verification (TCD HistMath: *Mathematische
  Annalen* 5, pp. 123–132 (1872), Cauchy-sequence
  construction; MAA on fundamental sequences).
- Euclid Book VII verification (VII.1 "the less being
  continually subtracted in turn from the greater"; VII.2
  greatest common measure; anthyphairesis).

## 8. WS-B coordination, validation, honest limits

- WS-B artefacts consumed: `divalg-example.final.txt`
  (bundle DivAlg `lean_source` equals it verbatim;
  statement identical to WS-A's proposal, uniqueness
  tactics adjusted by WS-B), `axioms-observed.json`
  (FML28/29/30 axioms = [propext, Classical.choice,
  Quot.sound]; WO FMLs []; core FMLs [propext] / [] —
  all match the bundle), `comp-checks-run.json` (25 pass,
  1 not_applicable, 0 fail; all five new theorems pass).
  WS-B direct Lean run: exit 0, finished
  2026-12-06T20:00:21Z.
- **WS-B mints + pipeline (done; coordinator merge
  pending):** WS-B minted MN-VRF-000025..31 at 20:02 to
  `cycle22-work/ws-b/vrf-mints.json` (key parity with base
  verification_runs; FML mapping, axioms, and
  `build_result` all validator-checked) and the pipeline
  run PASSed (47 checks, 30 declarations;
  `verifyclassics_sha256` 588fa880… matches the WS-B
  `VerifyClassics.lean` on disk; every mint's environment
  manifest pins that SHA). Per WS-B's `mint_vrf22.py`,
  the coordinator merges `vrf_mints` +
  `bundle_notes.pipeline_run` into the bundle at
  integration — WS-A's bundle deliberately leaves
  `vrf_mints` out. The comp run is now integrated at
  `model/comp-checks-run.json`. `stage_model22.py` with
  default paths therefore still fails clearly (bundle
  mints absent) until the coordinator merge; the
  validator's coordinator-merge preview (merged scratch
  bundle + integrated comp artefacts through the real
  staging path) stages cleanly: counts
  26/48/30/31/52/68/26/7/4/3, environment pin, scope
  note, SRC-000008 update, comp pass and six-layer
  75 / 5-of-6 / gate for all five new theorems. L3
  derivation uses the real preview mints, not
  placeholders.
- **VerifyClassics formatting (the 5 validation FAILs;
  coordinator decision required):** bundle `lean_source`
  texts follow the coordinator-fixed multi-line texts
  verbatim. WS-B's `VerifyClassics.lean` writes the
  WO/Completeness/Archimedean/BW examples in single-line
  forms. The validator proves the examples are
  token-identical (whitespace-normalised PASS for all 7
  FMLs; DivAlg FMLs are verbatim), but verbatim presence
  FAILs for MN-FML-000024/25/28/29/30. Cycle 21
  precedent (checked 2026-12-06): every FML
  `lean_source` appears verbatim in `VerifyClassics.lean`.
  Two resolutions: (a) WS-B reformats the four examples
  to the bundle texts verbatim, then re-runs the
  pipeline and re-mints (the current mints pin SHA
  588fa880… in their environment manifests, so reformat
  without re-mint would stale them); or (b) the
  coordinator accepts the file forms and WS-A rebuilds
  the bundle with those `lean_source` texts (the DivAlg
  precedent: bundle follows WS-B's final text). Until
  one is chosen, the displayed sources and the pinned
  file differ in whitespace only. Recorded in
  `bundle_notes.verifyclassics_formatting`.
- Validation result: **PASS 1011 / FAIL 5** (the 5
  formatting FAILs above; every bundle-content check
  passes) — key parity
  (theorem records 33 keys; FMLs differ only by
  `declaration_home` on the two core records), ID
  allocation, reference resolution, T13f symmetry +
  acyclicity over the staged 26-theorem graph, pathway
  order (√2 anomaly noted, pre-existing), guided-path
  T18 + T18b, six-layer day-1 derivation via
  `model/evidence_layers.py` (each new theorem: L1/L2/L3/
  L5/L6 present, L4 absent, strength 75, depth 5/6,
  Established gate passes; all 21 existing theorems keep
  L3), FML binding (exact lean texts, VRF mapping,
  axioms vs WS-B observed, mint-preview checks,
  token-identical VerifyClassics examples), scope_note
  Twenty-six with the NQE sentence verbatim,
  MN-SRC-000008 supports update, stage-script
  clear-failure behaviour on default paths plus a clean
  coordinator-merge preview staging, and
  canonical-untouched hashes (canonical model ==
  Cycle 21 base; chain anchor == base anchor).
  `model/build_prototype.py` differs from the c21
  baseline due to WS-B/coordinator Cycle 22 work (v22
  output + `declaration_home` lean_core permalink
  handling) — WS-A did not edit it; the validator notes
  this rather than failing.
- Honest limits: L4 (independent human review) is absent
  for all five new theorems (0 reviews; "human checked"
  remains held back, MN-BL-11). Three formalisations use
  Mathlib construction routes rather than the recorded
  main literature routes (recorded on each FML and in
  `bundle_notes.mathlib_route_honesty`). Graph positions
  are provisional pending the layout pass. The Stolz
  "1880s", Archimedes c. 225 BCE, and Weierstrass "1860s"
  datings carry the verification scopes stated in §4–§5.
  No canonical file was edited by WS-A; integration
  (coordinator merge of WS-B mints + pipeline_run into
  the bundle, the VerifyClassics formatting decision,
  TECHNIQUE_BUCKET entries, target-queue removal, T16
  re-pin, one `regenerate_chain` from the Cycle 21
  base) is the coordinator's step, and
  `stage_model22.py` prints that command with the
  Cycle 22 reason. Scratch files from validation
  (`merged-bundle-scratch.json`,
  `staged-model22-scratch.json`) are previews only and
  must not be integrated as-is.

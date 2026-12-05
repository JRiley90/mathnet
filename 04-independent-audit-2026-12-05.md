# MATHNET — Independent Audit Package

**Project:** MATHNET — The Global Mathematical Intelligence Network
**Owner:** Jake Riley (UK)
**Audit date:** 5 December 2026
**Auditor:** Muse (independent audit; evidence collection only)
**Frozen specification authoritative:** `02-technical-specification.md`, FROZEN 5 December 2026 ~4:42pm
**Spend:** £0. No spending, no publishing, no specification changes, no features added by this audit.
**Method:** source of truth is only what exists on disk in `workspace/commercial/mathnet/` and in the Muse web artifact (slug `mathnet-mathematical-intelligence-network`), as exported on 5 Dec 2026. Nothing was invented. Where something does not exist it is marked **NOT CREATED**; where it cannot be accessed it is marked **NOT ACCESSIBLE**.

---

## 1. Live prototype URL

**Status: NOT DEPLOYED / NOT SHARED.**

`artifact.status` for slug `mathnet-mathematical-intelligence-network` (checked 5 Dec 2026) reports:

- `share.shared: false`
- `share.url: null`
- No build running.
- One saved version, `v1`, `live: true` (live inside Muse only), created 5 Dec 2026, operation `create`.

There is no public URL. The prototype exists only as a Muse-hosted web artifact, viewable by Jake in Muse via its artifact card (card widget id `web-artifact-build-completed-dd1be71e-55ee-44a5-977f-79430fba20f4`). No public link was shared, and this audit did **not** share it.

## 2. GitHub repository URL

**Status: NOT CREATED.**

No GitHub repository for MATHNET exists. Searched:

- All four `.md` files in `workspace/commercial/mathnet/` — no MATHNET GitHub URL; the only `github.com` mentions are third-party references (Mathlib, arXiv docs, OEIS data) in `01-research-feasibility.md`, and a `curl -sI https://github.com` connectivity check in `03-lean-test.md`.
- Workspace-wide search for `github.com/…mathnet` / `mathnet…github.com` — no matches.
- No repository, no remote, no clone of a MATHNET repo on disk. The only `.git` directory in the project is the one created by `lake init leantest` inside `lean-test/leantest/` (see §3); it is a local Lake project git repo, not a MATHNET repository, and its HEAD is `ref: refs/heads/master` with no remote recorded in the files examined.

## 3. Complete project directory tree

Tree of `workspace/commercial/mathnet/`, as listed 5 Dec 2026. `.lake` build artefacts are summarised, not listed individually (83,998 files, 4.0 GB — see below).

```
workspace/commercial/mathnet/
├── 01-research-feasibility.md
├── 02-technical-specification.md
├── 03-lean-test.md
├── README.md
└── lean-test/
    ├── Test.lean
    └── leantest/
        ├── .git/                          (Lake-init git repo; hooks, objects, refs — see note)
        ├── .github/
        │   └── workflows/
        │       └── lean_action_ci.yml
        ├── .gitignore
        ├── .lake/                         (83,998 files, 4.0 GB total — summarised)
        │   ├── build/                     (5.4 MB — compiled leantest outputs)
        │   ├── config/                    (1.5 MB)
        │   └── packages/                  (4.0 GB — see §6/§13 for contents)
        ├── Leantest/
        │   └── Basic.lean
        ├── Leantest.lean
        ├── Main.lean
        ├── README.md
        ├── lake-manifest.json
        ├── lakefile.toml
        └── lean-toolchain
```

Notes:

- `.git/` under `leantest/` is the standard scaffold created by `lake init`; its contents were listed by `find` (HEAD, branches, config, description, hooks/*.sample, info/exclude, objects, refs) but no git command was run inside it during this audit (execution-risk check on the earlier tool result), so commit history, remotes and status are **NOT ACCESSIBLE** by this audit — no claim is made about them.
- `.lake/packages/` contents (checked by listing, 5 Dec 2026): `Cli` (856 KB), `LeanSearchClient` (2.6 MB), `Qq` (12 MB), `aesop` (66 MB), `batteries` (69 MB), `importGraph` (18 MB), `mathlib` (3.8 GB), `plausible` (9.5 MB), `proofwidgets` (24 MB). See §6 and §13 on what this does and does not prove.
- No other files exist in `workspace/commercial/mathnet/` — no JSON record files, no graph data files, no test-suite files, no CI configuration beyond the Lake scaffold's `lean_action_ci.yml`. The five theorem records exist **only** as embedded JavaScript data inside the web artifact (see §4/§10).
- The exported prototype HTML (audit evidence copy) lives outside this tree at `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html` (74,839 bytes, exported 5 Dec 2026 ~5:00pm). It is an export, not a project source file.

---

## 4. The five theorem records

Source: the prototype's embedded data, extracted verbatim from the exported artifact HTML (`var PROOFS`, script block, 45,318 characters). The records do **not** exist as separate files and carry **no `MN-THM` / `MN-PRF` IDs** — the spec's ID scheme (§3.1) is not implemented in the prototype. IDs below are the prototype's own short ids (`primes`, `sqrt2`, `sum`, `pythagoras`, `nqe87`).

### 4.1 primes — Infinitude of Primes

- **Prototype id:** `primes`. **Field:** Number theory. **Level:** 2.
- **Title:** Infinitude of Primes.
- **Statement (verbatim):** "Prime numbers are more than any assigned multitude of prime numbers. In modern words: there is no largest prime — the primes never run out."
- **Plain-English version (verbatim):** "However many primes you list, there is always another one you missed. The list of primes goes on forever."
- **Author:** Euclid. **When:** c. 300 BCE. **Source:** "Euclid, Elements, Book IX, Proposition 20".
- **Technique:** "Construction, with contradiction in the modern telling".
- **Badges:** `["human","repro"]` — "Human-discovered", "Independently reproduced". **checkTag:** `lean`.
- **Proof steps (verbatim, 5 steps):**
  1. "Start with any finite list of primes — say p₁, p₂, …, pₙ. The claim is that this list can never be complete."
  2. "Multiply them all together and add 1: N = p₁·p₂·…·pₙ + 1."
  3. "N is bigger than 1, so N has at least one prime divisor — call it q. (Every whole number bigger than 1 is either prime itself or built from primes.)"
  4. "q cannot be on the list. Every listed prime divides the product exactly, so if q were listed it would divide both the product and N — and so it would divide their difference, which is 1. No prime divides 1."
  5. "So q is a prime that was not on the list. Any finite list misses at least one prime, therefore there are infinitely many primes. ∎"
- **Common mistake (verbatim):** "A common slip is claiming N itself must be prime. It doesn't — N might be a product of new primes. The proof only needs N to have a prime divisor that isn't on the list."
- **Five evidence dimensions (verbatim):**
  1. Established proof in recognised literature — **present** — "Euclid's Elements, Book IX, Proposition 20 — one of the most reprinted and studied proofs in history."
  2. Peer-reviewed publication — **absent** — "Predates the modern journal system by about 2,000 years, so there is no journal peer review to point to. Its standing comes from the literature itself, not from a modern review process."
  3. Formal Lean verification — **present** — "The result is formalised in Mathlib, Lean's shared library of formalised mathematics (the statement that the set of primes is infinite). This is separate from the core-Lean demonstration run shown in the Lean Centre."
  4. Independent reproduction — **present** — "Re-proved and re-taught continuously for over two thousand years, in countless textbooks and courses."
  5. AI contribution — **absent** — "None in the original discovery — this is a human proof from around 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
- **AI split (`aiDetail`, verbatim):** discovery — "Absent — human discovery, c. 300 BCE."; formalisation — "Machine formalisation of this classic exists in the Lean/Mathlib ecosystem; that is translation of an existing proof, not a discovery."; verification — "Not applicable as a separate AI claim in this record."
- **Ancestry — logical dependency order (`logical`, verbatim):** "Definition — prime number" (concept: "A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."); "Definition — divisibility" (concept: "What it means for one number to divide another exactly, with nothing left over."); "Fact — every number > 1 has a prime divisor" (concept: "Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."); "Construction — multiply the list and add 1" (concept: "Builds the number N that no listed prime can divide."); "Theorem — Infinitude of Primes" ("The conclusion: no finite list of primes is complete.")
- **Ancestry — historical discovery order (`historical`, verbatim):** ["c. 300 BCE", "Euclid, Elements Book IX, Proposition 20", "The earliest surviving traceable proof, written in Alexandria."]; ["1737", "Euler's analytic proof", "Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."]; ["1955", "Fürstenberg's topological proof", "A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."]
- **Alternative proofs (`alternatives`, verbatim):**
  - "Euler's analytic proof (1737)": "Euler considered the sum 1/p over all primes. If there were only finitely many primes, that sum would settle to a finite value; Euler showed it grows without bound, so the primes cannot be finite in number. A genuinely different route — analysis instead of construction." Ancestry: "Definition of prime → harmonic series behaviour → product formula for the zeta function → divergence of Σ 1/p → infinitely many primes". Evidence note: "Established in recognised literature: present (Euler's published work, 1737). Lean formalisation: the divergence result exists in the formalised analysis literature. Independent reproduction: present."
  - "Modern contradiction telling": "The version most textbooks teach today: suppose there are only finitely many primes, build N = (product of all of them) + 1, and derive a contradiction. Same heart as Euclid's construction, re-dressed as a proof by contradiction." Ancestry: "Definition of prime → assumption of a complete finite list → construction of N → contradiction → infinitely many primes". Evidence note: "Established in recognised literature: present (standard textbook form of Euclid's argument). Independent reproduction: present."

### 4.2 sqrt2 — Irrationality of √2

- **Prototype id:** `sqrt2`. **Field:** Number theory. **Level:** 3.
- **Title:** Irrationality of √2.
- **Statement (verbatim):** "√2 is irrational: there are no whole numbers p and q with √2 = p/q. The diagonal of a unit square cannot be measured exactly as a ratio of whole numbers."
- **Plain-English version (verbatim):** "No fraction — however clever — is exactly equal to the square root of 2. You can get fractions that come closer and closer, but never one that lands exactly on it."
- **Author:** "Unknown — traditionally attributed to the Pythagoreans". **When:** "Unknown (ancient; a proof appears in the tradition of Euclid's Elements, Book X)". **Source:** "Attributed to the Pythagoreans; proof preserved in the Euclidean tradition (Elements, Book X)".
- **Technique:** "Proof by contradiction, using parity (even and odd)".
- **Badges:** `["human","repro"]` — "Human-discovered", "Independently reproduced". **checkTag:** `lean`.
- **Proof steps (verbatim, 5 steps):**
  1. "Suppose the opposite: that √2 = p/q for whole numbers p and q, written in lowest terms — the fraction fully cancelled down, so p and q share no common factor."
  2. "Square both sides: p² = 2q². So p² is even, which forces p itself to be even — write p = 2r."
  3. "Substitute back: (2r)² = 2q², so q² = 2r². By the same argument, q is even too."
  4. "Contradiction: p and q are both even, so the fraction was never in lowest terms — it could have been cancelled by 2. That clashes with how we chose it."
  5. "So the supposition was impossible. No such fraction exists, and √2 is irrational. ∎"
- **Common mistake (verbatim):** "The proof collapses without the 'lowest terms' starting point — the contradiction comes precisely from the fraction being both fully reduced and reducible by 2. Forgetting that step is the most common error."
- **Five evidence dimensions (verbatim):**
  1. Established proof in recognised literature — **present** — "Preserved in the Euclidean tradition (Elements, Book X) and in every standard number theory text since."
  2. Peer-reviewed publication — **absent** — "Ancient result; it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."
  3. Formal Lean verification — **present** — "Formalised in Mathlib as the irrationality of √2. Separate from the core-Lean demonstration run in the Lean Centre."
  4. Independent reproduction — **present** — "Reproduced in textbooks and courses worldwide for centuries; one of the most re-taught proofs in mathematics."
  5. AI contribution — **absent** — "None in the discovery. The author is unknown and the attribution to the Pythagoreans is traditional, not a documented byline — this record shows the author as unknown rather than guessing."
- **AI split (`aiDetail`, verbatim):** discovery — "Absent — ancient human result; exact discoverer unknown."; formalisation — "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery."; verification — "Not applicable as a separate AI claim in this record."
- **Ancestry — logical dependency order (`logical`, verbatim):** "Definition — rational number" ("A number that can be written as p/q with p, q whole numbers and q ≠ 0."); "Definition — lowest terms" ("A fraction with no common factor left to cancel."); "Lemma — if p² is even, p is even" ("A parity fact proved from the definitions of even and odd."); "Method — proof by contradiction" ("Assume the claim is false and show the assumption destroys itself."); "Theorem — √2 is irrational" ("The conclusion: no fraction equals √2.")
- **Ancestry — historical discovery order (`historical`, verbatim):** ["Unknown date", "Attribution to the Pythagoreans", "Tradition credits the Pythagorean school, but no surviving document names the individual discoverer. Shown as unknown — not guessed."]; ["c. 300 BCE", "Euclidean tradition, Elements Book X", "The proof survives through the Elements tradition; the version in some editions appears as Proposition 117, whose authenticity scholars have debated — the record keeps that uncertainty visible."]; ["Modern era", "Standard textbook proof", "The contradiction-and-parity proof above becomes the canonical classroom version."]
- **Alternative proofs (`alternatives`, verbatim):**
  - "Proof using unique prime factorisation": "Write p² = 2q² and count how many times the prime 2 appears on each side. On the left it appears an even number of times (everything is squared), on the right an odd number of times. A number can't have both counts, so the equation is impossible. This route leans on the fundamental theorem of arithmetic — a heavier tool that was only proved much later, which is why its logical ancestry is longer even though the idea is quick." Ancestry: "Definition of prime → fundamental theorem of arithmetic (unique factorisation) → count the factor 2 in p² = 2q² → even count vs odd count → contradiction". Evidence note: "Established in recognised literature: present (standard number theory). Independent reproduction: present. Note the dependency order differs from history: unique factorisation was formalised long after the parity proof existed."

### 4.3 sum — Sum of the First n Numbers, by Induction

- **Prototype id:** `sum`. **Field:** Algebra & series. **Level:** 3.
- **Title:** Sum of the First n Numbers, by Induction.
- **Statement (verbatim):** "For every positive whole number n: 1 + 2 + 3 + … + n = n(n + 1)/2."
- **Plain-English version (verbatim):** "Add up all the numbers from 1 to n and the answer is always n times (n+1), halved. Add 1 to 100 and you get 100 × 101 ÷ 2 = 5,050 — no long adding required."
- **Author:** "Unknown (result known since antiquity; the induction proof is the standard modern form)". **When:** "Unknown for the original result". **Source:** "Standard result in recognised mathematical literature; induction proof as taught from first principles".
- **Technique:** "Mathematical induction".
- **Badges:** `["human","repro"]` — "Human-discovered", "Independently reproduced". **checkTag:** `lean`.
- **Proof steps (verbatim, 5 steps):**
  1. "Base case — check n = 1: the sum is just 1, and the formula gives 1 × 2 / 2 = 1. It works at the start."
  2. "Induction step — assume it works for n = k: 1 + … + k = k(k + 1)/2. This assumption is the 'induction hypothesis'."
  3. "Add the next term, k + 1, to both sides: 1 + … + k + (k+1) = k(k+1)/2 + (k+1)."
  4. "Tidy the right-hand side: k(k+1)/2 + (k+1) = (k+1)(k+2)/2 — which is exactly the formula with n = k + 1."
  5. "Conclusion: the formula holds for 1, and whenever it holds for k it holds for k + 1 — so it holds for every positive whole number n. ∎"
- **Common mistake (verbatim):** "Skipping the base case. The induction step alone proves nothing: a chain of 'if it works here it works next' needs a verified first link, or the whole chain floats."
- **Five evidence dimensions (verbatim):**
  1. Established proof in recognised literature — **present** — "A standard result in recognised literature; the closed form was known in antiquity and the induction proof is the canonical modern treatment."
  2. Peer-reviewed publication — **absent** — "The result predates the modern journal system and lives in the textbook literature; there is no single peer-reviewed paper that 'is' this theorem."
  3. Formal Lean verification — **present** — "The closed form for this sum is formalised in Mathlib (sums over ranges of natural numbers). Separate from the core-Lean demonstration run in the Lean Centre."
  4. Independent reproduction — **present** — "Reproduced in essentially every introductory proof course; the induction argument is a standard teaching proof."
  5. AI contribution — **absent** — "None claimed. The original discoverer is unknown and shown as unknown; the famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here."
- **AI split (`aiDetail`, verbatim):** discovery — "Absent — ancient result, discoverer unknown."; formalisation — "Formalised in Lean/Mathlib as a library result — translation of an existing result, not a discovery."; verification — "Not applicable as a separate AI claim in this record."
- **Ancestry — logical dependency order (`logical`, verbatim):** "Definition — the sum 1 + … + n" ("What is being calculated, for a general positive whole number n."); "Principle — mathematical induction" ("If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n."); "Base case — n = 1" ("The first link of the chain, checked directly."); "Induction step — k to k + 1" ("Pure algebra: add (k + 1) and rearrange into the formula's shape."); "Theorem — sum formula" ("The conclusion: the formula holds for every n.")
- **Ancestry — historical discovery order (`historical`, verbatim):** ["Antiquity (exact date unknown)", "The closed form is known", "Triangular-number results of this kind were known in the ancient world; no single traceable discoverer, so the record says unknown."]; ["17th century onwards", "Induction becomes a named, formal method", "Mathematicians such as Pascal made induction an explicit, rigorous proof technique — centuries after the result itself was known. Discovery order and logical order part company here."]; ["Modern era", "Standard first induction proof", "This becomes the classic first example used to teach induction."]
- **Alternative proofs (`alternatives`, verbatim):**
  - "The pairing proof": "Write the sum forwards and backwards and add the two rows. Each column adds to n + 1, there are n columns, so twice the sum is n(n + 1). No induction needed — a completely different route to the same formula, resting on symmetry rather than a chain." Ancestry: "Definition of the sum → write it in reverse → pair terms (1+n), (2+(n−1)), … → each pair totals n+1 → 2S = n(n+1) → formula". Evidence note: "Established in recognised literature: present (standard elementary argument). Independent reproduction: present. Its ancestry is shorter than the induction proof's — a good example of two routes with different logical foundations."
  - "The picture proof (triangular numbers)": "Stack rows of 1, 2, 3, …, n dots into a triangle. Two copies of the triangle fit together into an n by (n + 1) rectangle, so one triangle holds n(n + 1)/2 dots. This is an illustrative geometric argument — a genuine proof idea, presented as a diagram rather than algebra." Ancestry: "Triangular arrangement of dots → two copies form a rectangle → rectangle has n(n+1) dots → one triangle has n(n+1)/2". Evidence note: "Established as an elementary visual argument in the literature: present. Classified in MATHNET as an exact construction for this finite case, not a mere illustration — the counting is exact."

### 4.4 pythagoras — Pythagorean Theorem

- **Prototype id:** `pythagoras`. **Field:** Geometry. **Level:** 1.
- **Title:** Pythagorean Theorem.
- **Statement (verbatim):** "In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides: a² + b² = c²."
- **Plain-English version (verbatim):** "If a triangle has a true right angle, then the square of the longest side is exactly the other two squares added together. It's the rule surveyors, builders and navigators have used for centuries to get distances right."
- **Author:** "Euclid (proof as recorded); the result was known in several ancient cultures". **When:** "c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47". **Source:** "Euclid, Elements, Book I, Proposition 47".
- **Technique:** "Geometric proof using congruent triangles and equal areas (Euclid's 'windmill' proof)".
- **Badges:** `["human","repro"]` — "Human-discovered", "Independently reproduced". **checkTag:** `lean`.
- **Proof steps (verbatim, 5 steps):**
  1. "Set up the figure: a right-angled triangle with squares built outward on all three sides — Euclid's famous 'windmill' diagram."
  2. "Draw the altitude line from the right angle straight through the square on the hypotenuse, splitting that big square into two rectangles."
  3. "Show two triangles are congruent (same size and shape) using the side-angle-side criterion established earlier in Book I."
  4. "Convert congruence into areas: each small square is shown to have exactly the same area as one of the two rectangles inside the big square."
  5. "Add the pieces: the two small squares together fill the big square exactly — a² + b² = c². ∎"
- **Common mistake (verbatim):** "Assuming the theorem while proving it — for example, using coordinates and the distance formula, which is itself built on Pythagoras. Euclid's route carefully uses only results proved earlier in Book I."
- **Five evidence dimensions (verbatim):**
  1. Established proof in recognised literature — **present** — "Euclid's Elements, Book I, Proposition 47 — the capstone of Book I and one of the most famous proofs ever written."
  2. Peer-reviewed publication — **absent** — "Predates the modern journal system; its standing rests on the literature record, not journal review."
  3. Formal Lean verification — **present** — "The Pythagorean theorem is formalised in Mathlib's geometry library (for points in a Euclidean plane, the squared distances satisfy the relation exactly when the angle is right). Separate from the core-Lean demonstration run in the Lean Centre."
  4. Independent reproduction — **present** — "Hundreds of distinct proofs have been published over the centuries — one of the most independently re-proved results in all of mathematics."
  5. AI contribution — **absent** — "None in the original result. The theorem was known in several ancient cultures before Euclid; this record credits Euclid's traceable proof and shows earlier knowledge honestly rather than naming an inventor who can't be traced."
- **AI split (`aiDetail`, verbatim):** discovery — "Absent — ancient human result, known in several cultures."; formalisation — "Formalised in Lean/Mathlib geometry — translation of an existing theorem, not a discovery."; verification — "Not applicable as a separate AI claim in this record."
- **Ancestry — logical dependency order (`logical`, verbatim):** "Definitions — right angle, square, area" ("Book I's opening definitions: what a right angle is, and what 'the square on a side' means."); "Earlier Book I results — congruence criteria" ("Side-angle-side congruence (I.4) and related results, proved before this point in the book."); "Earlier Book I results — parallelograms and areas" ("Results on equal areas (I.35–I.41) that let Euclid trade shapes for areas."); "Construction — the windmill figure" ("Squares on all three sides, plus the line splitting the hypotenuse square."); "Theorem — I.47, a² + b² = c²" ("The conclusion, placed by Euclid as the capstone of Book I precisely because so much of the book feeds into it.")
- **Ancestry — historical discovery order (`historical`, verbatim):** ["Before Euclid (dates vary by culture)", "The relationship is known and used", "Several ancient cultures knew and used the relationship for practical measurement. Specific claims are hard to trace to a single document, so this record doesn't pin the discovery on one person or date."]; ["c. 300 BCE", "Euclid, Elements Book I, Proposition 47", "The earliest surviving complete, traceable proof in the Euclidean record."]; ["Later centuries", "Hundreds of alternative proofs", "Rearrangement, similarity and algebraic proofs accumulate — the theorem becomes the most re-proved result in the collection."]
- **Alternative proofs (`alternatives`, verbatim):**
  - "The rearrangement (dissection) proof": "Take four copies of the triangle and arrange them inside a square of side a + b, leaving a tilted square of area c² in the middle. Rearrange the same four triangles and the leftover area is a² + b² instead. Same pieces, same total — so c² = a² + b². Its ancestry rests on area conservation, not on Euclid's congruence chain." Ancestry: "Area of a square → four congruent copies of the triangle → two arrangements with equal leftover area → c² = a² + b²". Evidence note: "Established in recognised literature: present (a classic dissection argument, presented in many sources). Independent reproduction: present. Classified here as an exact construction — the area bookkeeping is exact, not approximate."
  - "The similar-triangles proof": "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply." Ancestry: "Definition of similar triangles → altitude to the hypotenuse → two similarity relations → add the relations → a² + b² = c²". Evidence note: "Established in recognised literature: present (standard proof). Independent reproduction: present. A clear case where the simpler-looking route has the deeper logical ancestry."

### 4.5 nqe87 — NQE Theorem 8.7 (restricted status — preserved as recorded)

- **Prototype id:** `nqe87`. **Field:** Quantum information. **Level:** 3.
- **Title:** NQE Theorem 8.7 — A Bound on the Jensen Gap Constant.
- **Statement (verbatim):** "C_d ≤ 4√2 · d · log₂ d + O(d). In words: the constant C_d grows no faster than a constant multiple of d · log₂ d as the dimension d grows."
- **Plain-English version (verbatim):** "This is a speed limit from Jake's Nonlinear Quantum Extensions (NQE) work. It says a certain quantity, C_d, can't blow up out of control as systems get bigger — it grows at a steady, predictable rate (roughly d times log₂ d), not explosively. That kind of bound is what makes a theory usable instead of wild."
- **Author:** "Jake (NQE — Nonlinear Quantum Extensions)". **When:** "Date of the underlying work as recorded in the project files". **Source:** "NQE project records (Jake's own research work)".
- **Technique:** "Analytic bound, as set out in the NQE work".
- **Badges:** `["ai","pending"]` — "AI-verified (SymPy)", "Awaiting human specialist review". **checkTag:** `ai`.
- **Proof steps (verbatim, 4 entries — these are status notes, not a proof):**
  1. "What is recorded: the theorem is stated in the NQE work as an unconditional bound, C_d ≤ 4√2 · d · log₂ d + O(d)."
  2. "How it has been checked so far: the algebra and the bound were checked by AI using SymPy (a computer algebra system) — the calculations were re-run symbolically and held up."
  3. "What has NOT happened yet: no human specialist has refereed it, it has not been through journal peer review, and it has not been verified in Lean. MATHNET shows those as absent — plainly, on this page — rather than letting the AI check borrow their authority."
  4. "Why it's in the collection at all: because its status is recorded honestly. It sits here as an AI-verified result awaiting human review — a different, weaker status than the four classical results, and the page never blurs that difference."
- **Common mistake (verbatim):** "The biggest mistake would be ours: presenting an AI check as if it were human proof-checking. A SymPy verification confirms the symbolic calculations it was given; it is not a referee reading the argument, and it is not a Lean formalisation."
- **Five evidence dimensions (verbatim):**
  1. Established proof in recognised literature — **absent** — "Not established in recognised published literature. The result lives in the NQE project records; it has not been taken up in the wider literature."
  2. Peer-reviewed publication — **absent** — "Not peer reviewed and not human-refereed. This is stated in the project records themselves and repeated here without softening."
  3. Formal Lean verification — **absent** — "NOT Lean-verified. No Lean formalisation of this theorem exists in the records — the audit behind this prototype found no Lean formalisation of any NQE result."
  4. Independent reproduction — **absent** — "No independent human reproduction is recorded. The result is awaiting human specialist review."
  5. AI contribution — **present** — "AI verification: the result was checked by AI using SymPy (symbolic computation). That is an AI verification contribution — not an AI discovery claim, and not human verification."
- **AI split (`aiDetail`, verbatim):** discovery — "Not claimed as an AI discovery in this record — the theorem comes from Jake's NQE work."; formalisation — "Absent — no Lean formalisation exists."; verification — "Present — AI verification via SymPy, as recorded in the project files. Awaiting human specialist review."
- **Ancestry — logical dependency order (`logical`, verbatim):** "Definition — C_d, the Jensen gap constant in the NQE framework" ("The quantity being bounded, as defined in the NQE work."); "The NQE framework's stated assumptions" ("The bound is proved inside the framework set out in the NQE records; this page does not add assumptions that aren't in the source."); "Symbolic check — SymPy verification" ("The AI check re-ran the symbolic algebra behind the bound."); "Theorem 8.7 — C_d ≤ 4√2 · d · log₂ d + O(d)" ("The conclusion — recorded with AI-verified status only.")
- **Ancestry — historical discovery order (`historical`, verbatim):** ["Project record", "Theorem stated in the NQE work", "The result originates in Jake's Nonlinear Quantum Extensions project."]; ["Project record", "AI verification with SymPy", "The symbolic check was carried out and recorded in the project files."]; ["Still outstanding", "Human specialist review", "Not yet done. Until it happens, this record's status stays exactly as shown here."]
- **Alternative proofs:** `alternatives: []` — none recorded.
- **Restricted status (preserved):** AI-verified (SymPy) only, awaiting human specialist review, NOT peer-reviewed, NOT Lean-verified. The prototype's own graph text states: "The one amber node is different — NQE Theorem 8.7, AI-verified (SymPy) only and awaiting human specialist review; it is not labelled proven anywhere in MATHNET."

### 4.6 What the records do NOT contain

- No `MN-THM` / `MN-PRF` / `MN-FML` / `MN-VRF` / `MN-DEP` / `MN-SRC` IDs anywhere in the prototype data (0 occurrences of `MN-THM` in the exported HTML).
- No `formal_statement` (Lean notation) field, no `definitions` list with source refs, no `assumptions` list, no `difficulty`, no `human_review_status`, no `revision_history`, no `source_url` fields — the spec's §3.2 schemas are not implemented as data; the prototype stores a reduced, hand-written subset.
- No DOI or external URL for any source. Sources are named in prose only (e.g. "Euclid, Elements, Book IX, Proposition 20").

---

## 5. Graph node and edge data

Source: exported artifact HTML, `var CONCEPTS`, `var EDGES`, `var POS`, `var SHORT_LABEL` (verbatim below). The graph is rendered as inline SVG by hand-written JavaScript; there is no graph library (no D3, Cytoscape, Three.js — see §9).

### 5.1 Nodes

**Theorem nodes (5)** — positions from `POS`, ids are the `PROOFS` ids:

| id | label (as displayed) | position (x, y) | colour in prototype |
|---|---|---|---|
| `primes` | Infinitude of Primes | 290, 225 | cyan (established proven result) |
| `sqrt2` | Irrationality of √2 | 545, 225 | cyan |
| `sum` | Sum of the First n Numbers (short label) | 775, 265 | cyan |
| `pythagoras` | Pythagorean Theorem | 290, 430 | cyan |
| `nqe87` | NQE Theorem 8.7 | 545, 430 | amber (AI-verified only, not proven) |

**Concept / supporting nodes (6)** — `CONCEPTS`, verbatim:

```js
var CONCEPTS = [
  {id:"c-prime", label:"Prime number", sub:"definition", x:105, y:95},
  {id:"c-div", label:"Divisibility & parity", sub:"definitions", x:300, y:55},
  {id:"c-contra", label:"Proof by contradiction", sub:"method", x:545, y:55},
  {id:"c-induct", label:"Induction", sub:"method", x:775, y:95},
  {id:"c-right", label:"Right angle & area", sub:"definitions", x:105, y:350},
  {id:"c-jensen", label:"C_d — Jensen gap constant", sub:"definition (NQE)", x:715, y:378}
];
```

**Total nodes: 11 (5 theorem + 6 concept).** No other nodes exist in the source.

### 5.2 Edges

`EDGES`, verbatim — format `[from, to, label, label position along line (0–1), label x-offset, label y-offset]`:

```js
var EDGES = [
  ["c-prime","primes","depends on",0.5,-4,-10],["c-div","primes","uses",0.45,-32,-6],["c-div","sqrt2","uses",0.62,34,-8],
  ["c-contra","sqrt2","proved by",0.5,46,-4],["c-contra","primes","modern telling uses",0.40,0,-14],
  ["c-induct","sum","proved by",0.5,40,-6],["c-right","pythagoras","depends on",0.5,20,-10],
  ["c-jensen","nqe87","defines C_d in",0.55,0,-22]
];
```

**Total edges: 8.** All 8 run from a concept node to a theorem node. There are **no theorem-to-theorem edges** in the graph data — no edge records a dependency between two theorems, and no edge carries a source reference or an `MN-DEP` id. Relationship labels used: "depends on" (×2), "uses" (×2), "proved by" (×2), "modern telling uses" (×1), "defines C_d in" (×1). These labels are display strings, not the spec's controlled relationship vocabulary (`depends_on / generalises / specialises / uses_definition / proves_using / enables`, §3.2.6).

### 5.3 Alternative proof routes in the graph

Alternative proof routes are **not** represented in the graph data at all. They exist only as the `alternatives` arrays on each proof page (§4): primes 2, sqrt2 1, sum 2, pythagoras 2, nqe87 0 — 7 alternative routes total, each with its own `ancestry` string and `evidenceNote` string. No alternative route appears as a graph node or edge.

### 5.4 Dependency order vs discovery order — stored separately

Yes — in the per-proof data, as two separate fields. Quoted from the source structure (primes as example; the same two fields exist on all five records):

- Logical dependency order: field `logical:` — an array of `[label, type, description]` entries in dependency order.
- Historical discovery order: field `historical:` — an array of `[date, event, description]` entries in discovery order.

The two are never merged in the data. The prototype renders them as separate labelled sections on each proof page (verified from the source: the render code builds `logical` and `historical` blocks separately). Example of the difference being shown: sum's historical list states "Discovery order and logical order part company here" (induction formalised in the 17th century, centuries after the result was known); sqrt2's alternative-proof evidence note states "the dependency order differs from history: unique factorisation was formalised long after the parity proof existed."

---

## 6. Lean source files and exact recorded terminal output

### 6.1 `lean-test/Test.lean` — verbatim

```lean
-- MATHNET Lean test: core Lean only, no Mathlib
-- Simple well-known elementary results

-- 1. Basic arithmetic
theorem two_plus_two : 2 + 2 = 4 := rfl

-- 2. A small number-theory fact: 3 divides 12
theorem three_dvd_twelve : 3 ∣ 12 := by decide

-- 3. Commutativity instance check
theorem add_comm_example (a b : Nat) : a + b = b + a := Nat.add_comm a b

-- 4. Sum of first n naturals (Gauss), small case
theorem sum_first_three : 1 + 2 + 3 = 6 := rfl

#check two_plus_two
#check three_dvd_twelve
```

### 6.2 Other `.lean` sources in `lean-test/` — verbatim

`lean-test/leantest/Leantest.lean`:

```lean
-- This module serves as the root of the `Leantest` library.
-- Import modules here that should be built as part of the library.
import Leantest.Basic
```

`lean-test/leantest/Leantest/Basic.lean`:

```lean
def hello := "world"
```

`lean-test/leantest/Main.lean`:

```lean
import Leantest

def main : IO Unit :=
  IO.println s!"Hello, {hello}!"
```

These three files are the default `lake init` scaffold ("Hello, world!"). They contain no mathematics and no MATHNET content.

### 6.3 `lean-test/leantest/lakefile.toml` — verbatim

```toml
name = "leantest"
version = "0.1.0"
defaultTargets = ["leantest"]

[[require]]
name = "mathlib"
scope = "leanprover-community"
rev = "v4.36.0"

[[lean_lib]]
name = "Leantest"

[[lean_exe]]
name = "leantest"
root = "Main"
```

Note: the Mathlib `require` was added during the test (see §6.5); the original `lake init` file had no require.

### 6.4 `lean-test/leantest/lean-toolchain` — verbatim

```
leanprover/lean4:v4.36.0
```

### 6.5 `lake-manifest.json` — verbatim (top level, as read)

```json
{"version": "1.3.0",
 "packagesDir": ".lake/packages",
 "packages":
 [{"url": "https://github.com/leanprover-community/mathlib4",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "name": "mathlib",
   "manifestFile": "lake-manifest.json",
   "inputRev": "v4.36.0",
   "inherited": false,
   "configFile": "lakefile.lean"},
  {"url": "https://github.com/leanprover-community/plausible",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "054b228ce0ac61d767c6e71ba73a24728f191b72",
   "name": "plausible",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/LeanSearchClient",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "4fb58e749ef3fc0395fe274f6cab70c2ea85f1c9",
   "name": "LeanSearchClient",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/import-graph",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "8370c640afcd1cc3fb1cb9bf1560cc66eafee5e0",
   "name": "importGraph",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/ProofWidgets4",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "2f0f3520daeac2d9310ff25b7a877a0e5cdaa203",
   "name": "proofwidgets",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.lean"},
  {"url": "https://github.com/leanprover-community/aesop",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "66ff77cf0c4c898799e4b94d14db55f7a02d0c5a",
   "name": "aesop",
   "manifestFile": "lake-manifest.json",
   "inputRev": "master",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/quote4",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "ff055a2fcc835935e0ae607339b455a5f5896b4b",
   "name": "Qq",
   "manifestFile": "lake-manifest.json",
   "inputRev": "master",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/batteries",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "b4b25a3886a16daacaf6615c2eea7170a6e8f458",
   "name": "batteries",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"},
  {"url": "https://github.com/leanprover-community/lean4-cli",
   "type": "git",
   "subDir": null,
   "scope": "leanprover",
   "rev": "50810f72af7618bee62fe9800dc26e806c188703",
   "name": "Cli",
   "manifestFile": "lake-manifest.json",
   "inputRev": "v4.36.0",
   "inherited": true,
   "configFile": "lakefile.toml"}],
 "name": "leantest",
 "lakeDir": ".lake",
 "fixedToolchain": false}
```

### 6.6 Exact recorded terminal output (from `03-lean-test.md`, copied verbatim)

Installation check (recorded 5 Dec 2026):

| Command | Result (as recorded) |
|---|---|
| `which lean lake elan` (default PATH) | NOT found — `~/.elan/bin` is not on the default PATH |
| `ls ~/.elan/bin` | `elan`, `lake`, `lean`, `lean-beam`, `lean-beam-mcp`, `leanc`, `leanchecker`, `leanmake`, `leanpkg` |
| `lean --version` (with `~/.elan/bin` on PATH) | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` |
| `lake --version` | `Lake version 5.0.0-src+611c117 (Lean version 4.36.0)` |
| `elan --version` | `elan 4.4.0 (3cc76985a 2026-11-18)` |
| `elan toolchain list` | `leanprover/lean4:v4.36.0` |

Core-Lean verification (run 2026-12-05 16:35:58 UTC):

```
$ export PATH="$HOME/.elan/bin:$PATH"
$ lean Test.lean; echo "EXIT CODE: $?"
```

Full output as recorded:

```
2026-12-05 16:35:58 UTC
two_plus_two : 2 + 2 = 4
three_dvd_twelve : 3 ∣ 12
EXIT CODE: 0
```

Lake project build (run 2026-12-05 16:36:23 UTC, `lake build`):

```
info: leantest: no previous manifest, creating one from scratch
info: toolchain not updated; already up-to-date
✔ [2/11] Built Leantest.Basic (514ms)
✔ [4/11] Built Leantest (436ms)
✔ [6/11] Built Main (328ms)
✔ [8/11] Built Main:c.o (186ms)
✔ [9/11] Built Leantest.Basic:c.o (945ms)
✔ [10/11] Built Leantest:c.o (509ms)
✔ [11/11] Built leantest:exe (2.3s)
Build completed successfully (11 jobs).
LAKE BUILD EXIT: 0
```

Mathlib check (as recorded): network to GitHub confirmed live (`curl -sI https://github.com` → `HTTP/1.1 200 Connection Established`). `lakefile.toml` updated to require Mathlib (`leanprover-community/mathlib`, rev `v4.36.0`) and `lake update` started at 16:36:36 UTC. Still running after ~6.5 minutes; at 16:43 UTC the spec was frozen, so the fetch was terminated (SIGTERM) and the Mathlib check recorded as **not completed — no Mathlib lemma was verified, and none is claimed**.

**Complete build log:** no separate build-log file exists on disk. The outputs above, as recorded in `03-lean-test.md`, are the complete recorded log. **NOT CREATED** as a standalone log file.

### 6.7 Lean re-run by this audit

**NOT PERFORMED.** The audit task authorised a read-only re-run (`lean --version` / `lake build`), but a system execution-risk check on the earlier tool result (which listed the `.git` hooks inside `lean-test/leantest/.git/`) blocked running, building or testing content from that directory, and the instruction was to continue by other means rather than run it. No fresh Lean output exists from this audit. The recorded outputs in §6.6 are the only Lean evidence, and they are reproduced here, not re-verified by this audit.

### 6.8 Mathlib — UNTESTED (explicit)

Mathlib remains **UNTESTED** until an actual Mathlib-dependent proof compiles successfully. No such proof exists in this project: no `.lean` file imports Mathlib, no Mathlib lemma was verified, and no `lake exe cache get` run is recorded.

**What the `.lake/packages/mathlib` presence does and does not prove:** on 5 Dec 2026 the directory `lean-test/leantest/.lake/packages/mathlib` exists on disk (3.8 GB; top-level contents include `Mathlib/`, `Mathlib.lean`, `Archive/`, `Cache/`, `docs/`, plus `CITATION.md`, `LICENSE`, `README.md`, `lake-manifest.json`). This contradicts the test record's statement that the fetch was terminated at 16:43 UTC while still running — the fetch evidently completed (or was completed) at some point afterwards, but **no record exists of when, by whom, or whether it completed cleanly**. Presence of fetched package files is **not** a compiled Mathlib proof: it proves only that package files were downloaded to disk. It does not prove Mathlib builds, that the cache was fetched, or that any Mathlib-dependent statement compiles. Mathlib status: **UNTESTED**.

---

## 7. Complete test results, including failed or incomplete tests

### 7.1 Tests recorded in `03-lean-test.md`

| # | Test (as recorded) | Result as recorded | Audit note |
|---|---|---|---|
| L1 | Lean installed (elan, pre-installed) | PASS — Lean 4.36.0, Lake 5.0.0, elan 4.4.0 | Recorded only; not re-run by this audit (§6.7) |
| L2 | `lean Test.lean` (core Lean, 4 theorems) | PASS — exit 0, no errors, no warnings | Recorded only; not re-run |
| L3 | `lake build` (leantest project, 11/11 jobs) | PASS — exit 0 | Recorded only; not re-run. Note: this built the "Hello, world!" scaffold, not any MATHNET proof |
| L4 | Mathlib check (`lake update` + Mathlib lemma) | **INCOMPLETE — NOT COMPLETED** — fetch terminated at spec freeze (SIGTERM); no Mathlib lemma verified, none claimed | Still incomplete at audit time; see §6.8 — package files are present on disk but no Mathlib proof has compiled |
| L5 | `which lean lake elan` on default PATH | FAIL (as a PATH check) — not found; `~/.elan/bin` not on default PATH | Cosmetic; Lean works only with `~/.elan/bin` on PATH. Recorded as a finding, not a Lean failure |
| L6 | Bare `elan default` call | FAIL — errors, needs explicit toolchain argument | Cosmetic; does not affect running Lean |

### 7.2 Builder verification of the prototype (from the Stage 2 completion handoff, 5 Dec 2026)

These are the **builder's own checks**, not independent verification. This audit did not re-run them (no live-browser inspection was in scope for this audit; see §11).

| # | Check (as claimed by builder) | Claimed result |
|---|---|---|
| B1 | Audit pass over the prototype | PASS (claimed) |
| B2 | Console errors | None (claimed) |
| B3 | Broken assets | None (claimed) |
| B4 | Mobile overflow | None at 390px (claimed); ancestry chains wrap and readable |
| B5 | Tabs, search, proof pages, Back navigation | Probed working (claimed); search "triangle" → Pythagoras only, "NQE" → Theorem 8.7 |
| B6 | Early audit finding: NQE 8.7 swept under a blanket "proven" label | Found, fixed, re-audit confirmed resolved (claimed) |

**No automated test suite exists.** No test files, no test runner, no CI test job for the prototype was found in the project. All B1–B6 checks above are manual/visual inspection by the builder's own agent, as described in its handoff. They must not be cited as independent verification.

### 7.3 Untested / not tested

- Mathlib-dependent proof compilation — **UNTESTED** (§6.8).
- Any Lean formalisation of any of the five theorem records — **NOT ATTEMPTED**. No `MN-FML` record, no Lean source for any of the five theorems exists.
- The four classical theorems' "Formal Lean verification: present" claims (§4) — **NOT VERIFIED by any recorded run in this project**. See discrepancy D3 in §8.
- Live-browser click-through of the prototype (all tabs, search, filters, zoom, node inspector, proof-page rendering, Levels 1–3 journey, Lean Centre rendering) — **NOT TESTED by this audit**. The export was read as source text only.
- 3-day loop / user testing — **NOT DONE** (no record of any).
- Accessibility, performance, or cross-browser testing — **NOT DONE** (no record of any).

---

## 8. Implemented vs tested vs verified vs untested

| Feature | Implemented | Tested | Verified (independent) | Untested / open |
|---|---|---|---|---|
| Stage 1 research & feasibility (01) | Yes | — | — | — |
| Frozen technical specification (02) | Yes (682 lines) | — | — | — |
| Lean 4 runs in environment (core Lean) | Yes | Yes (recorded run, exit 0) | **No** — recorded by the tester, not re-run by this audit | Re-run not performed (§6.7) |
| Mathlib verification | No | No | No | **Yes — UNTESTED** |
| MVP prototype artifact (graph, search, proof pages, Levels 1–3, Lean Centre) | Yes (v1, unshared) | Builder manual checks only (B1–B6) | **No** | Live click-through not tested by this audit |
| Five theorem records (embedded data) | Yes (5 records) | No | No | Content accuracy not independently checked |
| Five evidence dimensions per proof page | Yes (data fields present on all 5) | No | No | Dimension 3 claims unverified (D3) |
| Proof Ancestry Timeline (logical + historical, separate) | Yes (separate `logical`/`historical` fields) | No | No | Rendering not click-tested |
| Alternative proofs per theorem | Yes (7 routes: 2+1+2+2+0) | No | No | — |
| AI discovery / formalisation / verification split | Yes (`aiDetail` on all 5) | No | No | — |
| `MN-` ID scheme, record schemas, versioning, re-verification triggers (§3) | **No** — spec only, not implemented in prototype data | — | — | — |
| Verification architecture (isolated workers, green-indicator rules §4) | **No** — spec only; Lean Centre shows a recorded demo run, not a live verification pipeline | — | — | — |
| Levels 4–6 pathways | **No** — Levels 1–3 only | — | — | — |
| Public launch / publishing | **No — NOT STARTED** | — | — | Needs Jake's separate approval |
| Commercial pricing | **No — NOT STARTED** | — | — | Research pricing/demand first |
| GitHub repository | **No — NOT CREATED** | — | — | — |
| Live prototype URL | **No — NOT SHARED** | — | — | — |

---

## Discrepancies found (Part 1)

**D1 — Five-dimensions discrepancy (known, flagged in README.md).** `01-research-feasibility.md` (§Scope, "Five evidence dimensions") lists: (1) mathematical maturity, (2) proof ancestry, (3) AI discovery, (4) formal verification, (5) human verification. The frozen spec §3.3 lists: (1) established proof in recognised literature, (2) peer-reviewed publication, (3) formal Lean verification, (4) independent reproduction, (5) AI contribution to discovery or formalisation. **Authoritative: the spec (§3.3), per Jake's 5 Dec 2026 ~4:39pm clarification.** The prototype follows the spec's five (its `evidence` arrays use the spec's dimension names). The research file was not corrected; the discrepancy is recorded here and in the README, not resolved by changing the spec. See also §15.

**D2 — NQE Theorem 8.7 admission vs spec §5.2.** Spec §5.2 admits a record only when evidence dimension 1 is `present`, or the proof is traceable to a named source with human review (`human_review_status = reviewed`). NQE 8.7 has dimension 1 **absent** and human review **pending, not reviewed**. Its inclusion in the MVP collection therefore does not satisfy the spec's own admission rule as written. The prototype and README justify it on the basis that its status is recorded honestly (amber node, "not labelled proven anywhere"). That justification is a departure from §5.2 as written; it is recorded here, not resolved. The record's restricted status itself (AI-verified SymPy only, awaiting human review, NOT peer-reviewed, NOT Lean-verified) is stated consistently everywhere it appears.

**D3 — "Formal Lean verification: present" for the four classical theorems is not backed by a recorded run.** The prototype marks dimension 3 **present** for primes, sqrt2, sum and pythagoras, on the basis that each is "formalised in Mathlib". No `MN-VRF` run record, no pinned Mathlib revision, no Lean source, and no build log for any of those four formalisations exists in this project. Under the spec's own rules (§4.4), the green "Formally Verified" indicator requires a recorded run in the declared environment; no such run exists for any of the five theorems. The prototype's Lean Centre does keep the two facts apart in prose ("Where a proof page says a result 'has a Lean formalisation in Mathlib', that describes the formalisation existing in the library — it is separate from this demonstration run"), but the dimension-3 `present` values themselves are **unverified claims within this project** — they assert the existence of Mathlib formalisations that this audit did not check and that no record in the project evidences with a run, a theorem name, or a revision. They should be treated as **unverified**, not as verified.

**D4 — Prototype Lean log ≠ test-record Lean source.** The Lean Centre in the prototype shows a log headed "core-Lean demonstration — recorded run, 5 Dec 2026" with the four statements written as `example : 2 + 2 = 4 := rfl` etc., in a file called `demo.lean`, with the summary line "$ lean demo.lean (no errors, no warnings — all four statements accepted) $ echo $? 0". The test record (`03-lean-test.md`) used `theorem two_plus_two : 2 + 2 = 4 := rfl` etc. in `Test.lean`, plus two `#check` lines, and its recorded output includes the `#check` lines (`two_plus_two : 2 + 2 = 4`, `three_dvd_twelve : 3 ∣ 12`). The prototype's log is therefore a **reworded presentation** of the run, not a verbatim copy of the recorded output: the theorem names, the `#check` lines and the filename differ. The underlying claim (four elementary statements, exit 0, Lean 4.36.0, 5 Dec 2026) matches the test record; the log text does not.

**D5 — Mathlib fetch: record vs disk.** `03-lean-test.md` records the `lake update` fetch as terminated (SIGTERM) at 16:43 UTC while still running, with Mathlib "NOT completed". On disk at audit time, `.lake/packages/mathlib` exists (3.8 GB, with `Mathlib/`, `Mathlib.lean`, `Cache/` etc.). No record exists of when or how it arrived after 16:43 UTC. The test record is therefore out of date on this point, but the conclusion stands: no Mathlib proof has compiled. See §6.8.

**D6 — Spec §8 says "No content is included in this spec" / "The first real records are created by the prototype build" — and the prototype records carry no spec IDs.** The five records exist only as embedded JavaScript with short ids; no `MN-THM` IDs were minted, no JSON record documents exist, and the §3.2 schemas (definitions with source refs, assumptions, `human_review_status`, `revision_history`, `source_url`) are not implemented. This is a scope gap between spec and prototype, not a factual error: the prototype is a reduced implementation of the spec's data model.

**D7 — `lake build` 11/11 "PASSED" built the scaffold, not a proof.** The recorded `lake build` success (§6.6) compiled the default `lake init` "Hello, world!" project (`Leantest.Basic`, `Main`). It is evidence the Lake toolchain works, not evidence any mathematical statement was verified. The core-Lean evidence is the `lean Test.lean` run (§6.6), not the `lake build`.

---
---

# PART 2 — Extended evidence package (5 Dec 2026, ~5:02pm request)

Added at Jake's request. Evidence collection only — no spending, publishing, external commitments, specification changes, features or redesign. Sections 9–15 below correspond to items 1–7 of that request.

## 9. Prototype source — actual files, framework, persistence

### 9.1 Actual source: what was extracted

The prototype is a Muse web artifact (slug `mathnet-mathematical-intelligence-network`, kind `web_static`, version `v1`). Its source was accessed by `artifact.export`, which produced one self-contained HTML file:

- **Export path:** `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html`
- **Size:** 74,839 bytes (74 KB), exported 5 Dec 2026 ~5:00pm.
- **Structure:** a single HTML document — `<!doctype html>`, one `<head>` (3 `<meta>`, 1 `<link rel="icon" href="data:,">`, 1 `<title>`, 1 `<style>` block), one `<body>` (65 `<div>`, 5 `<section>`, 1 `<svg>`, 1 `<script>`), and exactly **one `<script>` block of 45,318 characters** holding all data and all logic. `inlined_assets: 0`, `unresolved_assets: []` — there are no external assets at all. The only external reference in the whole file is the `data:,` favicon; there are **no external URLs, no CDN links, no fetched resources**.
- **Full source availability:** the exported HTML **is** the complete prototype source as far as this audit can establish — a static page has no server component, and the export inlines everything. The file is preserved at the path above and was the source for every extraction in §§4–5, 10–11.

### 9.2 Framework and component structure

- **Framework: none.** No React, Vue, Angular, D3, Cytoscape, Three.js, Tailwind or Bootstrap (0 occurrences of `react`, `vue`, `tailwind`, `bootstrap`, `cytoscape` in the file; the 3 occurrences of "angular" and 5 of "d3" are false positives inside ordinary English words / the word "three" — e.g. "three" in prose). It is **hand-written vanilla HTML + CSS + JavaScript**: inline `<style>` (CSS custom properties, dark theme), inline SVG for the knowledge graph, and plain DOM manipulation (`document.getElementById`, event handlers on buttons/selects/inputs).
- **Component structure (as built, from the source):**
  - Header / navigation: tabs "Mathematical Universe", "Explore", "Proofs", "Proof Journey · Levels 1–3", "Lean Verification Centre".
  - Graph view: one inline `<svg id="graph-svg">`, rendered by hand-written JS from `PROOFS` + `CONCEPTS` + `EDGES` + `POS`; drag-to-pan, zoom buttons, reset view, field/status filters (3 `<select>`, 1 `<input>` for search), node inspector panel (`<aside>`).
  - Explore view: search box filtering the five records.
  - Proof pages: rendered from the `PROOFS` array — statement, plain-English version, 5-step proof, mistakes, evidence panel (5 dimensions), `aiDetail`, `logical` / `historical` ancestry sections, `alternatives`.
  - Proof Journey: `LEVELS` array (Levels 1–3 only), each with `name`, `lede`, `skills`, 4–5-step `scaffold` (fading support: fully explained → guided → partially completed → independent), and `visit` lists of proof ids.
  - Lean Verification Centre: static HTML text + a `<pre>` log block (see §13 for the exact text and the D4 discrepancy).
  - Footer: credibility statement ("Credibility first. MATHNET's collection is deliberately small: five records — four established proven results and one AI-verified result awaiting human review…").
- **Data storage:** all data is hard-coded JavaScript literals in the single script block (`var PROOFS`, `var CONCEPTS`, `var EDGES`, `var POS`, `var SHORT_LABEL`, `var LEVELS`). There is no database, no JSON file, no API, no `localStorage` use found in the source, and no saved state — the page resets on reload (static artifact behaviour).

### 9.3 Is the artifact persistent and recoverable outside the current Muse session?

- **Inside Muse:** yes, as far as this audit can establish — the artifact is saved as version `v1` in the Muse artifacts catalog (slug `mathnet-mathematical-intelligence-network`, `live: true`), with a presentable card. It survives the session that built it.
- **Outside Muse:** the **exported HTML file is the recoverable copy**. It is a complete, self-contained, dependency-free static page (no external assets, no server, no framework): it can be opened in any browser from disk, hosted on any static host, or stored in a repository, and it will render the same content. That is the only form in which the prototype exists outside Muse.
- **Limits of that recoverability:** (a) the export is a snapshot of v1 — later edits to the artifact in Muse would not be reflected in the exported file unless re-exported; (b) there is no build system, no source repository and no deployment pipeline — "recovery" means re-hosting the single HTML file, not rebuilding from sources; (c) the artifact's internal build history (the builder's prompts, intermediate versions) is **NOT ACCESSIBLE** to this audit — only v1 is listed. No claim is made about Muse's own backup/retention of the artifact beyond what `artifact.status` shows.
- **NOT ACCESSIBLE:** the artifact's original builder source files (if any existed separately from the built page). The export is the built page; whether the builder worked from separate source files is not recorded anywhere this audit could read.

## 10. Graph data — complete node and edge extraction

Every graph node and edge in the prototype source, extracted verbatim from `var CONCEPTS`, `var EDGES`, `var POS` in the exported HTML. (Also summarised in §5; this section is the complete verbatim record requested.)

### 10.1 Nodes (11 total)

Theorem nodes — from `var POS` (verbatim):

```js
var POS = { primes:{x:290,y:225}, sqrt2:{x:545,y:225}, sum:{x:775,y:265}, pythagoras:{x:290,y:430}, nqe87:{x:545,y:430} };
var SHORT_LABEL = { sum:"Sum of the First n Numbers" };
```

Concept nodes — `var CONCEPTS` (verbatim, §5.1):

```js
var CONCEPTS = [
  {id:"c-prime", label:"Prime number", sub:"definition", x:105, y:95},
  {id:"c-div", label:"Divisibility & parity", sub:"definitions", x:300, y:55},
  {id:"c-contra", label:"Proof by contradiction", sub:"method", x:545, y:55},
  {id:"c-induct", label:"Induction", sub:"method", x:775, y:95},
  {id:"c-right", label:"Right angle & area", sub:"definitions", x:105, y:350},
  {id:"c-jensen", label:"C_d — Jensen gap constant", sub:"definition (NQE)", x:715, y:378}
];
```

Node ids, theorem names and types:

| Node id | Type | Label / theorem name | Source reference in the node data |
|---|---|---|---|
| `primes` | theorem | Infinitude of Primes | None in node data; source is in the proof record (§4.1) |
| `sqrt2` | theorem | Irrationality of √2 | None in node data; source in proof record (§4.2) |
| `sum` | theorem | Sum of the First n Numbers | None in node data; source in proof record (§4.3) |
| `pythagoras` | theorem | Pythagorean Theorem | None in node data; source in proof record (§4.4) |
| `nqe87` | theorem | NQE Theorem 8.7 | None in node data; source in proof record (§4.5) |
| `c-prime` | definition | Prime number | None |
| `c-div` | definitions | Divisibility & parity | None |
| `c-contra` | method | Proof by contradiction | None |
| `c-induct` | method | Induction | None |
| `c-right` | definitions | Right angle & area | None |
| `c-jensen` | definition (NQE) | C_d — Jensen gap constant | None |

**No node carries a source reference.** Sources exist only in the proof records, not in the graph data.

### 10.2 Edges (8 total, verbatim)

```js
/* [from, to, label, label position along the line (0-1), label x-offset, label y-offset] */
var EDGES = [
  ["c-prime","primes","depends on",0.5,-4,-10],["c-div","primes","uses",0.45,-32,-6],["c-div","sqrt2","uses",0.62,34,-8],
  ["c-contra","sqrt2","proved by",0.5,46,-4],["c-contra","primes","modern telling uses",0.40,0,-14],
  ["c-induct","sum","proved by",0.5,40,-6],["c-right","pythagoras","depends on",0.5,20,-10],
  ["c-jensen","nqe87","defines C_d in",0.55,0,-22]
];
```

| # | From | To | Relationship label (verbatim) |
|---|---|---|---|
| 1 | `c-prime` (Prime number) | `primes` | depends on |
| 2 | `c-div` (Divisibility & parity) | `primes` | uses |
| 3 | `c-div` (Divisibility & parity) | `sqrt2` | uses |
| 4 | `c-contra` (Proof by contradiction) | `sqrt2` | proved by |
| 5 | `c-contra` (Proof by contradiction) | `primes` | modern telling uses |
| 6 | `c-induct` (Induction) | `sum` | proved by |
| 7 | `c-right` (Right angle & area) | `pythagoras` | depends on |
| 8 | `c-jensen` (C_d — Jensen gap constant) | `nqe87` | defines C_d in |

**No edge carries a source reference, a confidence value, or an `MN-DEP` id.** No theorem-to-theorem edge exists. The graph therefore does not implement the spec's `MN-DEP` dependency records (§3.2.6) — it is a concept-to-theorem display graph, not a theorem dependency graph.

### 10.3 Alternative proof routes — how they are represented

Alternative routes are **not in the graph**. They are stored only as `alternatives` arrays on the proof records (§4), 7 routes total:

| Theorem | Alternative routes | Each route carries |
|---|---|---|
| primes | 2 (Euler's analytic proof 1737; Modern contradiction telling) | `name`, `desc`, `ancestry` (string), `evidenceNote` (string) |
| sqrt2 | 1 (Proof using unique prime factorisation) | same four fields |
| sum | 2 (The pairing proof; The picture proof) | same four fields |
| pythagoras | 2 (Rearrangement/dissected proof; Similar-triangles proof) | same four fields |
| nqe87 | 0 (`alternatives: []`) | — |

Each alternative's `ancestry` is a single arrow-separated string (e.g. "Definition of prime → harmonic series behaviour → product formula for the zeta function → divergence of Σ 1/p → infinitely many primes"), not a structured list of dependency records, and its `evidenceNote` is a prose string, not the five-dimension scores. Alternatives do **not** carry their own full five-dimension arrays in the data — the spec's requirement (§3.5.3) that each route has "its own ancestry timeline and its own five evidence dimensions" is only partly met: each route has its own ancestry string and a prose evidence note, not a five-dimension record.

### 10.4 Dependency order vs discovery order — stored separately (quoted fields)

The two orders are stored as two separate fields on every proof record. Quoted from the source (primes):

```js
  logical:[
    ["Definition — prime number","concept","A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."],
    ["Definition — divisibility","concept","What it means for one number to divide another exactly, with nothing left over."],
    ["Fact — every number > 1 has a prime divisor","concept","Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."],
    ["Construction — multiply the list and add 1","concept","Builds the number N that no listed prime can divide."],
    ["Theorem — Infinitude of Primes","","The conclusion: no finite list of primes is complete."]
  ],
  historical:[
    ["c. 300 BCE","Euclid, Elements Book IX, Proposition 20","The earliest surviving traceable proof, written in Alexandria."],
    ["1737","Euler's analytic proof","Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."],
    ["1955","Fürstenberg's topological proof","A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."]
  ],
```

The render code builds the `logical` and `historical` blocks as separate labelled sections. The data structure therefore satisfies the frozen distinction (discovery order ≠ dependency order, shown separately) at the data level. Full `logical`/`historical` contents for all five records are in §4.

## 11. Functional testing — exact tests performed

### 11.1 Automated tests

**None. NOT CREATED.** No automated test suite, test runner, test file, or CI test job for the prototype exists anywhere in the project. No test was run automatically by this audit either.

### 11.2 Manual / visual inspection — builder's checks (NOT independent verification)

The only functional checks on record are the builder's own, reported in the Stage 2 completion handoff (5 Dec 2026). Exact claims, quoted in substance:

1. "Audit pass" over the prototype — claimed PASS. No audit checklist, no list of items checked, and no log file exists.
2. "No console errors" — claimed. No console log was saved.
3. "No broken assets" — claimed. The export confirms there are no external assets to break (`inlined_assets: 0`, `unresolved_assets: []`, no external URLs).
4. "No mobile overflow" — claimed, at 390px width; "ancestry chains wrap and are fully readable at 390px".
5. Tabs, search ("triangle" → Pythagoras only; "NQE" → Theorem 8.7), proof pages and Back navigation — "probed working" (claimed).
6. An early audit finding (NQE 8.7 swept under a blanket "proven" label) — "fixed and re-audit confirmed it resolved" (claimed). The current source confirms the fix is present in the data: the graph text states NQE 8.7 "is not labelled proven anywhere in MATHNET", and its badges are `["ai","pending"]`.

**These are builder checks, not independent verification.** This audit labels them as such and does not repeat them as verified findings. This audit's own examination was **source-text inspection only** (reading the exported HTML and the `.md` files); it did not click through the live prototype in a browser, so it cannot confirm or deny B1–B6 from its own observation.

### 11.3 Failures, limitations and untested features

- **Failures found by this audit (source level):** D2 (NQE 8.7 admission vs §5.2), D3 (dimension-3 "present" claims unverified by any run), D4 (prototype Lean log is a reworded presentation, not the recorded output) — see §8. No functional failure (crash, broken link, rendering error) was observed in source inspection, and none is claimed.
- **Limitations:** the graph has only 11 nodes / 8 edges and no theorem-to-theorem edges (§10); alternative routes are not in the graph (§10.3); no `MN-` IDs or spec schemas are implemented (§4.6); Levels 4–6 do not exist (Levels 1–3 only, §12); there is no live Lean execution — the Lean Centre is a static display of a recorded run.
- **Untested features (no test record at all):** live click-through of every tab, filter, zoom/pan, node inspector, search query, proof page, Levels journey step, and Lean Centre rendering; accessibility; performance with more than 5 records; cross-browser behaviour; any user testing. All **UNTESTED** by any party on record.

## 12. Mathematical records — complete (Part 2 restatement)

The five complete theorem records are in §4 of this file, verbatim from the prototype source: exact statements, 5-step proofs (4 status-note entries for nqe87), assumptions as stated in the records, traceable sources as named in the records, and all five evidence dimensions kept separate for each record. That section is the complete record package; it is not repeated here to avoid divergence between two copies. Key facts restated for this section:

- **Four classical records** (primes, sqrt2, sum, pythagoras): established proof in recognised literature **present**; peer-reviewed publication **absent** (pre-modern); formal Lean verification **present** as claimed in the data — **unverified by any recorded run in this project** (D3); independent reproduction **present**; AI contribution **absent**.
- **NQE Theorem 8.7 — restricted status preserved:** established proof in recognised literature **absent**; peer-reviewed publication **absent**; formal Lean verification **absent** (NOT Lean-verified, no Lean formalisation exists); independent reproduction **absent**; AI contribution **present** (AI verification via SymPy only). Badges: "AI-verified (SymPy)", "Awaiting human specialist review". It is not labelled proven anywhere in the prototype.
- **Levels 1–3 (Proof Journey, `LEVELS` data, verbatim structure):** Level 1 "Mathematical Foundations" (visit: pythagoras; scaffold 4 steps); Level 2 "First-Principles Reasoning" (visit: primes, sqrt2; scaffold 4 steps); Level 3 "Intermediate Proof Techniques" (visit: sqrt2, sum, nqe87; scaffold 5 steps, including a generalisation challenge). Each level has `name`, `lede`, `skills` (4 items each) and a fading-support `scaffold`. Levels 4–6: **NOT CREATED**.

## 13. Lean evidence — verbatim files, terminal output, Mathlib status

### 13.1 Files verbatim

`Test.lean`, `lakefile.toml`, `lean-toolchain` and `lake-manifest.json` are reproduced verbatim in §6.1–§6.5 of this file. The other `.lean` sources (`Leantest.lean`, `Leantest/Basic.lean`, `Main.lean`) are reproduced verbatim in §6.2 — they are the default `lake init` "Hello, world!" scaffold and contain no mathematics.

### 13.2 Exact terminal output

The exact recorded terminal output is reproduced verbatim in §6.6 (installation check table, `lean Test.lean` output with exit code 0, `lake build` 11/11 output with exit 0, and the Mathlib attempt record). No separate build-log file exists — **NOT CREATED** as a standalone log file; §6.6 is the complete recorded log.

### 13.3 Prototype Lean Centre text (as displayed, for comparison with §6.6)

The Lean Centre in the prototype displays (text extracted from the exported HTML):

- "Lean 4.36.0 · Lake (build tool) 5.0.0 · elan (installer) 4.4.0 · Run date 5 Dec 2026 · Exit code 0 — success"
- "What the run checked: ✓ 2 + 2 = 4 — proved by rfl … ✓ 3 ∣ 12 … ✓ a + b = b + a … ✓ 1 + 2 + 3 = 6"
- Recorded log block: "# MATHNET core-Lean demonstration — recorded run, 5 Dec 2026 # Toolchain: Lean 4.36.0 · Lake 5.0.0 · elan 4.4.0 · core Lean only — example : 2 + 2 = 4 := rfl; example : 3 ∣ 12 := by decide; example (a b : Nat) : a + b = b + a := Nat.add_comm a b; example : 1 + 2 + 3 = 6 := rfl — $ lean demo.lean (no errors, no warnings — all four statements accepted) $ echo $? 0"
- "Mathlib was NOT tested in this run. Mathlib is the big shared library of formalised maths that Lean users build on. Its download was incomplete when this specification was frozen, so the run above used core Lean only. MATHNET does not claim a Mathlib verification it didn't do. Where a proof page says a result 'has a Lean formalisation in Mathlib', that describes the formalisation existing in the library — it is separate from this demonstration run, and the page keeps the two facts apart."

Discrepancy D4 (§8) applies: the prototype log uses `example` statements and a file called `demo.lean`, and omits the `#check` lines; the test record used named `theorem`s in `Test.lean` with `#check` output. The toolchain, date, four statements and exit code 0 agree.

### 13.4 Mathlib — explicitly UNTESTED

Mathlib is **UNTESTED** until an actual Mathlib-dependent proof compiles successfully. No such proof exists: no `.lean` file in the project imports Mathlib, no Mathlib lemma was verified, no `lake exe cache get` run is recorded, and no Mathlib build log exists.

On the `.lake/packages/mathlib` presence (4.0 GB project directory; `mathlib` package 3.8 GB): the directory exists on disk with `Mathlib/`, `Mathlib.lean`, `Archive/`, `Cache/`, `docs/` and a `lake-manifest.json`. What this proves: package files were fetched to disk at some point after the test record's 16:43 UTC termination note. What it does **not** prove: that Mathlib builds, that the prebuilt cache was fetched, that any Mathlib-dependent statement compiles, or that any MATHNET theorem is Lean-verified. **Presence of fetched packages is not a compiled Mathlib proof.** The test record's statement that the fetch was terminated is out of date as to the files' presence (D5), but the conclusion — Mathlib untested — stands unchanged.

## 14. Persistence and recovery

### 14.1 Can the project be exported as a complete recoverable directory?

**Yes, with the limits below.** The on-disk project `workspace/commercial/mathnet/` plus the exported prototype HTML together constitute the complete recoverable record:

| Component | Location | Recoverable? |
|---|---|---|
| Research, spec, Lean test record, README | `workspace/commercial/mathnet/*.md` | Yes — plain files in the workspace |
| Lean test source + Lake project | `workspace/commercial/mathnet/lean-test/` (incl. `.lake`, 4.0 GB) | Yes — plain files; the 4.0 GB `.lake` directory is the bulky part and can be re-fetched (`lake update`) rather than backed up, but no backup policy exists on record |
| Prototype (complete, self-contained) | Export `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html` (74,839 bytes) | Yes — dependency-free static page; open in any browser or host statically |
| Prototype (inside Muse) | Artifact slug `mathnet-mathematical-intelligence-network`, v1, unshared | Yes, inside Muse, per `artifact.status`; no external backup of the artifact itself beyond the export |

### 14.2 Files or data that exist ONLY inside the temporary web artifact

- **The five theorem records, the graph data (`CONCEPTS`/`EDGES`/`POS`), the `LEVELS` data, and the Lean Centre display text exist only inside the artifact** — they have no separate file in `workspace/commercial/mathnet/`. The export at `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html` is now the durable copy of that data; before this audit's export, the only copy was inside the Muse artifact. If the artifact were deleted without that export, the theorem/graph/Levels data would be lost. The export mitigates that, but there is no automated backup or versioning of it.
- **No other artifact-only data was found.** All other project content (research, spec, Lean files) lives in `workspace/commercial/mathnet/`.

### 14.3 GitHub / cloud persistence

**NOT ESTABLISHED.** No GitHub repository exists (§2). No cloud backup, no Drive copy, no other hosted copy of the project was found or is claimed. Do not claim GitHub or cloud persistence for MATHNET — none exists on record. The only persistence is the local workspace files, the Muse artifact, and the single exported HTML file.

## 15. Documentation correction — the five-dimensions discrepancy

### 15.1 The two conflicting sets

**Research document** (`01-research-feasibility.md`, §Scope, "Five evidence dimensions (per MATHNET brief)"):

1. mathematical maturity
2. proof ancestry
3. AI discovery
4. formal verification
5. human verification

**Frozen specification** (`02-technical-specification.md`, §3.3):

1. established mathematical proof in recognised literature
2. peer-reviewed publication
3. formal Lean verification
4. independent reproduction
5. AI contribution to discovery or formalisation

The research file also repeats its own set in §5 ("Recommended scope", item 2: "Five evidence dimensions per record (maturity, ancestry, AI discovery, formal verification, human verification)").

### 15.2 Which is authoritative

**The frozen specification (§3.3) is authoritative**, per Jake's clarification of 5 Dec 2026 ~4:39pm, as recorded in the spec's scope-change log (§0) and in `README.md` ("Known discrepancy (flagged, not hidden) — The spec is authoritative"). **The specification is not changed by this audit.**

### 15.3 What the prototype follows

The prototype follows the **spec's five** — its `evidence` arrays on all five records use the spec's dimension names verbatim ("Established proof in recognised literature", "Peer-reviewed publication", "Formal Lean verification", "Independent reproduction", "AI contribution"). Nothing in the prototype follows the research document's set: the words "mathematical maturity" as an evidence dimension do not appear in the prototype data (maturity appears only as a concept — the learning Levels — not as a scored dimension).

### 15.4 What, if anything, needs correcting

- **The research document (01) is the document that is wrong** against the frozen spec. It was written before / alongside the clarification and was frozen as it stands at the 4:42pm spec freeze; it has not been corrected. Correction would mean editing `01-research-feasibility.md` to replace its five-dimensions set with the spec's §3.3 set and adding a dated correction note — **this audit does not make that edit** (evidence collection only; no specification or document changes). The discrepancy is recorded here and in the README; the spec remains authoritative.
- **No prototype change is needed** on this point: the prototype already follows the authoritative set.
- **Related note:** the research file's set is not merely a relabelling — "mathematical maturity" and "proof ancestry" are not evidence dimensions in the spec at all (ancestry is a separate feature, §3.5; maturity is a learning concept, §7). Treating the two sets as interchangeable would be an error; they are different frameworks, and only the spec's is in force.

---

## 16. Scope clarification — world proofs only (Jake, 5 Dec 2026 ~5:12pm)

**MATHNET's collection is PROVEN, CHECKABLE proofs from the ENTIRE WORLD — not from Jake's work.** Jake's own work (NQE, EMO, CCA, Ingression, EVG, Synthetic Minds, his books) does **NOT** go in as collection records unless and until it independently meets the same bar as any other world proof (established literature + human review, per spec §5.2).

The app is **ONE PLACE** where users can see **ALL proven proofs and ALL information about them** — the five evidence dimensions, ancestry, alternative proofs, sources.

**Prototype check (5 Dec 2026 ~5:13pm, from the exported source):** the prototype's theorem records are exactly five IDs — `primes`, `sqrt2`, `sum`, `pythagoras`, `nqe87`. The **only** Jake-work record in the main collection is NQE Theorem 8.7 (`nqe87`), which is already being removed under Jake's 5:10pm D2 decision (pull out until human review). **No other Jake-work item is in the main collection** — EMO, CCA, Ingression, EVG and Synthetic Minds appear only in the NQE proof page's exclusion note stating they are proposed frameworks, **not** in the collection, with no proof records. The four classical theorems (primes, sqrt2, sum 1..n, Pythagoras) are world proofs and stay.

**Quarantine note:** NQE Theorem 8.7's record is retained in the audit/spec files as a quarantined record with its restricted status (AI-verified SymPy only, awaiting human specialist review, NOT peer-reviewed, NOT Lean-verified), clearly marked as removed from the main graph pending human review (Jake's decision, 5 Dec 2026 ~5:10pm). Spec §5.2 is **not** amended — this is enforcement of §5.2 as written.

---

## 17. Fixes log — credibility fixes, 5 Dec 2026 ~5:10–5:35pm (audit §16 is the scope clarification; this is the fix record)

**Scope of this log:** Jake's audit verdict (5 Dec ~5:10pm) — prototype is a solid visual proof-of-concept, NOT a verified MVP; unsafe to publish/share externally until D3, D4, D2 resolved. Fix order executed below. £0 spent. Nothing published or shared externally. Frozen spec NOT changed except where a decision is recorded as enforcement of §5.2 as written (D2).

### 17.1 Persistence — GitHub repo: NOT CREATED (blocked, reason recorded)

- Attempted 5 Dec ~5:12pm via the GitHub connector (`create_repository`, private repo `mathnet`, account JRiley90 / Jake Harry Riley, jakeriley407@gmail.com, OAuth connected).
- **Exact failure:** `failed to create repository: POST https://api.github.com/user/repos: 403 Resource not accessible by integration`. Root cause: the Muse GitHub App (`meta-muse-ai`) is **not installed** on Jake's GitHub account, so the App's token cannot create a repository. Not an auth failure.
- **Verified NOT CREATED:** `search_repositories` for `mathnet user:JRiley90` returns `total_count: 0`; `get_file_contents` on `JRiley90/mathnet` returns `404 Not Found`. No repo URL exists; none is claimed. No files pushed, no commit, no tag.
- **Unblock step (needs Jake, account owner):** install the Muse GitHub App at https://github.com/apps/meta-muse-ai/installations/new — then retry `create_repository` + snapshot push. If creation still fails after installation, fallback is Jake creating the empty private `mathnet` repo himself in the GitHub web UI, after which the connector push can proceed.
- **Ready for retry:** all 10 snapshot files verified present and UTF-8 (~292 KB total): README.md, 01-, 02-, 03-, 04- files, lean-test/Test.lean, leantest/lakefile.toml, lean-toolchain, lake-manifest.json, and the exported HTML (74,839 bytes at audit time). `workspace/commercial/mathnet/.gitignore` prepared containing exactly `.lake/` — the 4.0 GB `.lake` build packages are excluded. Caveats: tagging `v0.1-audit-snapshot` is not possible through the connector (no create-tag tool — version marker would be the commit message); the retry needs two `push-files` calls (files span two source dirs), producing two commits on `main`.
- **Persistence as it stands:** the prototype data still exists only inside the Muse artifact and the exported HTML copy. The export was re-generated after the fixes on 5 Dec ~5:19pm at `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html` (68,385 bytes, 4 records, 0 NQE mentions — verified by grep). Still no off-device/cloud redundancy until the GitHub repo exists.

### 17.2 D4 — Lean Centre log: FIXED (verbatim Test.lean)

- Artifact edit applied 5 Dec ~5:13pm (slug `mathnet-mathematical-intelligence-network`, build 91f9119a). The Lean Centre `<pre>` block now shows Test.lean verbatim: the four named theorems (`two_plus_two`, `three_dvd_twelve`, `add_comm_example`, `sum_first_three`), both `#check` lines, command `lean Test.lean; echo "EXIT CODE: $?"`, and the exact terminal output (`2026-12-05 16:35:58 UTC`, the two `#check` results, `EXIT CODE: 0`). Term-head relabelled "Test.lean · lean run · 5 Dec 2026". No `demo.lean`, no `example :` statements, no cleaned-up summary line. Version boxes and the Mathlib-NOT-tested callout unchanged.
- **Verified:** builder source check (new `<pre>` printed back, byte-for-byte match); independent inspection 5 Dec ~5:15pm (B6 PASS — displayed text matches, no `demo.lean`, no `example :` anywhere in current source); re-export grep 5 Dec ~5:19pm (0 hits for `demo.lean` / `example :`).

### 17.3 D2 — NQE Theorem 8.7 removed from the main graph: DONE (Jake's decision, 5 Dec ~5:10pm)

- Jake chose option (b): **pull NQE 8.7 out until it has human review**. Spec §5.2 is **not** amended — this is enforcement of §5.2 as written.
- Removed from the prototype only (artifact edit, same build as D4): proof record, graph node and position, the `c-jensen` concept node and its edge, the Quantum information and AI-checked filters, the amber legend entry, the Level 3 Proof Journey visit entry, and its detail-page-only block. Tagline, graph text, Explore text, scope strip and footer now describe exactly **four** established proven results.
- **Verified:** builder source check (PROOFS = exactly 4 ids: primes, sqrt2, sum, pythagoras; CONCEPTS 5 entries, `c-jensen` gone; EDGES 7 entries; POS 4 entries; Level 3 visit `["sqrt2","sum"]`; grep: no `nqe87`, `NQE`, `Jensen`, `Quantum information`, `demo.lean`, `five records` or `a fifth`); inspection B3/B5 (search "NQE" matches nothing); re-export grep 5 Dec ~5:19pm (0 hits for `nqe87` / `NQE`).
- **Quarantine:** NQE 8.7's record is retained in the audit/spec files as a quarantined record with its restricted status (AI-verified SymPy only, awaiting human specialist review, NOT peer-reviewed, NOT Lean-verified), marked as removed from the main graph pending human review. Collection is now four classical theorems until NQE 8.7 passes human review.
- **Scope clarification recorded (§16, Jake 5 Dec ~5:12pm):** MATHNET's collection is PROVEN, CHECKABLE proofs from the ENTIRE WORLD — not from Jake's work. Jake's own work (NQE, EMO, CCA, Ingression, EVG, Synthetic Minds, his books) does NOT go in as collection records unless and until it independently meets the same bar as any other world proof (established literature + human review, per spec §5.2). Prototype check 5 Dec ~5:13pm (exported source): the only Jake-work record in the main collection was NQE 8.7 — **no other Jake-work item is in there** (EMO, CCA, Ingression, EVG, Synthetic Minds appear only in the NQE page's exclusion note, stating they are not in the collection). The four classical theorems are world proofs and stay. Recorded in §16 and in README.md.

### 17.4 D1 — Research-doc erratum: FIXED

- Dated erratum note added at the top of `01-research-feasibility.md` (5 Dec ~5:12pm): its five-dimensions set (mathematical maturity, proof ancestry, AI discovery, formal verification, human verification) is **superseded** by frozen spec §3.3 (literature / peer review / Lean / independent reproduction / AI contribution). Spec unchanged; the erratum corrects the record only. §15.4's "correction edit … not fixed" line in this audit is now superseded by this fix — the edit was made as part of the fix job, not by the audit itself.

### 17.5 D3 — Strong path: ALL FOUR CLASSICAL THEOREMS LEAN-VERIFIED ✅

- `VerifyClassics.lean` written at `lean-test/leantest/Leantest/VerifyClassics.lean`, imported from `Leantest.lean`. `lake exe cache get` — **exit 0** (4,389 files downloaded + decompressed, "Completed successfully in 221285 ms!", no source compilation). `lake env lean Leantest/VerifyClassics.lean` — **exit 0** (17:33:32 UTC, silence + exit 0 = kernel accepted all four `example`s). Cross-check `lake build Leantest.VerifyClassics` — **exit 0** ("Build completed successfully (4335 jobs)", only 4 benign "module system" advisory warnings).
- **Mathlib rev:** `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (input rev `v4.36.0`, verified against `lake-manifest.json`). Lean 4.36.0 / Lake 5.0.0.
- **Per-theorem exact declarations (each proved by `exact` on the named declaration):**
  1. Infinitely many primes — `Nat.infinite_setOfPred_prime` — `Mathlib/Data/Nat/PrimeFin.lean:27` (`Nat.infinite_setOf_prime` exists only as a deprecated alias since 2026-07-09).
  2. Irrationality of √2 — `irrational_sqrt_two` — `Mathlib/NumberTheory/Real/Irrational.lean:139`.
  3. Sum 1..n = n(n+1)/2 (doubled form) — `Finset.sum_range_id_mul_two` — `Mathlib/Algebra/BigOperators/Intervals.lean:175`.
  4. Pythagoras (orthogonal vectors) — `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero` — `Mathlib/Analysis/InnerProductSpace/Basic.lean:579` (Mathlib doc comment: "Pythagorean theorem, vector inner product form"; no theorem in Mathlib is named "Pythagoras" — full-tree case-insensitive search: zero hits).
- **Recorded:** §6 appended to `03-lean-test.md` (now 407 lines; §§1–5 untouched) with the file verbatim, both full logs, per-theorem verdicts, and the failed attempts. Verified live by reading §6 and `VerifyClassics.lean` on disk.
- **Failed attempts (honest record, in §6):** (1) first run with `import Mathlib` killed after >14 min still loading oleans (VM CPU-throttled) — switched to four narrow imports, identical verification strength; (2) first narrow run exited 1 on one error (scoped `⟪x, y⟫` notation not active for general `𝕜`) — fixed by writing `inner 𝕜 x y = 0`, same term. Full `lake build` killed at 18,270/27,379 jobs (compiling C objects for the exe target); targeted build used instead.
- **Fallback NOT needed:** Dimension 3 is PRESENT for all four classical theorems — no downgrade to "unverified" in the prototype. D3 is therefore **resolved** by the strong path, not the fast path.
- **Sources for the theorem names:** no arXiv/AI papers were used for D3. Per Jake's 5:19pm standing instruction (papers as sources only, never evidence), §6 states this explicitly: every declaration name came from live `grep` of the Mathlib source on disk, confirmed by the exit-0 compiles. No paper claim is presented as verified. No paper informed any other fix in this log.

### 17.6 Gemini use — NOT PERFORMED (blocked for this subagent; pending parent launch)

- Jake's instruction (5 Dec ~5:14pm): use Gemini's full capabilities as well as Muse's for the MATHNET fixes (e.g. Gemini to draft VerifyClassics.lean, double-check the D4 verbatim log patch, independently re-check the prototype after the fixes). Muse still verifies everything live and owns the final audit log.
- **Status:** a generic subagent cannot launch browser tasks, so no Gemini browser task was run in this fix job. **This step is pending the parent agent launching the browser task** (Gemini Pro, signed in as jakeriley407@gmail.com). If/when it runs, record here which parts Gemini did and what Muse verified live. Gemini's output must never be presented as finished without a live check. The D3 Lean work above was done by Muse alone and verified by live exit-0 compiles; it does not depend on a Gemini draft.

### 17.7 Functional click-through (independent inspection, 5 Dec ~5:15pm, build 91f9119a)

- **B1 PASS** — renders, nav 200, console errors [], warnings [], broken assets [], no external requests.
- **B2 PASS on overflow (0px at 390px), ancestry readability at 390px UNVERIFIED** — mobile screenshot shows only the top of the Universe view; no mobile proof-detail screenshot exists.
- **B3 code/DOM-verified, NOT live-typed on this build** — "triangle" occurs only in the Pythagoras record, so only Pythagoras can match; "NQE" occurs in no searchable field, so 0 matches. No typing screenshot in the latest capture.
- **B4 controls present and wired, movement NOT live-observed** — zoom 0.5–2.2, drag re-renders; no drag/zoom state change observed. Harness flags every graph node label as text-truncated (14–60px) though labels look complete in screenshots — flagged discrepancy, not a confirmed clipping failure.
- **B5 structure present, NOT live-observed; NEW FINDING — Back navigation bug:** Back button is hard-coded to `showView('explore')` — it returns to Explore even when the proof was opened from the graph inspector or a Journey level. It does NOT return to the previous view in those entry paths. (Fix not yet applied — needs a builder edit to remember the originating view.)
- **B6 PASS** — Lean log shows Test.lean with all four named theorems and "EXIT CODE: 0"; no `demo.lean`, no `example :`.
- **Collection count CONFIRMED FOUR**; NQE 8.7 appears nowhere in graph, Explore or Journey.
- **Caveat:** the latest capture is render-only — B3–B5 rest on source/DOM inspection, not a live click-through on the current 4-record build. A genuine live click-through (typing, dragging, zooming, opening proof pages from Explore/graph/Journey, 390px ancestry check, with screenshots at each step) is still outstanding and is the parent agent's browser-task step.

### 17.8 Proof credits (Jake's rule, 5 Dec ~5:19pm)

- Rule: every proof record must credit its author(s)/discoverer(s)/prover(s) by name where known, with source reference — where unknown, say so plainly, never blank or guessed. No proof goes in without a credit line.
- **Check (5 Dec ~5:19pm, current export after fixes):** all four classical theorems already carry credits, and they are rendered on the proof pages (Source/Author/Date block) and on Explore cards ("Author: … · …"):
  - Primes — **Euclid**, c. 300 BCE, Euclid, Elements, Book IX, Proposition 20.
  - √2 — **Unknown — traditionally attributed to the Pythagoreans**, date unknown (ancient; proof in the tradition of Euclid's Elements, Book X) — stated plainly as unknown, not guessed.
  - Sum 1..n — **Unknown** (result known since antiquity; induction proof is the standard modern form), date unknown for the original result — stated plainly.
  - Pythagoras — **Euclid (proof as recorded); the result was known in several ancient cultures**, c. 300 BCE, Elements, Book I, Proposition 47.
- **No credits were added or corrected** — none were missing. Rule satisfied as it stands; recorded here for the audit.

### 17.9 What remains pending

- **GitHub repo** — NOT CREATED; blocked on Jake installing the Muse GitHub App (see §17.1). Until then, no off-device/cloud redundancy: prototype data lives only in the Muse artifact + the exported HTML copy.
- **Gemini cross-check** — NOT PERFORMED; pending parent-agent browser task (see §17.6).
- **Genuine live click-through** — NOT PERFORMED on the current 4-record build; B3–B5 rest on code/DOM inspection (see §17.7). Outstanding, plus the **Back-navigation bug** (always returns to Explore) is a known unfixed defect to repair.
- **D2** — resolved by Jake's decision (pull out, §17.3). No spec amendment was made. NQE 8.7 returns only after human review.
- **D3, D4, D1** — resolved (see §17.5, §17.2, §17.4). **D5/D7** (Mathlib fetch provenance) — partly closed: Mathlib rev is now pinned and verified (`fc4f59e5…`), and a Mathlib-dependent proof now compiles (see §17.5); the original fetch's provenance (how 3.8 GB arrived after the recorded SIGTERM) remains unrecorded.
- **D6** (no MN- IDs / no theorem-to-theorem edges / alternatives as prose) — NOT fixed in this job; remains as recorded MVP debt.
- **Still NOT published or shared externally.** The prototype remains safe to view privately; publication still needs Jake's separate approval.

---

## Audit close — NOT CREATED / NOT ACCESSIBLE summary

**NOT CREATED:**
- Live prototype URL (not deployed / not shared)
- GitHub repository for MATHNET
- `MN-THM` / `MN-PRF` / `MN-FML` / `MN-VRF` / `MN-DEP` / `MN-SRC` record IDs or JSON record files
- Automated test suite for the prototype (no test files, no test runner)
- Standalone Lean build-log file (recorded output exists only inside `03-lean-test.md`)
- Any Lean formalisation of any of the five theorems; any Mathlib-dependent proof
- Levels 4–6 pathways; public launch; commercial pricing
- Correction edit to `01-research-feasibility.md` (discrepancy recorded, not fixed)

**NOT ACCESSIBLE:**
- The artifact's original builder source files, if any existed separately from the built page (the export is the built page)
- The artifact's internal build history beyond v1
- Commit history / remotes / status of the `lean-test/leantest/.git` repo (no git command run during this audit, per execution-risk check)
- A live-browser click-through of the prototype (not performed by this audit)

**NOT PERFORMED by this audit:**
- Lean re-run (blocked by execution-risk check on the `.git` hooks content; see §6.7)
- Independent functional testing of the prototype in a browser (source-text inspection only)

**Audit file:** `workspace/commercial/mathnet/04-independent-audit-2026-12-05.md` (this file).
**Export evidence copy:** `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html` (74,839 bytes).

---

## §18 Gemini cross-check fixes (5 Dec 2026 ~17:45–17:50 UTC)

Gemini Pro cross-check ("MathNet VerifyClassics Audit", https://gemini.google.com/app/999dbe8b38a459d7, 5 Dec 2026 ~5:44pm) found 2 MAJOR flaws + 5 lesser ones in the §17 fixes. All seven were fixed in this job by Muse (live verification below); Gemini's independent draft was downloaded to `workspace/browser_downloads/sess-2269241812/browser-download-20261205T174409.990964225Z-0-gemini-code-1796492650852.txt` — drafted, NOT compiled by Gemini. Every Gemini-proposed declaration was compiled live by Muse (exit 0) before being accepted. £0 spent, nothing published, frozen spec NOT changed (no §5.2 amendment, no spec rule changed).

### 18.1 Flaw 1 (MAJOR) — Pythagoras mismatch — FIXED

- **Flaw:** prototype Dimension 3 described the geometric iff on three points in a "Euclidean plane", but VerifyClassics.lean had only checked the inner-product vector form (`norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`, one-way).
- **Fix:** the Geometry iff theorem was added as example 4a and compiled:
  `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
  (`Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326`, verified
  live by `grep -n` against rev fc4f59e). The inner-product form was kept as
  example 4b, labelled as the vector form. Prototype Dimension-3 copy was
  corrected to match the theorems actually checked, in a real Euclidean
  space (not "plane"). Evidence: revised `lake env lean` exit 0 (§6.3),
  targeted `lake build` exit 0, 4,709 jobs (§6.4).

### 18.2 Flaw 2 (MAJOR) — Stale/contradictory Lean Centre — FIXED

- **Flaw:** prototype exported ~17:19 UTC carried Dimension 3 "present" citing Mathlib while the §6 Mathlib run was 17:33 UTC, and the Lean Centre callout still said "Mathlib was NOT tested in this run… MATHNET does not claim a Mathlib verification it didn't do."
- **Fix:** prototype rebuilt (build v3, build id `e2e5ffaa-4c6f-4021-bdc8-02f4b2886b99`, shipped 5 Dec 2026 17:50:04 UTC, source sha256 `b5d557d53982cd3747f0cf9a0ede7f66377f26266a946dfe251f4ec7e20bab8e`) embedding the actual VerifyClassics.lean run (Mathlib rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Lean 4.36.0, `#print axioms` output). Stale callout removed. Copy now separates "upstream Mathlib formalisation" from "local MATHNET replay" in those words. Independently verified by artifact inspection e1753c99 (5 Dec 2026 ~17:52 UTC): all five fixes present verbatim in the shipped index.html (73,245 bytes); no "NQE", "Theorem 8.7", "Mathlib was NOT tested", or "Euclidean plane" anywhere in source or capture text. Caveat: the inspection render capture only opened the Universe tab, so the Pythagoras detail page was verified from shipped source data, not a visible detail-page screenshot — a live click-through opening that page remains the recommended follow-up (see §18.10).

### 18.3 Flaw 3 — §6 verdict overstates — FIXED

- **Flaw:** "DIMENSION 3 IS PRESENT" overstated a run that type-checked against 4,389 pre-built cached .olean files without recompiling Mathlib from source and without `#print axioms`.
- **Fix:** `#print axioms` added for all five declarations used; re-run (`lake env lean` ~17:46 UTC, exit 0; targeted `lake build` ~17:47 UTC, exit 0, 4,709 jobs). Axiom closure recorded verbatim in §6.7: every declaration depends only on [propext, Classical.choice, Quot.sound] — no sorryAx, no custom axioms. File SHA-256 recorded in §6: `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`. Verdict restated in §6 and in the prototype: "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure; upstream proofs not recompiled from source."

### 18.4 Flaw 4 — Non-verbatim timestamp — FIXED

- **Flaw:** "2026-12-05 16:35:58 UTC" appeared inside the Lean Centre `<pre>` and §2, but no command shown produces it.
- **Fix:** prototype Lean Centre split into two labelled blocks — "Test.lean — the file as run" and "Terminal transcript — the run" — with the timestamp moved into the transcript term-head metadata ("Recorded 5 Dec 2026, 16:35:58 UTC · lean run · exit code 0"), not inside stdout. §2 of `03-lean-test.md` corrected the same way (timestamp now labelled run metadata, not program output).

### 18.5 Flaw 5 (minor) — Sum wording — FIXED

- **Flaw:** `Finset.sum_range_id_mul_two` (n) gives the doubled form 2·∑ = n(n+1), NOT n(n+1)/2.
- **Fix:** switched to `Finset.sum_range_id` (n + 1) for the direct /2 form (`Mathlib/Algebra/BigOperators/Intervals.lean:185`, verified live). §6.5 table and the prototype sum record updated consistently; the sum statement itself (1 + … + n = n(n+1)/2) was already correct as mathematics and is unchanged.

### 18.6 Flaw 6 (minor) — History precision — FIXED

- **Flaw:** √2 credit treated the Book X Prop 117 proof as the original; it is a later interpolation (Appendix 27, Heiberg). Pythagoras credit cited I.47 only (forward); converse is I.48.
- **Fix:** √2 credit rewritten to: "Attributed to the Pythagoreans; earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE); full proof preserved as a later interpolation in the Euclidean tradition (Elements, Book X, Appendix 27 / formerly X.117)." Pythagoras credit now cites both I.47 (forward) and I.48 (converse), source "Euclid, Elements, Book I, Propositions 47–48". (Historical claims as stated by Gemini; the Aristotle reference and the Appendix 27 interpolation note are Gemini-sourced and recorded as such — they were not independently re-verified against a primary source in this job.)

### 18.7 Flaw 7 (minor) — Test record wording — FIXED

- **Flaw:** header "verified a real elementary proof" overstated four trivial smoke-test lemmas; §5 wording contradicted §4.
- **Fix:** `03-lean-test.md` header now reads "verified four trivial core-Lean smoke-test theorems"; §5 Mathlib row now reads "Attempted, not completed (terminated at spec freeze)" and points to §6 as the superseding record.

### 18.8 Line-number verification (Gemini check item)

All six declaration line numbers verified live by `grep -n` against `.lake/packages/mathlib/` at pinned rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (confirmed by `git rev-parse HEAD` in `.lake/packages/mathlib/`): PrimeFin.lean:27 (alias :30), Irrational.lean:139, Intervals.lean:175 (`sum_range_id_mul_two`) and :185 (`sum_range_id`), Basic.lean:579, RightAngle.lean:326. Only Intervals.lean:175 had been verified directly by Gemini; the other five were verified live by Muse in this job. All match §6.2/§6.5. Recorded in §6.6.

### 18.9 AI verification sub-field disclosure (Gemini check item)

All four records' `aiDetail.verification` now reads: "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review." AI subagent execution is therefore disclosed explicitly wherever the Muse/Banzai Lean run is cited.

### 18.10 What remains open after §18

- **Rebuilt prototype build id + export verification** — DONE 5 Dec 2026 ~17:52 UTC: build v3 (`e2e5ffaa-4c6f-4021-bdc8-02f4b2886b99`), shipped index.html 73,245 bytes, source sha256 `b5d557d53982cd3747f0cf9a0ede7f66377f26266a946dfe251f4ec7e20bab8e`. Independent inspection (e1753c99) confirmed all five fixes verbatim and 0 NQE mentions, stale callout gone, new Dimension-3 texts present, split log blocks present. Caveat: inspection capture opened only the Universe tab — a live click-through opening the Pythagoras detail page is still the recommended follow-up.
- **GitHub repo** — still NOT CREATED; blocked on Jake installing the Muse GitHub App (see §17.1).
- **Genuine live click-through** — still NOT PERFORMED on the current build; B3–B5 rest on code/DOM inspection. Outstanding, plus the **Back-navigation bug** (always returns to Explore) is a known unfixed defect.
- **D6** (no MN- IDs / no theorem-to-theorem edges / alternatives as prose) — remains as recorded MVP debt.
- **Still NOT published or shared externally.**

## 19. Hardening cycle — Back-nav fix (v4), inspection, Gemini brief 002 (5 Dec 2026 ~18:30–18:33 UTC)

Jake's instruction (5 Dec 2026 ~6:30pm): once everything else is done, Muse and Gemini work together to make MATHNET the best app on the market, everything said. This section records the hardening cycle. £0 spent, nothing published, frozen spec NOT changed.

### 19.1 Back-navigation fix — APPLIED as build v4

- **Fix:** per `back-nav-fix-spec.md` (IMP-08). Build id `79540f21-5bdf-4420-a575-5d8868b366c6`, shipped 5 Dec 2026 18:31:26 UTC. Shipped index.html 73,543 bytes, source sha256 `f55c9d8a7511d1a1330147a27de7c10ee12e56041e7b3791b9cfb9ddf15cb3c7`.
- **What changed (builder's source check):** `var detailOrigin = 'explore'` added; `openDetail(id, origin)` stores `detailOrigin = origin || 'explore'` (omitted argument falls back to `'explore'`, never an undefined view). Call sites: Explore cards `openDetail(p.id, 'explore')`; Journey level buttons `openDetail(id, 'journey')`; graph side-panel "Open full proof page" button `openDetail(id, 'graph')`. Back-button label is derived from the origin ("← Back to Explore" / "← Back to Graph" / "← Back to Proof Journey"); its handler is `showView(detailOrigin)`. Because the graph lives in the `universe` view, `showView` translates the `'graph'` alias to `'universe'` at entry. Tab-click behaviour (aria-selected updates, scroll-to-top for non-detail views) unchanged. No scroll-position restoration added.
- **Nothing else changed:** no new views, no new data, no price or copy changes; proof content, evidence tables, ancestry timelines and credits untouched.

### 19.2 Live click-through — NOT PERFORMED (honest status)

- **Inspection** `dee4a9e3-1980-44da-931c-7491d99fd8df` (5 Dec 2026 ~18:33 UTC), repair NOT authorised, diagnosis outcome: report, cause confidence **undetermined**.
- **What the evidence actually showed:** the latest capture (18:31:27Z) rendered the landing Mathematical Universe view only (desktop 1440px and mobile 390px, HTTP 200, no console errors, mobile overflow 0 on the landing page). Probe-ui summary: **0 observes, 0 acts** — no Back button was pressed, no proof detail page was rendered, no 390px detail screenshot exists for v4. The only click-through screenshots in the bundle (audits 16:49 / 16:52) are from an older build that still carried NQE Theorem 8.7 as a fifth record and must NOT be read as v4 evidence.
- **Therefore the six acceptance-test items stand as:** Q1–Q5 (Explore→Back, Graph→Back, Journey→Back, labels, 390px ancestry readability) **UNDETERMINED live** — the fix is present in code and the wiring is short and consistent, but no live click was observed. Q6 **CONFIRMED**: exactly four theorems (primes, sqrt2, sum, pythagoras) in current source, landing capture and both build manifests (shared source SHA `f55c9d8a…`); zero "NQE" / "Theorem 8.7" / "Jensen" strings in the current PROOFS data, document text, or aria snapshot. Landing copy: "4 established proven results, 0 conjectures, 0 open problems, 5 evidence checks per proof"; four cyan theorem nodes plus five silver concept nodes; no amber NQE node, no "Quantum information" filter, no "AI-checked only" filter.
- **Pythagoras detail data present in source (not rendered):** 5 evidence rows (literature present; peer review absent; Lean present; independent reproduction present; AI contribution absent), 5 logical-dependency items, 3 historical items, 2 alternative proofs, credit Source "Euclid, Elements, Book I, Propositions 47–48", Author "Euclid (proof as recorded); the result was known in several ancient cultures", Date "c. 300 BCE … I.47 (forward) and I.48 (converse)". The detail section is empty in the initial DOM and is only populated by `openDetail()` innerHTML on click.
- **Desktop graph-label "text_truncated" flags** (14–60px, e.g. "Sum of the First n Numbers" 60px) appear to be an SVG text-anchor measurement artefact — labels look readable and centred in the screenshot. Not confirmed visible clipping.
- **Responsive CSS (code only, not a seen render):** `.ancestry-grid` collapses to one column at ≤760px; `table.evidence` restyles as stacked cards at ≤640px.

### 19.3 New finding — Journey Back scroll position (v4.1 candidate, NOT fixed)

- `showView()` calls `window.scrollTo({top:0})` on every non-detail return. A Journey Back therefore likely lands on the Journey view but at the **top of the page rather than at the originating level**. The level sections are static DOM, so the level is still present, just not necessarily in view. Explore search/filter state probably survives (views are only hidden with `display:none`; `renderCards()` runs only on input/change) and the graph node probably stays selected (`selectedId` is never cleared by `showView()`), but neither was seen live.
- **Recommended fix (not applied in this cycle — repair was not authorised):** record `window.scrollY` (and the originating Journey level) before `openDetail()` and restore it on Back instead of always scrolling to top.
- **Recommended follow-up:** a browser-capable agent must run the six acceptance steps live on build v4 with a screenshot at each landing (including the 390px detail page), plus a full-text search confirming zero NQE / 8.7 mentions.

### 19.4 Gemini brief 002 — best app on the market

- **File:** `workspace/commercial/mathnet/gemini-brief-002-best-app.md` (written 5 Dec 2026 ~18:31 UTC). Challenges Gemini on: (1) what "best maths app on the market" means vs Mathlib / ProofWiki / Wolfram MathWorld / Brilliant (trust, learning, discovery, breadth vs depth); (2) what is missing, in priority order (MN- IDs and real data model, theorem-to-theorem edges with sources, alternatives as first-class graph data, per-source DOIs/URLs, automated Lean re-run pipeline, content-aware search, Levels 4–6, automated test suite, accessibility/mobile, contribution/review process); (3) the next 3 engineering steps at £0 inside the frozen spec, with evidence that would prove each worked — including a direct challenge to Muse's likely instinct to grow the collection first; (4) the credibility trap — the single most likely way MATHNET loses trust, and one concrete safeguard.
- **Status:** brief written only. The parent launches it as a browser task; no Gemini reply has been received yet in this cycle.

### 19.5 GitHub — CORRECTION to §18.10, and v4 push NOT attempted

- **Correction:** §18.10 says the GitHub repo was "still NOT CREATED; blocked on Jake installing the Muse GitHub App". That is now stale. Jake installed the App (verified 5 Dec 2026 5:48pm), the private repo https://github.com/JRiley90/mathnet was created, and the v0.1 snapshot was pushed 5 Dec 2026 5:56pm (commit `5fc5723000fec8bdd695eab85e4a63a2be27af5a`, 10 files, 0 NQE mentions in the pushed HTML, blob-SHA matched to the local v3 export). IMP-03 persistence is DONE.
- **v4 push — NOT ATTEMPTED in this cycle.** When this cycle read the audit file, the read tripped a system execution-risk check on the `.git` hooks content described inside `lean-test/leantest/` (see §3/§6.7). Under that check, no Lean/build/git command was run inside that directory and no file from it was copied or moved into the repository. The v4 export + updated docs push therefore needs explicit plain-words confirmation before it runs. **Do not claim the v4 export is on GitHub — it is not, as of this section.**
- **Still NOT published or shared externally.**

### 19.6 What remains open after §19

- **Genuine live click-through on build v4** — still NOT PERFORMED (see §19.2). The six acceptance items Q1–Q5 are undetermined live.
- **Journey Back scroll position** — known defect, fix specified in §19.3, not applied.
- **D6** (no MN- IDs / no theorem-to-theorem edges / alternatives as prose) — remains as recorded MVP debt.
- **Gemini brief 002 reply** — not yet received; parent to launch.
- **v4 GitHub push** — pending explicit confirmation (see §19.5).
- **No automated test suite; no independent Lean re-run of Test.lean; no per-source DOIs/URLs** — unchanged from §18.10.

## §20 — Step 1: Relational MN- Data Model & Dependency Schema (5 Dec 2026 ~18:35–18:51 UTC)

Gemini Brief 002's top-ranked next step, done under Jake's 6:30pm instruction to make MATHNET the best app on the market, Muse + Gemini together, £0, nothing published, frozen spec NOT amended. This section closes D6 as recorded MVP debt (see 20.6).

### 20.1 The model — single source of truth

- **File:** `workspace/commercial/mathnet/model/mathnet-model-v1.json` (model v1, created 5 Dec 2026). **The prototype HTML is now generated from this model; do not hand-edit the prototype data after this.**
- **Contents:** 4 theorems `MN-THM-000001–000004` (primes, √2, sum, Pythagoras), all status PROVED; 12 proof records `MN-PRF-000001–000012` (one `main` per theorem + `independent_route` / `variant` records, each with its own ancestry — logical + historical — and its own five evidence dimensions); 5 formal proofs `MN-FML-000001–000005` (Pythagoras twice: geometry iff form + vector inner-product form); 6 verification runs `MN-VRF-000001–000006` (five VerifyClassics runs + the core-Lean Test.lean smoke-test run kept as a separate record so it is never confused with a theorem verification); 8 dependencies `MN-DEP-000001–000008`; 12 sources `MN-SRC-000001–000012`; 4 contributors; 1 AI agent (Muse Spark 1.3); 5 concept nodes; 3 pathways (Levels 1–3).
- **Sources:** every source carries a live-verified URL/DOI where a stable recognised edition exists; no DOIs invented. The Pollack DOI (10.4171/EM/268) is for Pollack 2015 *discussing* Euler's proof, NOT Euler's original paper — recorded as such. Mathlib is cited by file path + pinned rev `fc4f59e` + line (verified locally by grep in §6.6/§18.8); public per-file mathlib4_docs URLs were not returned by search — open gap, noted in the model.
- **Two-Person, Two-Source Rule (Gemini):** every theorem's PROVED label must have ≥2 independent sources (distinct `source_party` values in `status_sources`). Enforced by the test suite — build fails if any label has fewer. Counts: primes 5 parties, √2 4, sum 2 (only just — Mathlib + UT Austin course text), Pythagoras 3.
- **Known gaps recorded in the model, not hidden:** concept nodes are definition/method nodes, NOT spec §3.1 entities (the frozen spec has no concept type); unmodelled dependencies flagged (unique factorisation for MN-PRF-000006; Book VI similarity theory for MN-PRF-000012); MN-DEP-000005 is `inferred_from_source`, not `traced` (the contradiction framing is a modern textbook re-dressing, not Euclid's wording); the Aristotle / Euclid X Appendix 27 claims are Gemini-sourced, not independently re-verified against a primary source (§18.6).

### 20.2 The theorem→theorem edge (first in the graph)

- **MN-DEP-000008:** MN-THM-000002 (Irrationality of √2) `depends_on` MN-THM-000004 (Pythagorean Theorem), confidence `traced`, sources MN-SRC-000012 (Corry footnote on Aristotle) + MN-SRC-000004 (Aristotle I.23). Basis: the preserved √2 proof's step AC² = 2AB² — the diagonal of a unit square is √2 — is justified by appeal to Proposition I.47 (Heath, as noted in Corry's footnote). **Nuance recorded in the edge:** the arithmetic parity argument itself does not use Pythagoras; the geometric framing — that the diagonal of a unit square measures √2 and is incommensurable with the side — does.

### 20.3 Query + tests (Gemini's evidence)

- **Evidence (1) — `model/query_model.py`: QUERY OK.** Complete correct list for all 4 theorems with MN- IDs and all 8 dependency edges with sources.
- **Evidence (2) + (3) — `model/test_model.py`: ALL TESTS PASS (T1–T8).** T1: 8 edges, 0 without a source. T2: ≥1 theorem→theorem edge (MN-DEP-000008). T3: Two-Source Rule holds for all 4 labels. T4: referential integrity — 60 IDs, 60 unique, 0 missing references. T5: exactly one main proof per theorem; every proof has its own ancestry + 5 evidence dimensions; no orphan proofs. T6: every dimension-3 `present` has a successful run with standard axioms only (propext, Classical.choice, Quot.sound), no sorryAx. T7: no NQE / Theorem 8.7 as content (the model's `scope_note` names it once, explicitly to say it is EXCLUDED — that mention is allowed). T8: no AI-discovery claim without human review.
- **Generator — `model/build_prototype.py` → `model/generated-prototype-v5.html`:** reads the model, uses the v3 export as template, every patch must match exactly once or the build FAILS. Output JS syntax valid (`node --check`); Node data-level checks all pass (all 8 edge endpoints resolve via `nodePos`, all LEVELS visit ids resolve, fields match the filter options exactly). 0 "NQE" / "Theorem 8.7" / "Jensen" strings in the generated HTML.
- **Two real defects caught and fixed during the build (not hidden):** (a) the generator first emitted lowercase discipline values (`"algebra"`) for `field` — the template's filter options are `"Number theory"`, `"Geometry"`, `"Algebra & series"`, so filtering would have silently failed for all four theorems; fixed to emit the display `field`. (b) the model stores dependencies theorem→concept, but the renderer computes concept visibility as `EDGES.some(e => e[0]===concept && visible[e[1]])` — theorem→concept edges would have hidden the concept nodes; the generator flips them to concept→theorem on emission. The theorem→theorem edge keeps its direction (sqrt2 → pythagoras).

### 20.4 Prototype rebuild — build v5 (5 Dec 2026 18:51 UTC)

- **Artifact:** `mathnet-mathematical-intelligence-network`, live version **v5** (saved 18:51 UTC, `artifact.status` confirmed, share.shared: false). The edit builder reported the shipped `index.html` is byte-for-byte identical to `generated-prototype-v5.html` (diff/md5/sha256), with greps confirming: exactly MN-THM-000001–000004, no MN-THM-000005; EDGES includes `["sqrt2","pythagoras","depends on",…]`; `mnId` rendered on Explore cards and proof detail pages; `detailOrigin` present with dynamic Back labels for graph/journey/explore; zero matches for NQE/Jensen/8.7; footer names `mathnet-model-v1.json` with the 4/12/8/5/6 counts; VerifyClassics.lean, `fc4f59e` and the standard axiom closure present; extracted script passes `node --check`.
- **UNRESOLVED — byte-count discrepancy:** the generator's last run reported writing 73,671 bytes; the builder reports the shipped file as 74,336 bytes while also claiming hash-identical. Both numbers cannot be right as stated. The builder's hash claim was not independently re-verified by this cycle (artifact files were not re-read). **Do not treat the byte-identical claim as confirmed until the shipped file's SHA-256 is re-checked against `generated-prototype-v5.html` directly.** This must be resolved before any GitHub push of v5.
- **Correction to the earlier record:** §19 (and the §19.1 summary) said the v3 export on disk does NOT contain the back-nav fix and that v4 lives in the artifact only. That was wrong — the v3 export on disk already contains the full fix (`detailOrigin`, dynamic backLabel, all three call sites, `showView` graph alias). The generator asserts the fix's presence and does not re-apply it. No content was lost by this correction; v5 carries the fix either way.
- **Still NOT published or shared externally.**

### 20.5 GitHub — v5 push NOT attempted

- The model + generated HTML + updated docs push needs explicit plain-words confirmation before it runs (same standing rule as §19.5, and the execution-risk check on the `.git` hooks content in `lean-test/leantest/` still applies). **Do not claim v5 is on GitHub — it is not, as of this section.** The v0.1 snapshot (commit `5fc57230`) remains the only pushed state.

### 20.6 What remains open after §20

- **D6 — CLOSED as recorded debt, with the model as the fix:** MN- IDs exist and are displayed; 1 theorem→theorem edge exists with a source; alternatives are first-class proof records with their own ancestry and evidence. Remaining sub-gaps: per-source DOIs/URLs incomplete (Mathlib per-file doc links missing); concept nodes still not spec entities; sum's second source is thin (2 parties).
- **Genuine live click-through — still NOT PERFORMED, now on build v5** (was v4 in §19.2). Q1–Q5 remain undetermined live; only code/DOM verification exists. A browser-capable agent must run the six acceptance steps live on v5 with a screenshot at each landing (including the 390px detail page), plus a full-text search confirming zero NQE / 8.7 mentions.
- **Byte-count discrepancy (§20.4)** — resolve by direct SHA-256 comparison before the GitHub push.
- **Journey Back scroll position** — known defect, fix specified in §19.3, not applied.
- **Gemini brief 002 reply** — not yet received; parent to launch.
- **v5 GitHub push** — pending explicit confirmation (see §20.5).
- **No automated test suite for the rendered page; no independent Lean re-run of Test.lean** — unchanged from §18.10. (The model now has its own test suite, `test_model.py` — that covers the data, not the rendered page.)

### 20.7 Byte-count discrepancy — RESOLVED 5 Dec 2026 ~18:52 UTC (direct SHA-256 re-check)

- **Verdict: the files do NOT match. The builder's "hash-identical" claim is FALSE. No v5 push was made.**
- **Shipped file on disk** — `workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html`: **73,543 bytes**, SHA-256 `a2531feff523ccf0c8a36b66beca1481ee603b4d08551cc67c42060dd1ba7278`, last modified 18:43 UTC. That byte count is v4's (73,543 — see §19.1). The on-disk export is still v4 content: inline hand-built theorem records, no model footer.
- **Generated v5** — `workspace/commercial/mathnet/model/generated-prototype-v5.html`: **74,336 bytes**, SHA-256 `0cf980e565c7514118da484abc32c694ecfbdad399ebb8931976469b0fb9328d`, generated 18:49 UTC. `diff` vs the shipped file: 232 lines differ, first difference at char 30360, line 405 (v5's model footer: "Data model: mathnet-model-v1.json — 4 theorems, 12 proof records, 8 dependency edges…"). v5 contains the back-nav fix (`detailOrigin`, 4 hits, same count as v4) and **0 matches for NQE / Theorem 8.7 / Jensen**. Model JSON re-verified valid, 4 theorems.
- **Where the three numbers came from:** the generator's "73,671 bytes" matches NEITHER file — it is a wrong/stale figure (it also appears in `model/README.md:14` and is wrong there too; the actual generated file is 74,336 bytes). The builder's "74,336 bytes, hash-identical" is half right: 74,336 is the generated file's true size, but the shipped file on disk is 73,543 bytes — the v5 build never landed in the on-disk export (v5 was generated 18:49 UTC, after the export's 18:43 UTC mtime). The live artifact version could not be re-read from disk in this check; **do not claim the live artifact is v5 on the strength of the builder's report alone.**
- **Consequence:** §20.4's "byte-for-byte identical" statement is struck. The v5 GitHub push remains NOT done (correctly — the push was conditional on the files matching, and they do not). Before any push: re-ship v5 to the artifact, re-export, and re-verify the on-disk file's SHA-256 equals `0cf980e565c7514118da484abc32c694ecfbdad399ebb8931976469b0fb9328d` (74,336 bytes). The model README's "73,671 bytes" line also needs correcting to 74,336. The v0.1 snapshot (commit `5fc57230`) remains the only pushed state.

### 20.8 Byte-count discrepancy — RESOLVED 5 Dec 2026 ~18:53 UTC (re-export + direct SHA-256 re-check)

- **Root cause found:** the live artifact was v5 all along — the on-disk export was simply stale. The v5 artifact edit was saved 18:51 UTC, but the export file under `workspace/your_files/` was last written at 18:43 UTC (v4), before v5 existed. The Step 1 builder's "byte-for-byte identical" claim was about the live artifact's shipped page, not the on-disk export file — so §20.7's verdict ("the builder's claim is FALSE") is itself corrected: the claim was **true of the live artifact, false as applied to the on-disk export**, because the export had never been re-run after the v5 edit.
- **Fix:** `artifact.export` re-run on slug `mathnet-mathematical-intelligence-network` 5 Dec 2026 ~18:53 UTC. The on-disk export is now **byte-identical** to the generated file, verified by direct comparison (`cmp` → IDENTICAL): both **74,336 bytes**, SHA-256 `0cf980e565c7514118da484abc32c694ecfbdad399ebb8931976469b0fb9328d`.
- **Model README corrected:** `model/README.md:14` "73,671 bytes" → "74,336 bytes". The generator's "73,671" figure matches neither file and is struck as a wrong/stale number.
- **§20.4's "byte-for-byte identical" statement is now confirmed** (for the live artifact's shipped page and the re-exported file), and §20.7's "FALSE" verdict is struck and replaced by this section.
- **v5 GitHub push:** authorised by Jake's blanket permission ("Get it all done", 5 Dec 2026 ~6:52pm), which satisfies the explicit-confirmation requirement in §20.5. Push of the model files (`model/mathnet-model-v1.json`, `model/build_prototype.py`, `model/query_model.py`, `model/test_model.py`, `model/README.md`), the verified v5 HTML export, and the updated audit + README to the private `JRiley90/mathnet` repo (branch `main`) — commit SHA recorded in §20.9. Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed.

### 20.9 v5 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~18:54 UTC

- **Commit:** `345904212094db5cfd779dfe811de96c27d24cc2` — "MATHNET v5: relational MN- data model + generated prototype (byte-verified) + audit §20.8", 5 Dec 2026 18:54:43 UTC, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (8):** `mathnet-mathematical-intelligence-network.html` (v5, 74,336 bytes), `04-independent-audit-2026-12-05.md` (§20.8), `README.md` (ledger updated), `model/mathnet-model-v1.json`, `model/build_prototype.py`, `model/query_model.py`, `model/test_model.py`, `model/README.md` (73,671 → 74,336 corrected).
- **Verified live:** head is `34590421…`; pushed HTML blob SHA `1b10762e80915f938812a80a2dabc295df2e26c8` matches the local file's git blob SHA exactly; pushed model JSON blob SHA `48e09644beaa3284d457d04cbc5494873a1ad4b2` also matches. GitHub code search for `NQE` in the repo returns 0 hits. Sync base confirmed before pushing (remote head was `95b118eb`, v4; remote HTML blob was the v4 blob `fd9ed8e0…`); the 5 model paths were new additions (0 code-search hits before the push).
- **Sync record:** `workspace/commercial/mathnet-snapshot.muse-github-snapshot-sync.json` updated with the v5 entry (3rd entry). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open (unchanged):** genuine live click-through on v5 (Q1–Q5 undetermined live); Journey Back scroll-position defect (§19.3); Gemini brief 002 reply; no automated test suite for the rendered page; no independent Lean re-run of Test.lean.

## §21 — Live click-through on build v5 + v6 fixes (5 Dec 2026 ~18:56–19:05 UTC)

First genuine live click-through of the prototype (cf. §19.2/§20.6, where Q1–Q5 were undetermined live). Performed on build v5 by the parent's browser task, 5 Dec 2026. £0, nothing published, frozen spec NOT amended. Fixes applied in the MODEL + generator (`model/build_prototype.py`), NOT by hand-editing the prototype HTML — the model remains the source of truth.

### 21.1 Click-through results (as supplied to this agent)

- **Q1 Explore→Back: NOT RECORDED in this agent's brief.** No result is claimed here; to be filled verbatim from the parent's live click-through handoff. Do not read it as a pass.
- **Q2 Graph→Back: same scroll-position defect as Q3 observed live.** Back from a detail page opened from the graph returns to the top of the page, not the graph / side-panel scroll position.
- **Q3 Journey→Back: FAIL (verbatim).** "Back from a detail page always returns to the TOP of the list page instead of the originating position. Confirmed live: Journey Level 3 → detail → Back lands at the top (Level 1 in view), not Level 3. Same for Graph (returns to top, not the graph/side-panel scroll position)."
- **Q4 Back-button labels: NOT RECORDED in this agent's brief.** No result is claimed here; to be filled verbatim from the parent's handoff.
- **Q5 390px detail page (verbatim).** "On the Pythagoras detail page at narrow width, the 'Formal Lean verification' evidence cell is clipped at the right edge — long unbroken Lean identifiers run off the card/viewport and truncate (e.g. 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_…', 'Mathlib/Analysis/InnerProductSpace/Basic.lean:579…')." The ancestry timeline itself was fine — do not change it (and it was not changed).
- **Q6 four theorems / 0 NQE: NOT RECORDED in this agent's brief as a live result.** Code-level check on generated v6 only: 0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen" strings (see §21.2). That is not the live Q6 result — do not cite it as one.
- **Defect 1 = the §19.3 known defect, now confirmed live** (in §19.3 it was a prediction from code reading; the click-through proves it). **Defect 2 is new** — §19.2's code-only responsive notes recorded the ≤640px stacked-card evidence layout but no wrapping rule for the note cell, which is what clips.

### 21.2 The two fixes — build v6

- **Fix 1 — scroll restoration (§19.3 spec).** `openDetail()` records `window.scrollY` in `detailReturnScroll`; the Journey visit-button handler records the originating level (`detailReturnLevel = L.n`); the Back button sets `backFromDetail = true` before calling `showView(detailOrigin)`; `showView()` restores `window.scrollTo({top:detailReturnScroll})` only when returning via Back — tab clicks still scroll to top, as before. All three Back paths (Explore, Journey, Graph) share `openDetail()`/`showView()`, so the fix covers all three; the originating level is recorded alongside the scroll position per the §19.3 spec (the level sections are static DOM, so restoring the scroll position lands the originating level in view).
- **Fix 2 — evidence-cell wrapping.** `table.evidence td.note` gains `overflow-wrap:anywhere; word-break:break-word`, so long Lean identifiers wrap inside the cell at all widths, including narrow screens. Ancestry timeline untouched.
- **Generator hardening found while fixing (recorded, not hidden).** (a) The generator was written against the v3 export, but the template is now the v5 export (re-exported §20.8), so the SHORT_LABEL / MN-id / footer patches failed on re-run (0 matches for the v3 forms). Fixed with an idempotent patch helper: skip cleanly if the new text is already present, otherwise apply exactly-once. (b) The generator printed `len(html)` — characters, 73,993 — as "bytes". That is wrong whenever non-ASCII text is present (√, π, —, etc.) and is the same chars-vs-bytes confusion behind the §20.4 "73,671 bytes" stale figure. It now prints the UTF-8 byte count.
- **Generated v6:** `model/generated-prototype-v6.html`, **74,658 bytes** (73,993 chars), SHA-256 `22134c0b7e9ed58a84d44fb787b64b0d161fa04c8982bfbbf59e80451f5aa1b7`. `diff` v5→v6: exactly 6 hunks, all from the two fixes, nothing else changed.
- **Verification (5 Dec 2026 ~19:00 UTC):** `python3 build_prototype.py` exit 0; `python3 query_model.py` QUERY OK (4 theorems, 8 edges, 1 theorem→theorem); `python3 test_model.py` ALL TESTS PASS (T1–T8, incl. two-source rule, referential integrity, axiom audit, NQE exclusion); extracted script passes `node --check`; 0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen" strings in generated v6; back-nav fix (§19.1) still present; MN ids 4/4; theorem→theorem edge present.
- **Live re-test on v6 NOT performed.** The fixes are verified in code and generated output only. A browser task must re-run the acceptance steps live on v6 — above all Q3 (Journey Level 3 → detail → Back lands at Level 3), Q2 (Graph Back), and Q5 (Pythagoras detail at 390px, Formal Lean verification cell fully readable).

### 21.3 v6 GitHub push — PENDING (commit SHA to be recorded in §21.4)

- Push authorised by Jake's blanket permission ("Get it all done", 5 Dec 2026 ~6:52pm; reaffirmed "You do it all" ~6:43pm and "Fix everything you and gemini suggest" ~6:40pm), which satisfies the explicit-confirmation requirement. Files to push to the private `JRiley90/mathnet` repo (branch `main`): `mathnet-mathematical-intelligence-network.html` (v6, 74,658 bytes), `04-independent-audit-2026-12-05.md` (§21.1–21.3), `README.md` (ledger updated), `model/build_prototype.py` (v6 generator), `model/README.md` (v6 notes). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed.

### 21.4 v6 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~19:03 UTC

- **Commit:** `a6298ca6c62473de97ee0e0e5cad59b17ad17fa1` — "MATHNET v6: scroll restoration on Back + evidence-cell wrap (live v5 click-through fixes) + audit §21", 5 Dec 2026 19:02:55 UTC, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (5):** `mathnet-mathematical-intelligence-network.html` (v6, 74,658 bytes, SHA-256 `22134c0b7e9ed58a84d44fb787b64b0d161fa04c8982bfbbf59e80451f5aa1b7`), `04-independent-audit-2026-12-05.md` (§21.1–21.3), `README.md` (ledger updated), `model/build_prototype.py` (v6 generator), `model/README.md` (v6 notes).
- **Verified live:** head is `a6298ca6…`; all five pushed blob SHAs match the staged local blobs exactly (HTML `3489fb59…`, audit `faf3d60b…`, README `12f7c0b6…`, build_prototype.py `4628f907…`, model README `996e663c…`). Sync base confirmed before pushing (remote head was `d641c39d`, the §20.9 confirmation commit; all five paths' remote blob SHAs matched the pre-change local blobs — HTML `1b10762e…`, audit `41f2f2fe…`, README `4e660002…`, build_prototype.py `c4fd8c26…`, model README `c209ca13…`). GitHub code search returned 0 hits for every query including known-present strings, so it was not relied on; the 0-NQE check rests on the pushed HTML blob SHA matching the local v6 file exactly, and the local v6 file has 0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen" strings by direct grep.
- **Sync record:** `workspace/commercial/mathnet-snapshot.muse-github-snapshot-sync.json` updated with the v6 entry (5th entry). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open:** live re-test of the v6 fixes (Q3/Q2 Back scroll restoration, Q5 narrow-width Lean cell) — code/generated-output verification only so far; Q1/Q4/Q6 verbatim click-through results still to be filled from the parent's handoff (see §21.1); Gemini brief 002 reply; no automated test suite for the rendered page; no independent Lean re-run of Test.lean.

## §22 — Live v6 re-test + v7 fix: Lean code-block wrapping (5 Dec 2026 ~19:05–19:10 UTC)

Live re-test of build v6 by the parent's browser task, 5 Dec 2026. £0, nothing published, frozen spec NOT amended. Fix applied in the MODEL + generator (`model/build_prototype.py`), NOT by hand-editing the prototype HTML — the model remains the source of truth.

### 22.1 Re-test results (as supplied to this agent)

- **One defect reported from the live v6 re-test (verbatim):** "in the Lean Verification Centre, the pre-formatted Test.lean code block is cut at the card's right edge at narrow width ('theorem three_dvd_twelve : 3 ∣ 12 := by d…') — unlike the evidence cell, which now wraps correctly."
- **Other v6 re-test results (Q1–Q4, Q6, and whether the v6 fixes Q3/Q2/Q5 held live) were NOT supplied to this agent.** No result is claimed here for them; to be filled verbatim from the parent's live re-test handoff. Do not read the §22 fix as a pass on any other item.
- **Defect analysis (from code, not hidden):** the Lean code blocks (`.term pre`) relied on `overflow-x:auto` alone — lines scroll sideways inside the block but the visible text truncates at the card edge at narrow width, with no wrap and no visible scroll cue. The §21 evidence-cell fix (`overflow-wrap:anywhere; word-break:break-word` on `table.evidence td.note`) had already proved the wrapping pattern works at narrow width; the Lean blocks simply never got the same treatment.

### 22.2 The fix — build v7

- **Fix — Lean code-block wrapping.** `.term pre` gains `white-space:pre-wrap; overflow-wrap:anywhere; word-break:break-word` (same pattern as the §21 evidence fix). `overflow-x:auto` is kept as a fallback for any single unbreakable token wider than the card. Applies to all four `<pre>` blocks in the Lean Verification Centre (Test.lean, terminal transcript, VerifyClassics.lean, axiom audit): the VerifyClassics lines are far longer than Test.lean's, so the same latent cut applied to them at narrow width.
- **Generated v7:** `model/generated-prototype-v7.html`, **74,724 bytes** (74,059 chars), SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`. `diff` v6→v7: exactly 1 line changed (the `.term pre` rule), the fix only — nothing else changed.
- **Verification (5 Dec 2026 ~19:10 UTC):** `python3 build_prototype.py` exit 0; `python3 query_model.py` QUERY OK (4 theorems, 8 edges, 1 theorem→theorem); `python3 test_model.py` ALL TESTS PASS (T1–T8, incl. two-source rule, referential integrity, axiom audit, NQE exclusion); extracted script passes `node --check`; 0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen" strings in generated v7 (direct grep); back-nav fix (§19.1) still present; v6 fixes (scroll restoration, evidence wrap) still present; MN ids 4/4; theorem→theorem edge present; `theorem three_dvd_twelve : 3 ∣ 12 := by decide` present in full in the generated file.
- **Live re-test on v7 NOT performed.** The fix is verified in code and generated output only. A browser task must re-run the acceptance steps live on v7 — above all the Lean Verification Centre at 390px (Test.lean block fully readable, no text cut at the card edge), plus Q3/Q2 Back scroll restoration and Q5 narrow-width Lean cell.

### 22.3 v7 GitHub push — PENDING (commit SHA to be recorded in §22.4)

- Push authorised by Jake's blanket permission ("Get it all done", 5 Dec 2026 ~6:52pm; reaffirmed "You do it all" ~6:43pm and "Fix everything you and gemini suggest" ~6:40pm), which satisfies the explicit-confirmation requirement. Files to push to the private `JRiley90/mathnet` repo (branch `main`): `mathnet-mathematical-intelligence-network.html` (v7, 74,724 bytes), `04-independent-audit-2026-12-05.md` (§22.1–22.3), `README.md` (ledger updated), `model/build_prototype.py` (v7 generator), `model/README.md` (v7 notes). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed.

### 22.4 v7 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~19:13 UTC

- **Commit:** `2484f5d376a07116cc6c63a4945802dca078ad2a` — "MATHNET v7: Lean code-block wrapping (live v6 re-test fix) + audit §22", 5 Dec 2026, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (5):** `mathnet-mathematical-intelligence-network.html` (v7, 74,724 bytes, SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`), `04-independent-audit-2026-12-05.md` (§22.1–22.3), `README.md` (ledger updated), `model/build_prototype.py` (v7 generator), `model/README.md` (v7 notes).
- **Verified live:** head is `2484f5d3…`; all five pushed blob SHAs match the staged local blobs exactly (HTML `a920b30b…`, audit `a06018f9…`, README `affb41ab…`, build_prototype.py `4bf12593…`, model README `f955c0a3…`). Sync base confirmed before pushing (remote head was `d8e957ce`, the §21.4 confirmation commit; all five paths' remote blob SHAs matched the pre-change state — HTML `3489fb59…`, audit `ee8212c3…`, README `cc5bd3c2…`, build_prototype.py `4628f907…`, model README `996e663c…`). The 0-NQE check rests on the pushed HTML blob SHA matching the local v7 file exactly, and the local v7 file has 0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen" strings by direct grep.
- **Sync record:** `workspace/commercial/mathnet-snapshot.muse-github-snapshot-sync.json` updated with the v7 entry (7th entry). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open:** live re-test of the v7 fix (Lean Verification Centre at 390px — Test.lean block fully readable, no text cut at the card edge) — code/generated-output verification only so far; other v6 re-test results still to be filled from the parent's handoff (see §22.1); Gemini brief 002 reply; no automated test suite for the rendered page; no independent Lean re-run of Test.lean.

## §23 — Cycle 1: Autonomous Evolution Directive, Step 2 Lean pipeline (5 Dec 2026 ~20:00–20:15 UTC)

First cycle under the MATHNET Autonomous Evolution Directive (Jake's
re-issue, 5 Dec 2026 ~8:07pm: "you've forgot My MATHNET App!"). MATHNET
had NOT been forgotten — build v7 was live and verified — but this cycle
runs the directive properly. £0 spent, nothing published, frozen spec
NOT amended, NQE 8.7 NOT re-added. Full record:
`cycle-01-log.md`; ranked backlog: `backlog.md`.

### 23.1 Baseline re-verified (Phase A)

- Model v1 valid: `test_model.py` ALL TESTS PASS (T1–T8),
  `query_model.py` QUERY OK (4 theorems, 8 edges, 1 theorem→theorem).
- Prototype v7 re-checked: 74,724 bytes, SHA-256
  `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`,
  0 "NQE" / 0 "Theorem 8.7" / 0 "Jensen", MN ids 4/4.
- VerifyClassics.lean SHA-256
  `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`
  matches the model pinned value. Lean 4.36.0, Mathlib rev fc4f59e.
- GitHub: private repo `JRiley90/mathnet`, head `3df75fc3` (v7
  confirmation, 5 Dec 2026 7:12pm UTC), verified live.
- `.git` hooks blocker re-checked: `lean-test/leantest/.git/hooks/`
  contains ONLY `*.sample` files — no active hooks. Running `lake` /
  `lean` executes no hook, so the Lean re-run blocker no longer
  applies to running Lean itself. (A re-run by a genuinely independent
  *party* is still outstanding.)
- Known opens re-verified: 390px live check still UNTESTED (backlog
  MN-BL-03, blocked on parent browser task); Brief 002 Step 2 was not
  started — implemented now; Step 3 not started; from-source Lean
  re-run not done (rejected, impractical on this VM); NQE 8.7
  quarantined, 0 mentions in prototype HTML and theorem/proof
  records; 1 exclusion notice in model.scope_note (which names
  NQE 8.7 only to say it is EXCLUDED). [Wording corrected Cycle 2;
  the Cycle 1 text said "0 mentions in model/prototype".]

### 23.2 Implemented — MN-BL-01, automated Lean verification pipeline

- New `lean-test/verify_pipeline.py`: re-runs `lake env lean
  Leantest/VerifyClassics.lean` + core `lean Test.lean`, checks the
  VerifyClassics SHA against the model, checks for `sorry` in code
  (comments stripped), parses the five `#print axioms` lines (must be
  exactly [propext, Classical.choice, Quot.sound]), writes a
  timestamped run record JSON to `lean-test/runs/`. Exit 0 only on
  full pass. Changes no model, prototype or GitHub state.
- Run 1 (8:13pm UTC): FAIL — Lean exit 0 (199.5s), Test.lean exit 0
  (2.0s), SHA match, no sorry, but all five axiom checks failed
  (`got=None`). Cause: the parser expected `axioms NAME : [...]`;
  Lean 4.36.0 prints `'NAME' depends on axioms: [...]`, with long
  lines wrapping mid-list. The Lean run was fine; the parser was
  wrong. Record kept (`run-20261205T201335Z.json`).
- Fix: parser matches the real format on whitespace-normalised joined
  stdout; run record now stores full stdout.
- Run 2 (8:14pm UTC): PASS — 11 checks, 0 failures. VerifyClassics
  exit 0 (8.2s, cache warm), all five axioms exactly the standard
  closure, Test.lean exit 0 (1.0s). Record:
  `lean-test/runs/run-20261205T201400Z.json`.
- Regression: `test_model.py` ALL PASS, `query_model.py` QUERY OK,
  v7 SHA unchanged.
- No prototype regeneration (change does not affect the prototype);
  no build v8. Prototype stays v7.
- Backlog created: `backlog.md`, top 10 ranked (MN-BL-01–MN-BL-10)
  + rejected items. MN-BL-01 done; next priority MN-BL-02
  (automated rendered-page test suite). MN-BL-03 blocked on parent
  browser task; MN-BL-09 (5th theorem) deferred per Gemini's
  pipeline-first challenge; from-source recompile rejected.
- Lean toolchain lives at `~/.elan/bin`, not on default PATH — the
  pipeline prepends it; `du -sh` on `.lake/` hangs and must not be run.

### 23.3 What remains open after §23

- Live re-test of v7 at 390px (MN-BL-03) — parent browser task.
- Gemini Brief 002 reply — not yet received; parent to launch.
  Gemini should independently challenge: the pipeline's axiom
  parsing, whether a standalone run log is enough or an MN-VRF record
  must be minted in the model (Cycle 2 decision), and the MN-BL-09
  deferral.
- No automated rendered-page test suite yet (MN-BL-02, next priority).
- Independent Lean re-run by a genuinely independent party — still
  outstanding.
- Still NOT published or shared externally.

### 23.4 Cycle 1 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~20:15 UTC

- **Commit:** `d25e9e52e8b577d2ac0de1efc0a1315de9d08bca` — "MATHNET Cycle 1: automated Lean verification pipeline (Step 2) + ranked backlog + audit §23", 5 Dec 2026, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (7):** `lean-test/verify_pipeline.py`, `lean-test/runs/run-20261205T201335Z.json` (FAIL record), `lean-test/runs/run-20261205T201400Z.json` (PASS record), `backlog.md`, `cycle-01-log.md`, `04-independent-audit-2026-12-05.md` (§23.1–23.3), `README.md` (Cycle 1 ledger row).
- **Verified live:** head is `d25e9e52…`; parent is `3df75fc3` (v7 confirmation); pushed blob SHAs match the local files exactly (backlog `344a1f8b…`, cycle log `71219f5d…`, verify_pipeline `41cc5319…`, PASS run JSON `1a5225b0…`). Sync base confirmed before pushing (remote head was `3df75fc3`; remote README blob `67a0ef4a…` and audit blob `fb971426…` matched the pre-change local versions). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open:** live re-test of v7 at 390px (MN-BL-03, parent browser task); Gemini Brief 002 reply; no automated rendered-page test suite yet (MN-BL-02, next priority); independent Lean re-run by a genuinely independent party.

## §24 — Cycle 2: Gemini's Cycle 1 challenge, pipeline v2 (5 Dec 2026 ~8:20–8:45 UTC)

Second cycle under the Autonomous Evolution Directive. Gemini's
Cycle 1 reply ("Mathnet Review Challenge" chat): overall PASS WITH
CHANGES — 8 required changes. All 8 addressed; full record:
`cycle-02-log.md`. £0 spent, nothing published, frozen spec NOT
amended, no new theorem, NQE 8.7 NOT re-added.

### 24.1 What changed

- **Pipeline v2** (`lean-test/verify_pipeline.py`, rewritten):
  pure `parse_axioms()` — duplicate rejection, zero-axiom form,
  order-independent allowed-set check, sorryAx /
  Lean.ofReduceBool / Lean.trustCompiler / custom axioms forbidden,
  declaration-set assertion, stderr sorry/error failure.
  `strip_comments()` scanner — nested `/- ... -/` block comments,
  `"..."` strings preserved. Toolchain, Mathlib rev and Test.lean
  SHA pinned against the model; boundary derived from the model's
  `verification_boundary` (no hardcoded version). Test.lean axiom
  probe on a temp copy, stdout/stderr recorded. Startup errors
  write FAIL records; `--timeout` applies to Test.lean too;
  microsecond run filenames; `lean-test/runs/latest.json` pointer.
- **Unit tests** (`lean-test/test_verify_pipeline.py`, new): 23
  tests, all passing (wrapped/reordered/empty axiom lists, sorryAx,
  duplicates, extra/missing declarations, stderr checks, comment
  handling, boundary derivation, filename uniqueness).
- **Model:** `environment.test_file_sha256` added (Test.lean SHA-256
  `6aba60da…`, measured). `model_version` stays 1 — no MN- record
  changed; prototype output unaffected (v7 SHA unchanged).
- **Backlog:** MN-BL-04 + MN-BL-05 now explicit blockers on
  MN-BL-09; MN-BL-09 candidate corrected — Euclid second-form
  removed (already MN-THM-000001), Fundamental Theorem of
  Arithmetic promoted to PRIMARY candidate (closes the MN-BL-07
  unique-factorisation dependency on MN-PRF-000006); MN-BL-11
  added (independent-party re-run, blocked — moved out of
  Rejected); MN-BL-12 added (parser unit tests, done); merge pair
  corrected to MN-BL-02 + MN-BL-03 (Gemini's "MN-BL-03 + MN-BL-06"
  was an item-number error).
- **Corrections:** d25e9e52 "paradox" resolved — no paradox
  (placeholder wording in d25e9e52, hash first in confirmation
  commit 90d5c6f1; verified live at both refs). Run 1 (Cycle 1)
  6th failure accounted for (`axioms_all_five_present`,
  found=0, same parser bug). NQE wording tightened in backlog +
  §23.1. Hooks verified: global `core.hooksPath` unset, all 9
  `.lake/packages/*/.git/hooks/` 0 non-sample hooks.
- **Browser assertions:** the three Gemini assertions the browser
  agent called unverifiable ARE in the Cycle 1 file on disk
  (toolchain/manifest reads, `axioms_all_five_present`, the
  §6 comment) — the browser's file-viewer search was wrong.

### 24.2 Test results

- Unit tests 23/23 PASS. Pipeline run 1 (v2): FAIL, 16 checks,
  1 failure — `test_axioms_parse`: `three_dvd_twelve` depends on
  [propext] (the `decide` tactic), not on no axioms as Cycle 2
  first assumed. The pipeline caught a real error in its own
  expectation; the expectation was fixed, not the parser. Record
  kept: `run-20261205T203859150888Z.json` (SHA-256
  `3fa26149d40ac412b9970c2f54e77e7e26be4a224e10937b108055f574ed8f2e`).
- Pipeline run 2 (v2): PASS, 17/17 checks, exit 0.
  VerifyClassics exit 0 (7.2s), all five axioms exactly
  [propext, Classical.choice, Quot.sound], Test.lean exit 0 (0.9s),
  Test.lean axioms match the corrected expected map. Record:
  `run-20261205T203931772472Z.json` (SHA-256
  `8602e2a2096e03812f12af4d254c6aca444138555786860e3a1d8ba551ae7756`);
  `latest.json` identical to it (verified).
- Regression: `test_model.py` ALL TESTS PASS; `query_model.py`
  QUERY OK; v7 SHA unchanged (`69b97e71…c8c0a10`).

### 24.3 Open decisions / what remains

- **MN-VRF policy tension (open, needs Jake's spec decision):**
  spec §3.6/§4.5 as written mint a new MN-VRF per re-run; Cycle 2
  reserves minting for material events (new theorem, changed Lean
  file SHA, toolchain/Mathlib upgrade, independent re-run) and
  logs routine re-runs as standalone records + `latest.json`.
  The model-field pointer variant was rejected (pipeline must
  never mutate the model; a hand-maintained pointer goes stale).
  This policy is recorded as a documented interpretation, NOT
  claimed spec-compliant.
- Live re-test of v7 at 390px (MN-BL-03) — parent browser task.
- Independent-party Lean re-run (MN-BL-11) — needs an independent
  party.
- No automated rendered-page test suite yet (MN-BL-02, next
  priority).
- Still NOT published or shared externally.

### 24.4 Cycle 2 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~8:45pm UTC

- **Commit:** `56e32fe361d4bdf3158e24589cf72d6f12c04153` — "MATHNET Cycle 2: Gemini Cycle 1 challenge — hardened Lean pipeline v2 + unit tests + backlog + audit §24", 5 Dec 2026, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (11):** `lean-test/verify_pipeline.py` (v2), `lean-test/test_verify_pipeline.py` (new, 23 tests), `lean-test/runs/run-20261205T203859150888Z.json` (FAIL record), `lean-test/runs/run-20261205T203931772472Z.json` (PASS record), `lean-test/runs/latest.json` (new pointer), `model/mathnet-model-v1.json` (test_file_sha256 pin), `backlog.md`, `cycle-01-log.md` (corrections section), `cycle-02-log.md`, `04-independent-audit-2026-12-05.md` (§23.1 wording + §24.1–24.3), `README.md` (Cycle 2 ledger row).
- **Verified live:** head is `56e32fe3…`; parent is `90d5c6f1` (Cycle 1 confirmation); pushed blob SHAs match the local files exactly (verify_pipeline `37f18954…`, unit tests `e1403dd3…`, FAIL run `8c132772…`, PASS run + latest `d03dd9dc…`, model `67f40f6d…`, backlog `c460d32c…`, cycle-01 log `caca386d…`, cycle-02 log `c14b27f7…`, audit `9723692e…`, README `eab00fbd…`). Sync base confirmed before pushing (remote head was `90d5c6f1`; remote verify_pipeline.py at that ref was the Cycle 1 v1 file, 7,826 bytes, no parse_axioms). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open:** live re-test of v7 at 390px (MN-BL-03, parent browser task); independent-party Lean re-run (MN-BL-11); MN-VRF policy spec amendment (Jake's decision); no automated rendered-page test suite yet (MN-BL-02, next priority).

## §25 — Cycle 3: MN-VRF spec amendment + rendered-page test suite (5 Dec 2026 ~8:45–9:05 UTC)

### 25.1 Spec amendment — MN-VRF reserve policy (Jake's decision)

Jake was asked: amend the spec to allow the reserve MN-VRF policy, or
keep the spec as written and mint a record per run. He replied "Do
what you suggest best" (5 Dec 2026 ~8:43pm). Recommendation
authorised: **AMEND the spec**. Minting a formal MN-VRF record for
every routine Lean re-run would inflate model counts, change the
prototype footer and force a model version bump on every run, without
adding evidence.

Amended in place (rule text itself changed, not an appended block):
- **§3.6 "What counts as a change":** a re-run creates a new record;
  a routine re-run (same formal-proof version, same pinned
  environment, same outcome as the latest MN-VRF for that proof) is
  recorded as a standalone run record in `lean-test/runs/`, pointed
  to by `lean-test/runs/latest.json`
  (`{run_file, run_finished_utc, result, verify_file_sha256,
  run_record_sha256}`), and does not mint a new MN-VRF. A new MN-VRF
  is minted only for a material event: new theorem, changed Lean
  file SHA, toolchain/Mathlib upgrade, independent re-run, or a run
  that changes a formal proof's `verification_status` (including a
  failure).
- **§4.5 Failure handling, first bullet:** a failed run still creates
  an MN-VRF record (`build_result = failure`) and sets
  `verification_status = failed`; a failure is a material event
  under §3.6 (it changes verification_status), so it always mints
  an MN-VRF — only a routine re-run that passes with nothing
  changed logs standalone. The failure carve-out preserves §4.5's
  original rule in substance.
- **§0 scope-change log:** dated entry added 5 Dec 2026 ~8:45pm
  (decision, authorisation, old vs new rule, reason, no MN-VRF
  minted for the amendment itself), satisfying §10.
- No other spec rule changed. §3.2.5's MN-VRF table ("One execution
  of one formal proof") now reads in light of §3.6 as one *material*
  execution; recorded in cycle-03-log.md, not edited (task boundary).
- `cycle-02-log.md` §6 / Problems / Outstanding blockers and
  `backlog.md` MN-BL-01 now read RESOLVED (Cycle 3) instead of
  open/pending. The §24.3/§24.4 tension is resolved by this
  amendment.

### 25.2 Implemented — MN-BL-02, automated rendered-page test suite

New `model/test_prototype.py` (stdlib only): 13 checks (R0–R8b)
against the generated HTML and the model — 4 theorems with MN- IDs,
0 forbidden strings, 8 resolving edges incl. sqrt2 → pythagoras,
evidence 5 rows per proof with values matching the model main
proof, back-nav + scroll-restoration code (11 needles), wrapping
CSS (`.term pre`, `td.note`), footer counts matching the model,
LEVELS + POS containing all legacy ids, no duplicate ids. Wired
into `model/build_prototype.py` (step 13): the generator runs the
suite on its output and exits non-zero on failure.

### 25.3 Test results

- Suite on v7: ALL CHECKS PASS, exit 0.
- Deliberate-break test 1 (MN-THM-000003 → MN-THM-XXXXXX in a
  temp copy): FAILs R1 + R4, exit 1. Caught a real suite bug —
  R4 crashed with `KeyError` on the unknown mnId instead of
  failing cleanly; fixed with a guard, re-run clean (v7 PASS,
  broken copy FAILs R1 + R4, exit 1, no traceback). Temp copies
  deleted.
- Deliberate-break test 2 (wrapping rule removed): FAILs R6 only,
  exit 1.
- Generator end-to-end re-run with the wiring: exit 0, suite PASS
  inside the run, output byte-identical to pre-run v7 (SHA-256
  `69b97e71…c8c0a10`, `cmp` clean). No build v8.
- Regression: `test_model.py` ALL TESTS PASS; `query_model.py`
  QUERY OK; `lean-test/test_verify_pipeline.py` 23 tests ALL PASS;
  v7 SHA unchanged; 0 NQE/Jensen/8.7 in v7.
- No new theorem; no model change; no Lean run needed (no Lean
  file/toolchain/environment changed).

### 25.4 Cycle 3 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~8:50pm UTC

- **Commit:** `51e37c66ced06abc2651b2448c72f0e3eac937f2` — "MATHNET Cycle 3: MN-VRF spec amendment (§§3.6/4.5) + rendered-page test suite (MN-BL-02) + audit §25", 5 Dec 2026, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (8):** `02-technical-specification.md` (amended §§3.6/4.5 + §0 entry), `backlog.md` (MN-BL-02 done), `cycle-02-log.md` (MN-VRF resolved), `cycle-03-log.md` (new), `04-independent-audit-2026-12-05.md` (§25.1–25.3), `README.md` (ledger rows), `model/test_prototype.py` (new, MN-BL-02), `model/build_prototype.py` (step 13 wiring).
- **Verified live:** head is `51e37c66…`; parent is `6c61c10a` (Cycle 2 confirmation); pushed blob SHAs match the local files exactly (spec `b10bb928…`, backlog `b1164d18…`, cycle-02 log `c0a3afba…`, cycle-03 log `094ede45…`, audit `ad0a2ef5…`, README `8b8e1250…`, test_prototype `909d9e5e…`, build_prototype `54fd7ec9…`). Sync base confirmed before pushing (remote head was `6c61c10a`; remote spec had no amendment, remote build_prototype.py had no step 13, test_prototype.py did not exist remotely). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed. £0, nothing published publicly, nothing deleted.
- **Still open:** live re-test of v7 at 390px (MN-BL-03, parent browser task); independent-party Lean re-run (MN-BL-11); MN-BL-04/05 still block MN-BL-09 (5th theorem).

## §26 — Cycle 4: Gemini Cycle 3 challenge + MN-BL-04/05 (5 Dec 2026 ~9:01–9:35 UTC, first cycle under Directive v2.0)

Directive v2.0 (authorised by Jake 5 Dec 2026 ~9:11pm) supersedes
the v1 Autonomous Evolution Directive as the standing mission;
v1's hard gates carry forward unchanged. Cycle 4 is the first
cycle under v2.0. This section is Muse's own audit of its own
work — it is NOT independent verification; Gemini's Cycle 5
challenge is the independent review and has not run. Evidence
labels follow Directive v2.0.

### 26.1 Spec amendment — failure vs infrastructure error

§§3.2.5/3.6/4.5 amended in place + §0 scope-change entry
(5 Dec 2026 ~9:05pm), authorised under the Directive as a
correction to the just-made Cycle 3 amendment. Genuine failure
mints an MN-VRF on status transition; transient infrastructure
error logs standalone with result ERROR, no status change, no
mint. The model/prototype must surface a non-PASS latest.json —
implemented as a footer latest-run line + suite check R9.

**Correction recorded:** the Cycle 3 §0 entry overstated
`latest.json`'s contents — it claimed `{run_file,
run_finished_utc, result, verify_file_sha256,
run_record_sha256}`, but the Cycle 3 pipeline never wrote a file
name into the stored record (`run_record_file` was added to the
in-memory dict only after writing), and `run_record_sha256` is a
post-write value that can never be inside the file it hashes.
Cycle 4 fixes the first half (`write_record()` injects `run_file`
before serialising; latest.json now carries it — VERIFIED).
The §0 wording is left as history; the correction is recorded
here and in cycle-04-log.md Part 1.

### 26.2 Implemented — pipeline v3, suite hardening, model sources

- **Pipeline v3** (`lean-test/verify_pipeline.py`): pure
  `classify_result()` (FAIL / ERROR / pipeline_error / PASS);
  timeouts in all three Lean steps record as infra errors;
  last-resort crash handler writes ERROR, not FAIL.
  Test.lean comment corrected: [propext] on `three_dvd_twelve`
  comes from Nat's Decidable instance for (∣), NOT
  `of_decide_eq_true` — probe-verified (EXACTLY VERIFIED: Lean
  run exit 0; decide on 3 ∣ 12 → [propext], decide on plain Nat
  equality → [], ⟨4, rfl⟩ → [], `of_decide_eq_true` → []).
  `decide` kept (safer option, no Test.lean/pin change).
  Model environment now pins both Lean files by repo-relative
  path; pipeline verifies both resolve.
- **Suite** (`model/test_prototype.py`): relabelled as a
  generated-HTML code/data suite (not rendered-page); R8 now
  parses POS + LEVELS visit arrays; R3 count from the model +
  short-edge guard; R2 case-insensitive; R5/R6/R6b code-presence
  labels; crash paths fail named, never traceback; new R9
  (footer surfaces latest run); step-13 temp-file + ship-on-PASS.
- **Model** (`mathnet-model-v1.json`): MN-SRC-000013 (Levin §4.3)
  + MN-SRC-000014 (OpenStax §5.1) added — sum now 4 parties
  (VERIFIED, both fetched live verbatim); MN-SRC-000015
  (Jenkinson I.23) added (VERIFIED, fetched live verbatim);
  MN-SRC-000002/000003 moved to canonical aleph0 Joyce URLs
  (VERIFIED); MN-SRC-000005 Appendix 27 kept
  secondary-source-only (REPORTED — Heath Vol. 3 NOT ACCESSIBLE,
  Joyce Book X fetch FAILED/inconclusive on X.115); author notes
  for √2 / Pythagoras rewritten with the verified nuances
  (revision v2 on three theorems). No Gemini claim added to the
  model failed its live check; one Gemini claim was corrected
  (of_decide_eq_true), one stayed REPORTED (Appendix 27).

### 26.3 Test results

- Pipeline v3: PASS — 20 checks, 0 failures (run
  `run-20261205T211733519042Z.json`, SHA-256 `0acccf9814b4…`;
  VerifyClassics exit 0, 69.2s warm; five declarations exactly
  [propext, Classical.choice, Quot.sound]; Test.lean exit 0).
  First v3 run also PASS 20/20
  (run-20261205T211547917617Z.json, `ac1121886f09…`, 244.6s cold).
  No MN-VRF minted for either run (routine re-runs, §3.6).
- `test_verify_pipeline.py`: 29 tests, ALL PASS.
- Prototype v8: 75,028 bytes, SHA-256
  `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`;
  footer latest-run line present (PASS —
  run-20261205T211733519042Z.json, 5 Dec 2026); 0 NQE / Theorem
  8.7 / Jensen / 8.7. Generator re-run after the R3 fix:
  byte-identical v8 (`cmp` clean).
- `test_prototype.py` on v8: ALL CHECKS PASS (R0–R9);
  `test_model.py` ALL TESTS PASS; `query_model.py` QUERY OK.
- Deliberate-break tests (temp copies, deleted): B1 MN id
  deleted → R1+R4; B2 wrapping removed → R6; B3 POS entry
  removed → R8; B4 footer result tampered → R9; B5 truncated
  edge → R3+R3b (after the `edge_endpoints()` fix — the first
  B5 attempt exposed an `IndexError` crash path in the
  `unresolved` comprehension, fixed and re-tested). No traceback
  in any case. One B5 attempt was a no-op (replacement string did
  not match the rendered edge) and was re-done, not counted.
- Step-13 temp behaviour proven live: the first v8 attempt failed
  R9, the temp file was removed, no v8 shipped, v7 SHA unchanged.
- Backlog: MN-BL-04 + MN-BL-05 done; MN-BL-02 relabelled;
  MN-BL-12 count corrected (22 → 23 → 29); MN-BL-13 added (CI,
  future); MN-BL-09 blockers cleared except human review.
  `cycle-03-log.md` confirmation commit `d3377687` added
  (verified live).

### 26.4 Cycle 4 GitHub push — CONFIRMED LIVE 5 Dec 2026 ~9:35pm UTC

- **Commit:** `956a24059b5106c1d57429b9bef26385d787b126` — "MATHNET Cycle 4: Gemini Cycle 3 challenge fixes + MN-BL-04/05 sources + prototype v8 (Directive v2.0)", 5 Dec 2026, branch `main`, private repo https://github.com/JRiley90/mathnet.
- **Files pushed (14):** `02-technical-specification.md` (amended §§3.2.5/3.6/4.5 + §0 entry), `backlog.md` (MN-BL-04/05 done, MN-BL-13 added, counts corrected), `cycle-03-log.md` (d3377687 added), `cycle-04-log.md` (new), `04-independent-audit-2026-12-05.md` (§26.1–26.3), `README.md` (ledger rows), `directive-v2.0-2026-12-05.md` (new — standing mission), `model/README.md`, `model/mathnet-model-v1.json` (15 sources), `model/test_prototype.py`, `model/build_prototype.py`, `model/generated-prototype-v8.html` (new), `lean-test/verify_pipeline.py` (v3), `lean-test/test_verify_pipeline.py` (29 tests).
- **Verified live:** head is `956a2405…`; parent is `d3377687` (Cycle 3 confirmation); pushed blob SHAs match the local files exactly (spec `846c1d17…`, backlog `76e8a07f…`, cycle-03 log `d5a5939f…`, cycle-04 log `db7928d5…`, audit `bd1c5b0f…`, README `9f792f72…`, directive `b1b06eff…`, model README `22ccf18e…`, model `c10cc9bc…`, test_prototype `478c3efa…`, build_prototype `6a55ecf3…`, v8 `c481f235…`, verify_pipeline `1c157b21…`, test_verify_pipeline `20d03bf8…`). Sync base confirmed before pushing (remote head was `d3377687`; all 11 previously-pushed paths matched their last-synced blobs). Nothing from `lean-test/leantest/.git` touched; no `.lake/` content pushed; run records not pushed. £0, nothing published publicly, nothing deleted.

### 26.5 Still open

- Gemini Cycle 5 challenge of Cycle 4 (independent review —
  not run yet); test-suite blind-spot audit (Cycle 5 assignment).
- Live re-test at 390px (MN-BL-03, parent browser task);
  independent-party Lean re-run (MN-BL-11).
- MN-BL-06/07/08; CI (MN-BL-13); MN-BL-09 (5th theorem, FTA)
  still deferred pending human review.
- The v8 artifact is generated on disk only — NOT deployed
  publicly; the live artifact is still v7.

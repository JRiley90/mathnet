# WS-I — Sources opened (RH admission dossier, Cycle 23)

All sources below were opened and read by WS-I on **6 Dec 2026** (browser.open,
full text read; Wikipedia read in three passes to the references). Access date
for every source: **6 Dec 2026**. Short quotations are ≤25 words each.

## S1. Alpöge, "Remark" (primary claim)

- URL: https://alpo.ge/remark.pdf
- Party: Levent Alpöge (Anthropic). Independence: the claimant; not a verifier.
- What I verified in it:
  - The claim in Alpöge's own words: "I believe I have, working with Claude,
    discovered a proof of the Riemann Hypothesis" (Remark, p.1).
  - Scope as claimed: "resolving the so-called Generalized Riemann Hypothesis"
    with the Extended RH only expected "with more time" — i.e. ERH **not**
    claimed as proved. "Claude and I have also formalized the arguments
    without assumptions."
  - Claude's role exactly as stated: Alpöge guided the work to the analogue of
    a toy setting, then "Claude far outpaced me near the finish line"; in
    "tens" of cases Claude carried toy-setting insights to full arguments;
    the theta-lift chain length √X was "Claude's suggested length of chain
    of theta lifts". Alpöge also states he has "little mastery of automorphic
    forms on higher rank groups" and that parts of his timeline paraphrase
    Claude summaries he cannot yet fully command.
  - Proof idea as stated: "a descendant of Stepanov's" function-field
    argument; multiplicity over ℤ replaced by chaining theta lifts, each
    mimicking multiplicity; chain length √X for a von Mangoldt sum of
    length X. Timeline items include: Stepanov determinant (6 Oct), the
    qN = M^k + R sign-only Weil/Deligne prototype, iterated theta lifts
    U(X₀)→…→U(X_m) between definite unitary groups, norm/divisibility via
    Chowla–Selberg, Weyl and Siegel mass, seesaw/Rallis Bessel period, Bost
    slope inequality, Iwasawa tower/Behrend, "GRH" (16 Nov).
  - Presentation decision: "I decided to only present Lean" — no
    natural-language proof offered; a generated prose rendering "hit
    250,000+ pages" (later stated by Alpöge to have been a joke — Wikipedia).
  - Release artifact: footnote gives the 14-part Lean archive
    (alpo.ge/lean.tar.gz.part01 … part14). This is Alpöge's original release,
    distinct from Sernau's later rewrite (S5).

## S2. Lean FRO + Mathlib Initiative, joint statement (primary certification)

- URL: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Title: "Lean verification of the Riemann Hypothesis". Dated 21 Nov 2026
  (blog timestamp 13:55 per secondary reporting; the page itself carries the
  joint-statement heading).
- Party: Lean Focused Research Organization + Mathlib Initiative.
  Independence: separate organisations from Anthropic/Alpöge; they steward
  Lean and Mathlib (the statement's home library) — independent of the
  claimant, interested in the toolchain's correctness.
- What I verified in it:
  - "We have full confidence that Alpöge's proof of the Riemann Hypothesis
    is correct" and "We hereby certify that both the statement and the
    proof of the Riemann Hypothesis are correct."
  - The four criteria (from the Xena Project post of 12 Nov 2026), all
    stated satisfied:
    1. Statement correct: Mathlib's `RiemannHypothesis`, "carefully vetted
       by experts in Lean and number theory".
    2. Library compiles: "dozens of people have reported correct
       compilation of the codebase, reproducing the same raw proof export
       file".
    3. Code proves the correct statement: a community file isolating the
       statement, importing only Mathlib, compared with two independent
       tools (`comparator` and `con-leche --compare`), "both confirming
       that the theorem proved in Alpöge's library is exactly Mathlib's
       statement".
    4. Proof valid: exported raw proof checked by Lean's official kernel,
       `con-leche`, `con-ron` and third-party checkers in different
       languages; `con-leche`/`con-ron` "come with a formal proof, relative
       to set theory, that they cannot accept a false proof"; checks ran on
       "an inert export of the proof, out of reach of hypothetical
       malicious code in the Lean proof sources".
  - The codebase "depends directly only on Mathlib"; pointer to
    Sutherland's MIT overview (S3).
  - Closing expectation of future work "that will help explain the new
    ideas in this proof" — i.e. explanation/understanding explicitly
    pending at certification time.

## S3. Sutherland (MIT), verification files — original proof (primary check log)

- URL: https://math.mit.edu/~drew/grh/
- Page last updated 2026-11-27 17:27 UTC; "All checks have finished."
- Party: Andrew Sutherland (MIT). Independence: independent of Anthropic;
  checks "run with Claude Code" (tooling assistance in running the checks;
  the verifiers are the kernels/comparator, not the AI).
- What I verified in it:
  - Scale: 175,187 files, 17,374,215 lines (15,531,759 code), no comments.
  - Compilation: all 175,187 modules compile, zero errors (Lean v4.33.1,
    Mathlib v4.33.1, Mathlib commit 0df444a3); independent sandboxed
    `lake build` on a separate machine reproduces the export byte for byte
    (61,570,595,788 bytes, sha256 5ea74b91…244e).
  - Axioms: `#print axioms` for the five headline theorems —
    `propext`, `Classical.choice`, `Quot.sound` only; no axioms declared
    outside Lean core (15 axioms in environment, all in `Init`); Mathlib
    `.olean` files byte-identical to the official cache (8,322 + 378).
  - Kernel replays: `leanchecker` replay of every module (175,187/175,187);
    Lean default kernel on the full export accepts (48 h 3 min, 82.6 GiB);
    Lean paranoid kernel accepts (72 h 20 min, 98.8 GiB); nanoda accepts
    (27 min 42 s, 80 threads); con-leche accepts 1,468,418 declarations in
    `--verified` mode; lean4lean accepts every module (5 modules needed a
    raised step limit for `decide +kernel` computations).
  - Statement matching: Comparator v4.33.0 "Your solution is okay!";
    `lake comparator` (Lean v4.36.0) on the canonical challenge passes;
    con-leche `--compare` and con-ron `--compare` each confirm all five
    theorems "justified by the solution".
  - The five headline theorems verbatim (see headline-theorems.md),
    including the Mathlib `RiemannHypothesis` definition text.
  - Scope sentence: "'GRH' here means Dirichlet L-functions: all moduli and
    all characters" — Dedekind/Hecke/automorphic L-functions in general
    "are not among the statements that were checked".
  - Arithmetic consequences via the independent Robin1984 formalisation
    (kimihiro64/Robin1984, commit 5ce18bf3): `robin_inequality`,
    `lagarias_inequality`, `cyclotomic_corrected_ideal_robin` — all three
    compile with standard axioms only and pass con-leche/con-ron
    `--compare` and nanoda. Elaborated (`pp.all`) statements printed in
    full; Robin's statement meaning depends on 2,050 Mathlib/core
    declarations.
  - Honest caveats recorded on the page: one module compiles
    non-deterministically (bound-variable name in an auto-generated
    equation lemma; export unaffected, bound-variable names play no part
    in kernel checking); final caveat: "A passing check shows that the
    formal statements, as written in Lean against Mathlib's definitions,
    follow from the three standard axioms according to the kernels used."

## S4. Sutherland (MIT), verification files — shorter proof (primary check log)

- URL: https://math.mit.edu/~drew/shortgrh/
- Page last updated 2026-11-27 17:27 UTC; "All checks have finished."
  Source checked: github.com/lsernau/grh-lean commit 72fead10.
- Party: Andrew Sutherland (MIT), as S3.
- What I verified in it:
  - Two editions: readable (`grh/`, 803 files, 477,124 lines, 299,902 code)
    and compact (`grh-compact/`, 794 files, 112,827 lines, 76,149 code);
    Lean v4.35.0, Mathlib commit 56a00585. Each proves the same five
    theorems as the original.
  - Both editions compile without errors; five theorems depend only on
    `propext`, `Classical.choice`, `Quot.sound`; every module replayed
    through the Lean kernel; exports from two machines byte-identical;
    nanoda, con-leche, con-ron accept; `--compare` modes confirm all five
    theorems; `lake comparator --paranoid` reports "Your solution is
    okay!" for both editions (readable passed on the larger machine;
    on the 128 GB machine lean4lean needed 332 GB and that run was stopped
    with no verdict — recorded openly, other stages accepted).
  - The five statements verbatim in `src/Statements.lean` form
    (theorem names + the four `def`s; see headline-theorems.md).
    `Statements.lean` is byte-identical in both editions; its four
    definitions are textually identical to the original proof's.
  - Cross-version statement comparison: the two challenge exports compared
    declaration by declaration — Mathlib's `riemannZeta`,
    `RiemannHypothesis`, `DirichletCharacter`,
    `DirichletCharacter.LFunction`, `ZMod.LFunction`,
    `HurwitzZeta.hurwitzZeta`, `mellin`, `Complex.Gamma`, `Real`,
    `Complex` are the same terms in both; lower down 10,750 of 50,232
    same-name declarations differ in some respect, and Sutherland states
    plainly: "we have not checked formally that the two versions are
    equivalent".
  - Schoenfeld's bound |ψ(x) − x| < √x log²x/(8π) (x ≥ 73.2) checked as a
    Lean theorem derived from the compact edition, with the equivalence
    `schoenfeld_strict_bound_iff_riemannHypothesis` itself passing
    `lake comparator --paranoid`.
  - Source scan: no `axiom`, `native_decide`, `#eval`, `unsafe`, `opaque`,
    `implemented_by`, `extern`, `initialize`, custom `elab`/`macro`/
    `syntax`, or kernel-related option; `sorry` only in `Challenge.lean`.
  - Caveats: "These checks show that Lean accepts proofs of the five
    stated theorems from the three standard axioms. They say nothing
    about whether the argument has been read or understood by a
    mathematician".

## S5. Sernau, grh-lean repository (primary formalisation artifact)

- URL: https://github.com/lsernau/grh-lean (commit
  72fead102f663d5c7a407964a13dc0cf9d977207, created 2026-11-25T20:42:55Z,
  Apache-2.0, Copyright 2026 Anthropic, PBC)
- Party: Luke Sernau with Anthropic colleagues and Claude. Independence:
  same Anthropic circle as Alpöge — a rewrite/condensation, not an
  independent authorship; its value is a second, distinct formalisation
  text checked by independent parties (S4).
- What I verified in it (README read in full; GUIDE.md and INDEX.md read):
  - README: "A Lean 4 proof of the Riemann Hypothesis and of the
    Generalized Riemann Hypothesis for Dirichlet L-functions, built on
    Mathlib and using only the axioms `propext`, `Classical.choice` and
    `Quot.sound`." "The proof is based on Levent Alpöge's, with Claude."
    "This repository is a shorter version, produced in collaboration with
    my colleagues at Anthropic, and Claude." Editions: readable "about
    300,000 lines", compact "the same five theorems, about 76,000 lines".
    Status: "The proof has passed machine checks only" and "No
    mathematician has read it through, and no paper comes with it."
  - GUIDE.md (architecture source): reading order through
    `New/Reduction` (Zeros, Lattices, Data, PrimeSums,
    IntegralTargetForms, ShortAndEnough, MainInequality, OneSidedBound);
    the three main theorems A (`D.span_short_integralRamified_eq_top`,
    `D.indexLe_normalizedPoincare`), B (`D.enough_forms`), C
    (`D.integral_forms_long`) combined by `star_inequality`; folder map
    (Derivatives, UpperBound, Spanning, Determinant, OneLift,
    Congruences); `Lib` component list (class field theory/Artin
    reciprocity, ℓ-adic and Hodge cohomology, cyclotomic Sha odd classes,
    Galois representations, p-adic Hodge/crystalline comparison, Kisin
    modules, Shimura varieties, Siegel–Weil/Rallis, simple trace formula,
    Chowla–Selberg, PNT in progressions, Pólya–Vinogradov zero-density
    choice of d); sizes (m ∈ [√x, 2√x]; q₀ a multiple of 18480;
    R_{q₀}(x) ≤ (64φ(q₀)+3)·x^(−1/2+6ε)).
  - INDEX.md (architecture source): `Lib` 495 files / 177,492 lines of
    code (known results missing from Mathlib); `New`+`Main`+`Statements`
    308 files / 122,410 lines (the new argument). "The last step" table:
    Theorem A, Theorem B, product formula for a Gram determinant,
    Theorem C, `star_inequality` ("the main amount cancels and the
    remainder is bounded above"), `eventually_primeRemainder_le_rpow`
    (one-sided bound x^(−1/2+ε)), `LFunction_ne_zero_of_primeRemainder_le`
    ("A one-sided bound gives a zero-free half-plane"), `grh`. Steps table
    with related-work citations (Landau 1905 one-sided criterion;
    Montgomery–Vaughan; Bost slopes; Stepanov/Bombieri root lemma;
    Petersson second moment; Rallis theta lifting; etc.).

## S6. Wikipedia, "Alpöge's proof of the Riemann hypothesis" (secondary map)

- URL: https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis
- Party: Wikipedia community. Independence: secondary synthesis; used as a
  map to primary references and for reception/history, never as sole
  evidence for a load-bearing claim.
- What I verified in it:
  - Timeline: release 20 Nov 2026; Lean FRO + Mathlib Initiative
    verification 21 Nov; Sernau 300,000/76,000-line versions 25 Nov;
    Sutherland confirmation of shortened versions 26 Nov.
  - "As of 3 December 2026, a complete human-readable account of the proof
    has not been published in an academic journal."
  - Boundary: extended RH (Dedekind), Selberg-class GRH and grand RH
    "remain unproven".
  - Proof-strategy synthesis (based on Robin Zhang's and Michael
    Rubinstein's AI-assisted scans of the Lean source): Riesz remainder
    G(x); RH ⟺ G(x) = O(x^(1/2+ε))-type bounds; Landau one-sided
    oscillation criterion; Stepanov multiplicity replaced by iterated
    theta lifts; divisibility-vs-size balance at m ≈ √x; shortened proof
    fixes a quadratic twist, inert primes, congruence modulus Q = 18480,
    Theorems A/B/C comparison of Gram-determinant covolume vs
    denominator index. (Used only where GUIDE/INDEX/Remark corroborate.)
  - Library contents of the readable edition (177,492 library lines;
    components list matching GUIDE's Lib list).
  - Reception: Maynard "a historic milestone"; Bridson (Clay) "an
    announcement of historic significance"; Clay reaffirmed 4 Dec 2026
    its rule to wait at least two years before evaluating the prize;
    Tao: proof "appears to use the full power of modern developments on
    the Langlands program and arithmetic geometry"; Granville/Radziwill
    criticism of clarity and lack of human understanding.
  - Excluded material noted: Masullo's 940-page draft (posted 20 Nov via
    Vakil) — Lean checking project "found gaps in the derivation of a
    central formula" and counterexamples to intermediate statements;
    excluded from this dossier's evidence (see rh-dossier.md §1.3).
  - Primary references followed: Alpöge Remark [9], joint statement [33],
    Sutherland [29][37], Sernau [24], community repo [23].

## Sources deliberately not used as evidence

- Zenodo "Twin Binder" (Oct 2026) and Masullo claims: excluded by the
  parent task; Masullo's draft is in any case reported (S6) to contain
  gaps and false intermediate statements. Neither is cited anywhere in
  the proposed records.
- Press coverage (Scientific American, Nature, WSJ, etc.): used only via
  S6's reception summary; no load-bearing claim rests on press text.

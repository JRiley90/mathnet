# WS-B — L5 Computational Verification: design notes (Cycle 20)

Deliverables: `model/run_comp_checks.py` + `model/comp-checks-run.json`
(disk-only; `model/mathnet-model-v1.json` untouched, SHA `d2bb4695…`).

## Run record (final real run)

- Command: `python3 model/run_comp_checks.py` (exit 0)
- Result: **15 pass, 1 not_applicable (Cantor), 0 fail**
- Total check runtime: **3.25 s** (wall 3.35 s) — target was < 120 s
- `script_sha256`: `3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe`
- `comp-checks-run.json` SHA-256: `1ef931d8b260c5950ed20586bfff5e3fb839aaf1c91647195b20f43d839330f2`
- `run_utc`: `2026-12-06T16:47:01Z`, Python 3.12.3, stdlib only
  (imports: datetime, fractions, hashlib, itertools, json, math, pathlib,
  platform, sys, time — verified against `sys.stdlib_module_names`)

Per-check times (final run): sqrt2 1.64 s, am-gm 1.02 s, bezout 0.25 s,
euclid-lemma 0.12 s, fta 0.09 s, pythagoras 0.07 s, pigeonhole 0.03 s,
fermat 0.02 s, all others ≤ 0.01 s.

## Output contract (for coordinator / generator integration)

`comp-checks-run.json` has exactly five top-level keys:
`script` (`"model/run_comp_checks.py"`), `script_sha256` (SHA-256 of the
script's own file bytes, computed at runtime), `run_utc` (ISO 8601 UTC),
`python_version`, `results`. `results` is keyed by theorem id
`MN-THM-000001` … `MN-THM-000016` in order; each value has exactly
`status` (`pass` | `fail` | `not_applicable`), `summary` (one plain-English
line, app-renderable), `detail` (ranges + counts, computed from the run —
never hand-typed), `note` (honesty label: exact / float + tolerance).

Generator rule (per plan): L5 present for a theorem iff its status is
`pass` **and** `script_sha256` matches the script on disk. Cantor is
`not_applicable` (L5 renormalises out of its strength denominator).
Exit codes: 0 = no fail; 1 = ≥1 fail (JSON still written, fail carries the
counterexample); 2 = bad CLI usage. Output path is resolved relative to
the script file, so the run works from any cwd. Checks use an explicit
`require()` raiser instead of bare `assert`, so they still bite under
`python3 -O` (verified). No randomness anywhere: repeated runs produce
byte-identical `results`; only `run_utc` changes (verified across three
runs, including one under `-O` from a foreign cwd).

## How each check is designed to be able to fail

Every check asserts the mathematical claim itself and raises on the first
counterexample (the counterexample text lands in the JSON `summary`/
`detail` on failure). Three cross-cutting devices make the checks
genuinely discriminating rather than ceremonial:

1. **Independent second methods** where the claim is about agreement:
   sieve vs trial-division primality (primes, fermat), two unrelated
   factorisation algorithms (fta), extended Euclid vs `math.gcd` (bezout).
2. **Discrimination controls**: cases where the claim *should* fail,
   asserted to fail — composite modulus 6 for Euclid's lemma, modulus 15
   for Fermat, a non-right triangle for Pythagoras, the identity
   assignment (sharpness) for pigeonhole, a discontinuous jump function
   for IVT.
3. **Non-vacuity guards**: e.g. Euclid's lemma requires the `p|ab` case
   to actually occur (it does, 130,187 times); AM-GM requires strict
   inequality off the diagonal and equality on it.

## Per-theorem design

| ID | Check (all deterministic) | Exactness |
|---|---|---|
| 000001 primes | Sieve π(1000)=168, cross-checked against trial division for every n∈[2,1000]. Euclid construction k=1..6: N=∏pᵢ+1 leaves remainder 1 mod each pᵢ; smallest prime factor (trial division, primality re-verified) is new: 3, 7, 31, 211, 2311, 59 (30031=59·509). | Exact int |
| 000002 sqrt2 | Exhaustive: ∀q∈[1,5000], ∀p∈[1,⌊√2 q⌋+1]: p²≠2q² — 17,683,705 pairs, full double loop as specified (no shortcut). | Exact int |
| 000003 sum | Direct running total vs n(n+1)/2 for n=0..10000 (10,001 values). | Exact int |
| 000004 pythagoras | 1,225 Euclid triples (m≤50) + 1,200 origin right triangles + 288 translated (right angle at (1/3,2/5), (−2/7,1/4), (5/2,−3/2)). Right angle certified by exact Fraction dot product recomputed from coordinates (=0 required); distances recomputed from coordinates. Non-right control triangle must fail equality. Total 2,713. | Exact Fraction/int |
| 000005 fta | Every n∈[2,10000] factorised by (a) trial division by successive integers and (b) recursion on a sieve-built smallest-prime-factor table; identical factorisation required. Product reconstruction, per-factor primality (independent trial division), nondecreasing order all verified. | Exact int |
| 000006 euclid-lemma | 25 primes p<100 × a,b∈[0,199] = 1,000,000 combos; p\|ab ⟹ p\|a or p\|b, with 130,187 hits. Composite-6 control must violate the implication. | Exact int |
| 000007 bezout | Extended Euclid on all 90,601 pairs 0≤a,b≤300 (zeros incl., gcd(0,0)=0 convention): ax+by=g exact, g=`math.gcd` cross-check, g divides both. | Exact int |
| 000008 fermat | 95 primes p<500 × a∈[1,p−1] = 21,441 pairs: `pow(a,p−1,p)==1`. Modulus-15 control must fail (2¹⁴ mod 15=4). | Exact int |
| 000009 angle-sum | 780 triangles (integer family A=(0,0),B=(a,b),C=(c,d), a∈1..5,b∈0..3,c∈0..3,d∈1..5; plus halves/thirds family). Non-degeneracy certified exactly (cross≠0) before float conversion. Angles via atan2(\|cross\|,dot); max \|sum−π\| observed 4.441e-16, required <1e-9. | **Float**, tol 1e-9 rad |
| 000010 geom-sum | r∈{1/2,2/3,−1/3,5/4,−3/2}, n=0..60: term-by-term sum == (1−rⁿ)/(1−r) exactly (305 cases). | Exact Fraction |
| 000011 pigeonhole | Exhaustive: 4→3 (81), 5→4 (1,024), 6→5 (15,625) assignments — every one has a box with ≥2. Counting check: greedy one-per-box assignment of 101 items into 100 boxes exhausts all boxes. Sharpness: identity 100→100 has no collision. | Exact int |
| 000012 binomial | Polynomial multiplication (convolution with [1,1]) n=0..20 vs `math.comb`; Pascal recurrence verified on the computed coefficients (210 checks); numeric evaluation (x+y)ⁿ=ΣC(n,k)xᵏyⁿ⁻ᵏ for 5 (x,y) pairs × 21 n (105 evals). | Exact int |
| 000013 cantor | `not_applicable`, note verbatim per Gemini: "Transfinite set-theoretic statement — finite instance testing is not applicable; machine-checked constructively in L3 with zero axioms." No finite illustration run (deliberately — it would test a different statement). | n/a |
| 000014 harmonic | Exact Fraction Hₙ to n=1024. Each block (2ᵏ⁻¹,2ᵏ] ≥ 1/2 exactly (2ᵏ⁻¹ terms each ≥1/2ᵏ, termwise bound also asserted); H_{2ᵏ} ≥ 1+k/2 for k≤10; H₁₀₂₄≈7.5092 (decimal rendering of the exact fraction, labelled as such). | Exact Fraction |
| 000015 am-gm | Grid: all 256 distinct fractions p/q, 0≤p≤20, 1≤q≤20 → 65,536 ordered pairs. (a+b)²≥4ab exact; equality iff a=b (256 diagonal cases, strict elsewhere). Float √ cross-check (tol 1e-12) on same grid guards the squaring-equivalence direction. | Exact Fraction (+ labelled float cross-check) |
| 000016 ivt | Exact bisection, 80 iterations, sign change asserted every step, final width ==(b−a)/2⁸⁰ exactly: x²−2 on [0,2] (lo²<2<hi²), x³−x−1 on [1,2]. Float bisection cos(x)−x on [0,1]: 51 iterations to the double-precision fixed point 0.7390851332151607. Jump-function control: sign change persists, width 2⁻⁸⁰, yet f never 0. | Exact Fraction ×2; **float** ×1 |

## Self-test evidence (`--self-test`, exit 0, writes no JSON)

Correct variants pass; all three deliberately wrong variants are caught
with concrete counterexamples:

- sum with n(n−1)/2 → FAIL at n=1 (direct sum 1, formula 0)
- Fermat with exponent p instead of p−1 → FAIL at p=3, a=2 (2³ mod 3 = 2)
- pigeonhole claiming 4 items→4 boxes always collide → FAIL on
  assignment (0,1,2,3)

Non-pollution verified: `comp-checks-run.json` SHA-256 identical before
and after a self-test run (`17c9c9f7…` at that point in the session).

End-to-end fail path verified separately: a sabotaged copy of the script
(π(1000) expected value 168→169) run in /tmp exits 1, writes JSON with
`MN-THM-000001: fail` + counterexample, other 14 checks still pass. The
real files were not touched by that test.

All counts quoted in JSON details were independently recomputed with
fresh code (not importing the script): π(1000)=168, √2 pairs 17,683,705,
Euclid hits 130,187 / combos 1,000,000, Fermat pairs 21,441, AM-GM grid
256 values / 65,536 pairs, Pythagoras 1,225+1,200+288=2,713, triangles
780, H₁₀₂₄≈7.5092, Pascal checks 210, evaluations 105 — all match.

## Deviations / weakenings vs the brief

**None weakened.** Two additions beyond the brief, both strengthenings:
pigeonhole also exhausts 6→5 (15,625 assignments) on top of the specified
4→3, 5→4 and counting check; AM-GM adds a labelled float square-root
cross-check on top of the exact squared-form test. The √2 check uses the
full exhaustive double loop exactly as specified (17.7M pairs, ~1.6 s) —
no isqrt/set shortcut. Cantor: `not_applicable` only, no finite
illustration, per Gemini.

## Honest limits (what L5 does not do)

- **L5 tests instances; it proves nothing.** Every `note` in the JSON
  says so. Finite ranges are stated in every `detail`.
- Primes/√2/harmonic: the theorems themselves (infinitude, irrationality,
  divergence) are not finitely testable; L5 verifies the finite shadows
  (π(1000) + Euclid's construction; no small-denominator fraction squares
  to 2; block growth ≥1/2 per doubling for k≤10) and the notes say this.
- Angle-sum is floating point (tolerance 1e-9; observed max deviation
  4.4e-16). It can detect gross error, not certify exactness — exactness
  for this theorem lives in L1–L3.
- IVT bisection instances presuppose sign changes of *continuous*
  functions; the jump control shows bisection alone manufactures no root.
  The proof rests on completeness (L1–L3), as the note states.
- AM-GM tests the squared form; the equivalence to the √ form for
  a,b≥0 (both sides non-negative, squaring monotone) is stated in the
  note and cross-checked in float.
- Pythagoras tests right triangles from stated families; the general
  theorem (all right triangles, including irrational sides) is L1–L3
  territory. Coordinates are rational by construction so exactness holds.
- Ranges are finite and modest by design (runtime 3.25 s leaves large
  headroom; ranges could be raised in a later cycle without redesign —
  the only superlinear costs are √2's O(Q²) loop and AM-GM's O(V²) grid).

## Re-run instructions

```
python3 model/run_comp_checks.py             # real run -> comp-checks-run.json
python3 model/run_comp_checks.py --self-test # harness discrimination proof
```

After any edit to the script, re-run the real run so `script_sha256` in
the JSON re-pins to the new bytes; the generator's SHA-match rule makes a
stale JSON fail closed (L5 absent) rather than silently pass.

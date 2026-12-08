# Candidate theorem record — Tucker's theorem (the Lorenz attractor exists)

Prepared 8 Dec 2026 for MATHNET staging review. Not yet in the model.

## Statement (plain form)

For the Lorenz system
ẋ = σ(y−x), ẏ = x(ρ−z)−y, ż = xy−βz
at the classical parameters σ = 10, ρ = 28, β = 8/3, there exists a **robust
strange attractor**: a compact invariant attracting set that is chaotic
(sensitive dependence, with a dense orbit / singular-hyperbolic structure in
the geometric-model sense), persists under small perturbations of the
coefficients, and carries a unique SRB (Sinai–Ruelle–Bowen) measure whose
support is the attractor.

This settles **Smale's 14th problem** ("Do the properties of the Lorenz
attractor exhibit that of a strange attractor?").

## Sources (primary first)

1. W. Tucker, "A Rigorous ODE Solver and Smale's 14th Problem",
   *Foundations of Computational Mathematics* **2** (2002), 53–117.
   DOI 10.1007/s102080010018. Received 27 Jul 2000; final version 30 Jun 2001;
   communicated by S. Smale; published online 9 Oct 2001.
   Abstract (verbatim substance): presents an algorithm for rigorous ODE
   solutions based on partitioning + interval arithmetic with directed
   rounding; proves the Lorenz equations support a strange attractor as
   conjectured by Lorenz in 1963; proves robustness under small perturbations
   of the coefficients; proves a unique SRB measure supported on the
   attractor. Proof = normal-form theory + rigorous computations.
   Full text: https://www2.math.uu.se/~watuc425/main/rodes/JFoCM.pdf
2. W. Tucker, "The Lorenz attractor exists", *C. R. Acad. Sci. Paris* Sér. I
   Math. **328** (1999), no. 12, 1197–1202 (announcement; MathSciNet
   2001b:37051, FEATURED REVIEW — independent review confirming: robust
   strange attractor at α=10, β=28, γ=8/3 in that review's notation, unique
   SRB measure; proof via computer algorithm with rigorous error bounds +
   normal forms near the origin; PhD thesis under L. Carleson).
3. E. N. Lorenz, "Deterministic Nonperiodic Flow", *J. Atmos. Sci.* **20**
   (1963), 130–141 — the conjecture/observation being proved.
4. S. Smale, "Mathematical problems for the next century" (1998) — problem 14.
5. Corroboration: Wolfram MathWorld "Lorenz Attractor" (answered affirmatively
   by Tucker 2002; normal forms + validated interval arithmetic);
   Smale-problems status surveys list problem 14 as resolved by
   computer-assisted proof (Tucker 1999–2002).

## What exactly was proved — and how

- **Method:** a rigorous ODE solver. Phase space is partitioned; trajectories
  are enclosed with **interval arithmetic with directed rounding**
  (PROFIL/BIAS package; C++ programs; source code + initial data made
  available by the journal/author). A cross-section Σ ⊂ {z = ρ−1} transverse
  to the flow defines a first-return map P. The proof verifies, with rigorous
  bounds: (i) a region N ⊂ Σ with P(N) ⊂ N; (ii) a forward-invariant cone
  field for P; (iii) uniform expansion of vectors inside the cone field by
  DP. Near the origin equilibrium — where return times blow up and naive
  integration errors explode — **normal-form theory** handles the local
  passage analytically. Successful termination of the algorithm *is* the
  proof of existence.
- **Scope:** classical parameters exactly (σ=10, ρ=28, β=8/3), plus robustness
  (an open neighbourhood of coefficients). It does **not** prove anything
  about the real atmosphere; it proves the Lorenz *equations* have a genuine
  strange attractor — closing the 39-year gap between Lorenz's 1963 numerics
  and a theorem.
- **Acceptance:** peer-reviewed in the field's flagship foundations journal,
  communicated by Smale himself, featured MathSciNet review, universally
  cited as the resolution of Smale's 14th problem. No published refutation
  or gap is known to this reviewer. The proof is computer-assisted: its
  computational part is a validated-numerics certificate, not a
  human-readable line-by-line argument — this must be labelled honestly in
  the record (compare MATHNET's community-certified landmarks).

## Evidence layers (MATHNET six-layer assessment)

- **L1 Literature — PASS (strong).** Peer-reviewed primary paper (2002) +
  1999 announcement + featured independent MathSciNet review + two decades
  of unchallenged citation as Smale-14 resolution. Multiple independent
  parties (journal referees, MathSciNet reviewer, Smale as communicator).
- **L2 Structured proof — PASS with computer-assisted label.** Proof
  architecture is fully structured (trapping region → cross-section →
  return map → invariant cone field → uniform expansion → SRB measure;
  normal forms at the origin). The enclosure computations are algorithmic:
  L2 text must state plainly that the global part is discharged by a
  validated interval-arithmetic program whose successful termination
  certifies the inequalities.
- **L3 Lean — NOT AVAILABLE (honest gap).** No Lean/Mathlib formalisation of
  Tucker's theorem was found (searched 8 Dec 2026: Mathlib has no Lorenz
  attractor / strange-attractor existence result; no LeanEval-style
  comparator acceptance located). This is the blocking layer under
  MATHNET's current Established gate (L1+L2+L3).
- **L4 Independent re-verification — PARTIAL.** The result has been
  independently reviewed (MathSciNet featured review) and the method family
  (validated numerics for Lorenz-type systems) has been re-implemented and
  extended by other groups (e.g. rigorous Lorenz return-map computations in
  the CAPD tradition), but a bit-for-bit independent re-run of Tucker's
  original PROFIL/BIAS code as a MATHNET-style replay has not been
  performed here. Do not claim L4 replay.
- **L5 Computational — PASS (supporting, not proving).** MATHNET's own RK4
  integration (chaos visual, 8 Dec 2026): trajectories settle on the
  two-wing set; Benettin QR spectrum λ ≈ (0.906–0.908, ~0, −14.57),
  Σλ = −41/3 exactly (divergence check), Kaplan–Yorke D ≈ 2.06;
  10⁻⁸ twin pair reaches O(1) separation at t ≈ 20. These are consistency
  computations, explicitly *not* the proof.
- **L6 Challenge log — 0 open.** No published challenges to Tucker's result
  located. Historical caveat to record: the proof's acceptance rests partly
  on trust in interval-arithmetic software + hardware rounding — the
  standard, openly discussed epistemic status of computer-assisted proofs
  (cf. four-colour theorem debate). Record it; do not hide it.

## Admission recommendation

**Queue as a candidate; do NOT admit to Established yet.** The mathematics
is settled in the literature (L1/L2 are as strong as community-certified
landmarks), but MATHNET's gate requires L3. Options, in order of honesty:

1. **Hold in candidate queue** with this file as the evidence pack, labelled
   "proved (computer-assisted, peer-reviewed 2002); Lean formalisation
   absent". Revisit if a Lean formalisation or comparator acceptance
   appears. (Recommended now.)
2. If Jake later adopts a "community-certified computer-assisted proof"
   branch analogous to the RH/FLT/Poincaré branch, Tucker is the natural
   first admission under it — with the not-replayed boundary, the
   interval-arithmetic trust note, and L3 marked community-certified rather
   than locally type-checked. That is a policy decision for Jake, not an
   agent call.

Suggested record credits if admitted: Edward N. Lorenz (1963, system +
conjecture; numerical work with Ellen Fetter and Margaret Hamilton);
Warwick Tucker (1999–2002, proof); Stephen Smale (problem 14);
Lennart Carleson (thesis supervision, per MathSciNet review).

Key numbers for a future record (all computed in MATHNET's chaos build,
`results.json`): λ₁ ≈ 0.906 (QR dt=0.0025: 0.9058; dt=0.005: 0.9079;
two-trajectory: 0.9058–0.9079), λ₃ ≈ −14.57, D_KY ≈ 2.06,
Σλ = −13.6667 = −(σ+1+β) exact.

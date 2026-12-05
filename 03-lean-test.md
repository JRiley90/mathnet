# MATHNET — Lean 4 Test Record

**Project:** MATHNET (Global Mathematical Intelligence Network) — owner Jake Riley (UK)
**Spend:** £0 (no purchases, no publishing)
**Test date:** 2026-12-05, run ~16:35–16:43 UTC (4:35–4:43pm GMT)
**Tester:** Muse subagent (Banzai)

---

## VERDICT: ✅ LEAN RUNS

**Lean 4.36.0 runs in this Linux VM and verified four trivial core-Lean smoke-test theorems.**
Core-Lean verification succeeded with exit code 0 (see log in §2). A Mathlib
check was attempted but not completed in the available time (see §4) — that
does not change the verdict: a core-Lean proof is the accepted evidence that
Lean runs, per the task brief.

**Five evidence dimensions (Jake, 5 Dec 2026 ~4:39pm):** a theorem can be
mathematically established WITHOUT being Lean-verified. Lean verification is
one evidence dimension among five — (1) established proof in literature,
(2) peer-reviewed publication, (3) formal Lean verification,
(4) independent reproduction, (5) AI contribution — **not a gate for
inclusion**. The MATHNET prototype must therefore show Lean status
separately from established/peer-reviewed status. This test covers
dimension (3) only: it proves the tooling works, not that any particular
theorem is established.

---

## 1. Installation check

Lean was **already installed** via elan — no installer run, no credentials,
no payment, no account needed.

| Command | Result |
|---|---|
| `which lean lake elan` (default PATH) | NOT found — `~/.elan/bin` is not on the default PATH |
| `ls ~/.elan/bin` | `elan`, `lake`, `lean`, `lean-beam`, `lean-beam-mcp`, `leanc`, `leanchecker`, `leanmake`, `leanpkg` |
| `lean --version` (with `~/.elan/bin` on PATH) | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` |
| `lake --version` | `Lake version 5.0.0-src+611c117 (Lean version 4.36.0)` |
| `elan --version` | `elan 4.4.0 (3cc76985a 2026-11-18)` |
| `elan toolchain list` | `leanprover/lean4:v4.36.0` |

**Note for future runs:** Lean works only when `~/.elan/bin` is on PATH:
`export PATH="$HOME/.elan/bin:$PATH"`. The default shell PATH does not
include it. (The bare `elan default` call errors — it needs an explicit
toolchain argument, e.g. `elan default leanprover/lean4:v4.36.0`. Cosmetic;
does not affect running Lean.)

Environment: Linux htch-runtime 7.0.0-44-generic x86_64; 113 GB free disk.

---

## 2. Core-Lean verification (Mathlib-free) — ✅ PASSED

Test file: `~/workspace/commercial/mathnet/lean-test/Test.lean`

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

Command run (2026-12-05, 16:35:58 UTC — timestamp recorded in the run
metadata, not produced by any command shown below):

```
$ export PATH="$HOME/.elan/bin:$PATH"
$ lean Test.lean; echo "EXIT CODE: $?"
```

Full output (stdout only; the timestamp above is run metadata, not
program output):

```
two_plus_two : 2 + 2 = 4
three_dvd_twelve : 3 ∣ 12
EXIT CODE: 0
```

**Result: all four theorems type-checked and were accepted by the Lean
kernel. Exit code 0, no errors, no warnings.** This is a real kernel-checked
proof, not a simulation: `2 + 2 = 4` was proved by `rfl` (definitional
equality) and `3 ∣ 12` by `decide` (kernel-evaluated decision procedure).

---

## 3. Lake project build — ✅ PASSED

Project: `~/workspace/commercial/mathnet/lean-test/leantest/`
(`lake init leantest`, toolchain `leanprover/lean4:v4.36.0`)

Command run (2026-12-05 16:36:23 UTC):

```
$ lake build
```

Full output:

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

**Result: `lake build` completed successfully, exit code 0.**

---

## 4. Mathlib check — ⏳ ATTEMPTED, NOT COMPLETED IN AVAILABLE TIME

Network to GitHub confirmed live (2026-12-05 16:36 UTC):
`curl -sI https://github.com` → `HTTP/1.1 200 Connection Established`.

The `leantest` project's `lakefile.toml` was updated to require Mathlib
(`leanprover-community/mathlib`, rev `v4.36.0`) and `lake update` was started
at 16:36:36 UTC to fetch it. The command was still running after ~6.5 minutes
(it clones the full Mathlib repository plus dependencies — a large download)
with no output beyond the start timestamp. At 16:43 UTC the spec was frozen
(5 Dec 2026 ~4:42pm: "finish as it stands"), so the fetch was terminated
(SIGTERM) and the Mathlib check is recorded as **not completed — no Mathlib
lemma was verified, and none is claimed**.

This is NOT a Lean failure and NOT a blocker for the verdict: core-Lean
verification (§2) is the accepted evidence that Lean runs. The Mathlib
dependency fetch can be retried in a later session with a longer window
(`lake update` then `lake exe cache get`); the project files are left in
place at `~/workspace/commercial/mathnet/lean-test/leantest/` with the
Mathlib require already in `lakefile.toml`. Note the interrupted `lake update`
may have left a partial `.lake` directory — rerun `lake update` cleanly
(delete `.lake` first if it errors) before retrying.

---

## 5. Summary

| Item | Status |
|---|---|
| Lean installed | ✅ Yes — pre-installed via elan, no install needed, £0 |
| Lean version | **4.36.0** (commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release) |
| Lake version | 5.0.0-src+611c117 |
| elan version | 4.4.0 |
| Core-Lean proof verified | ✅ Yes — `2 + 2 = 4` (rfl), `3 ∣ 12` (decide), `a + b = b + a`, `1 + 2 + 3 = 6`; `lean Test.lean` exit 0 |
| Lake project build | ✅ Yes — 11/11 jobs, exit 0 |
| Mathlib lemma verified | ❌ Attempted, not completed (terminated at spec freeze) — fetch still running at spec freeze; NOT claimed (see §4; superseded for the four classical theorems by §6, 5 Dec 2026) |
| Blocked? | **No — nothing is BLOCKED.** Lean runs. Mathlib remains untested (open item, not a blocker) |

**Files:**
- Test record (this file): `~/workspace/commercial/mathnet/03-lean-test.md`
- Test file: `~/workspace/commercial/mathnet/lean-test/Test.lean`
- Lake project: `~/workspace/commercial/mathnet/lean-test/leantest/`

**Reproducibility:** from a fresh shell, run
`export PATH="$HOME/.elan/bin:$PATH"` then `lean
~/workspace/commercial/mathnet/lean-test/Test.lean` — expect exit code 0
and the two `#check` lines above.

---

## 6. Mathlib verification of the four classical theorems — ✅ ALL FOUR PASSED

**Date/time:** 2026-12-05; cache fetch 17:11:58–~17:16 UTC; first Lean check run
17:33:32 UTC; targeted `lake build` run 17:33:45 UTC. **Revised run (Gemini
cross-check fixes, §6.6–§6.7):** `lake env lean` 5 Dec 2026 ~17:46 UTC
(55.8 s wall, exit 0); targeted `lake build Leantest.VerifyClassics`
~17:47 UTC (exit 0, 4,709 jobs). Tester: Muse subagent
(Banzai). Spend: £0. No publishing, no spec/prototype changes.

**Mathlib revision (verified against `lake-manifest.json` in the leantest
project):** `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (input rev `v4.36.0`,
`leanprover-community/mathlib4`) — matches the rev given in the task brief.
Lean 4.36.0, Lake 5.0.0, elan 4.4.0 (as in §1).

**Verdict boundary (restated plainly, 5 Dec 2026, Gemini cross-check):**
"Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean
cache with exit 0 and standard axiom closure; upstream proofs not
recompiled from source." The run type-checked MATHNET's own
`VerifyClassics.lean` against 4,389 pre-built cached .olean files; it did
not re-verify Mathlib proofs from source. Axiom cleanliness is shown in
§6.7 (`#print axioms`: only propext, Classical.choice, Quot.sound — no
sorryAx). "DIMENSION 3 IS PRESENT" in the prototype means exactly this
bounded claim, and the prototype copy now says so in those words.

**File SHA-256 (revised VerifyClassics.lean, 5 Dec 2026 ~17:47 UTC):**
`ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`.

### 6.1 `lake exe cache get` — ✅ PASSED (exit 0)

Command (run in `~/workspace/commercial/mathnet/lean-test/leantest/`):

```
$ export PATH="$HOME/.elan/bin:$PATH"
$ lake exe cache get; echo "CACHE_EXIT: $?"
```

Full output, verbatim (head and tail; the middle is the per-file progress
counter running 1 → 4389, one line per file, e.g.
`Downloaded: 1 file(s) [attempted 1/4389 = 0%, 60 KB/s]` … `Downloaded:
4388 file(s) [attempted 4388/4389 = 99%, 50 KB/s]`):

```
2026-12-05 17:11:58 UTC
Current branch: HEAD
Using cache from origin: (some leanprover-community/mathlib4)
Decompressing 1 already-cached file(s) (4727 already decompressed)
Attempting to download 4389 file(s) from leanprover-community/mathlib4 cache at https://cache.mathlib.org/mathlib4-master
Downloaded: 4389 file(s) [attempted 4389/4389 = 100%, 50 KB/s]
Still decompressing downloaded files...
Decompressed 4389 file(s)
Decompressed 1 already-cached file(s)
Completed successfully in 221285 ms!
CACHE_EXIT: 0
```

Notes: the download was slow and bursty (tens of KB/s, 0–570 files per
~2-minute window) but completed without error. No Mathlib was compiled from
source; `.lake` was not deleted. Before the fetch, the four modules' import
closure (1,831 modules) already had most oleans present; the fetch filled
the rest.

### 6.2 VerifyClassics.lean — verbatim (REVISED 5 Dec 2026 ~17:45 UTC, Gemini cross-check)

File: `~/workspace/commercial/mathnet/lean-test/leantest/Leantest/VerifyClassics.lean`,
imported from `Leantest.lean` (`import Leantest.VerifyClassics`), so it is
part of the `Leantest` library. Each `example` is proved by `exact` applied
to the exact Mathlib declaration named in its comment, so the Lean kernel
must resolve and type-check that declaration for the file to compile.
SHA-256: `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`.

```lean
-- MATHNET Dimension 3 (strong path): Lean verification of four classical theorems
-- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
-- Each `example` below is proved by `exact` applied to the exact Mathlib
-- declaration named in the comment, so the Lean kernel must resolve and
-- type-check that declaration for the file to compile.
-- Boundary (recorded 5 Dec 2026, Gemini cross-check): this run type-checks
-- locally against the Mathlib v4.36.0 pre-built .olean cache (exit 0). It
-- does NOT recompile Mathlib proofs from source. Axiom cleanliness is
-- checked below with `#print axioms` (expected: only the standard axioms
-- propext, Classical.choice, Quot.sound).

-- Narrow imports: only the modules that declare the theorems used
-- (plus their transitive dependencies). `import Mathlib` was tried first
-- but loading the whole library's oleans on this VM was too slow
-- (>14 min, still loading); the verification below is identical in
-- strength — the kernel still checks each `example` against the exact
-- Mathlib declaration named in its comment.
import Mathlib.Data.Nat.PrimeFin
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle

open Finset

/-- 1. Infinitely many primes.
    Mathlib declaration: `Nat.infinite_setOfPred_prime`
    Source: Mathlib/Data/Nat/PrimeFin.lean, line 27 (verified 5 Dec 2026
    against rev fc4f59e; `Nat.infinite_setOf_prime` is a deprecated alias
    of it, line 30, since 2026-07-09.) -/
example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime

/-- 2. Irrationality of √2.
    Mathlib declaration: `irrational_sqrt_two`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 139 (verified
    5 Dec 2026 against rev fc4f59e). -/
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

/-- 3. Gauss sum, 1 + 2 + ... + n = n * (n + 1) / 2, direct form.
    Mathlib declaration: `Finset.sum_range_id`
    Source: Mathlib/Algebra/BigOperators/Intervals.lean, line 185 (verified
    5 Dec 2026 against rev fc4f59e). Applied at (n + 1) this is exactly
    ∑ i ∈ range (n+1), i = (n+1) * n / 2.
    (The doubled form `Finset.sum_range_id_mul_two`, same file line 175,
    states (∑ i ∈ range n, i) * 2 = n * (n - 1); it is NOT the /2 form.) -/
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 :=
  Finset.sum_range_id (n + 1)

/-- 4a. Pythagoras, geometric iff form: for three points in a real
    Euclidean affine space, the squared distance from p₁ to p₃ equals the
    sum of the squared distances p₁–p₂ and p₃–p₂ exactly when the angle
    at p₂ is a right angle (π/2).
    Mathlib declaration:
    `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
    Source: Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean,
    line 326 (verified 5 Dec 2026 against rev fc4f59e). -/
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) :
    dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

/-- 4b. Pythagoras, vector inner-product form (one-way): for orthogonal
    vectors x y, ‖x + y‖² = ‖x‖² + ‖y‖².
    Mathlib declaration: `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean, line 579
    (verified 5 Dec 2026 against rev fc4f59e; doc comment in Mathlib:
    "Pythagorean theorem, vector inner product form.")
    (Note: Mathlib states the hypothesis with the scoped notation `⟪x, y⟫`;
    that notation is scoped to Real/Complex inner-product spaces, so the
    hypothesis is written here as `inner 𝕜 x y = 0`, the same term.) -/
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    (x y : E) (h : inner 𝕜 x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ :=
  norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

-- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
#print axioms Nat.infinite_setOfPred_prime
#print axioms irrational_sqrt_two
#print axioms Finset.sum_range_id
#print axioms EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
#print axioms norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
```

### 6.3 Lean check — ✅ PASSED (exit 0) — REVISED RUN, 5 Dec 2026 ~17:46 UTC

Command (run in `~/workspace/commercial/mathnet/lean-test/leantest/`):

```
$ export PATH="$HOME/.elan/bin:$PATH"
$ lake env lean Leantest/VerifyClassics.lean; echo "LEAN_EXIT: $?"
```

Full terminal output, verbatim (stdout; stderr was empty; 55.8 s wall):

```
'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
LEAN_EXIT: 0
```

The five `#print axioms` lines are the axiom audit (§6.7): every declaration
depends only on the standard axioms propext, Classical.choice and
Quot.sound — no `sorryAx`, no custom axioms. Exit 0 with no errors and no
warnings: every `example` elaborated and was accepted by the Lean kernel.

Superseded run (kept for the record): the first §6 run, 17:33:32 UTC, also
exit 0, but the file then contained no `#print` commands, so its output was
silence plus `LEAN_EXIT: 0` only.

### 6.4 Cross-check: targeted `lake build` — ✅ PASSED (exit 0) — REVISED RUN, 5 Dec 2026 ~17:47 UTC

Command:

```
$ lake build Leantest.VerifyClassics; echo "LAKE_TARGET_EXIT: $?"
```

Full terminal output, verbatim (stdout; stderr was empty):

```
⚠ [4708/4709] Built Leantest.VerifyClassics (29s)
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Data.Nat.PrimeFin` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.NumberTheory.Real.Irrational` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Algebra.BigOperators.Intervals` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Analysis.InnerProductSpace.Basic` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
info: Leantest/VerifyClassics.lean:78:0: 'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Leantest/VerifyClassics.lean:79:0: 'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Leantest/VerifyClassics.lean:80:0: 'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Leantest/VerifyClassics.lean:81:0: 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Leantest/VerifyClassics.lean:82:0: 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [4709/4709] Ran Leantest.VerifyClassics:irArts
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Data.Nat.PrimeFin` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.NumberTheory.Real.Irrational` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Algebra.BigOperators.Intervals` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Analysis.InnerProductSpace.Basic` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
warning: Leantest/VerifyClassics.lean: imports `Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
Build completed successfully (4709 jobs).
LAKE_TARGET_EXIT: 0
```

The five warnings are a benign advisory (Mathlib is "designed for use with
the module system"; Lake suggests adding `module` to the file). They are
not errors and do not affect verification. The `info:` lines repeat the
§6.7 axiom audit. (Superseded first run, 17:33:45 UTC: 4,335 jobs, exit 0,
four import warnings — the Geometry import adds the fifth.)

### 6.5 Verdict per theorem — ALL FOUR ✅ PASS (revised 5 Dec 2026)

| # | Theorem | Exact Mathlib declaration used | Mathlib source (in `.lake/packages/mathlib/`, rev fc4f59e) | Verdict |
|---|---|---|---|---|
| 1 | Infinitely many primes | `Nat.infinite_setOfPred_prime` : `{ p \| Prime p }.Infinite` | `Mathlib/Data/Nat/PrimeFin.lean:27` | ✅ PASS |
| 2 | Irrationality of √2 | `irrational_sqrt_two` : `Irrational (√2)` | `Mathlib/NumberTheory/Real/Irrational.lean:139` | ✅ PASS |
| 3 | Sum 1..n = n(n+1)/2 (direct form: `∑ i ∈ range (n+1), i = (n+1) * n / 2`) | `Finset.sum_range_id` | `Mathlib/Algebra/BigOperators/Intervals.lean:185` | ✅ PASS |
| 4 | Pythagoras (geometric iff, three points in a real Euclidean space; vector inner-product form also checked) | `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two` + `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero` | `Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326` + `Mathlib/Analysis/InnerProductSpace/Basic.lean:579` | ✅ PASS |

Notes on the choices (all established by live reads of the Mathlib source
on disk, not from memory):

- **Primes:** the task brief suggested `Nat.infinite_setOf_prime`. That
  name exists but only as a **deprecated alias** (since 2026-07-09) of
  `Nat.infinite_setOfPred_prime` (`Mathlib/Data/Nat/PrimeFin.lean:30`:
  `@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime :=
  infinite_setOfPred_prime`). The current name was used to avoid a
  deprecation warning.
- **Pythagoras (corrected 5 Dec 2026, Gemini cross-check Flaw 1):** the
  first §6 run checked only the inner-product vector form
  (`norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`), while the
  prototype's Dimension-3 copy described the geometric iff on three points
  — a mismatch. The revised file checks the geometric iff
  (`EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`,
  RightAngle.lean:326; doc comment: "Pythagorean theorem, if-and-only-if
  angle-at-point form") AND keeps the inner-product form as a second
  example, labelled as the vector form. No theorem in Mathlib is named
  "Pythagoras" (a case-insensitive search of the whole Mathlib tree for
  `pythagoras` returns nothing). The prototype copy was corrected to match
  the theorems actually checked, in a real Euclidean space (not "plane").
- **Gauss sum (corrected 5 Dec 2026, Gemini cross-check Flaw 5):**
  `Finset.sum_range_id_mul_two` (n) states
  `(∑ i ∈ range n, i) * 2 = n * (n - 1)`; applied at (n + 1) it gives the
  doubled form 2·∑ = n(n+1), NOT n(n+1)/2. The revised file uses
  `Finset.sum_range_id` (n + 1) (`∑ i ∈ range n, i = n * (n - 1) / 2`,
  Intervals.lean:185), which is the direct /2 form. The prototype sum
  record was updated consistently.

### 6.6 Line-number verification (5 Dec 2026 ~17:45 UTC, Gemini cross-check)

Every declaration line number was checked by live `grep -n` against
`.lake/packages/mathlib/` at the pinned rev
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (confirmed by
`git rev-parse HEAD` in `.lake/packages/mathlib/`):

| Declaration | File | Line (verified) |
|---|---|---|
| `Nat.infinite_setOfPred_prime` | `Mathlib/Data/Nat/PrimeFin.lean` | 27 ✅ (alias `infinite_setOf_prime` at 30 ✅) |
| `irrational_sqrt_two` | `Mathlib/NumberTheory/Real/Irrational.lean` | 139 ✅ |
| `Finset.sum_range_id_mul_two` | `Mathlib/Algebra/BigOperators/Intervals.lean` | 175 ✅ |
| `Finset.sum_range_id` | `Mathlib/Algebra/BigOperators/Intervals.lean` | 185 ✅ |
| `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero` | `Mathlib/Analysis/InnerProductSpace/Basic.lean` | 579 ✅ |
| `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two` | `Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean` | 326 ✅ |

Only Intervals.lean:175 had been verified directly by Gemini; the other
five line numbers were verified live by Muse in this fix job. All six
match the numbers recorded in §6.2/§6.5.

### 6.7 Axiom audit (5 Dec 2026 ~17:46 UTC, Gemini cross-check Flaw 3)

`#print axioms` output from the §6.3 run (verbatim):

```
'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Every declaration depends only on the standard axioms propext,
Classical.choice and Quot.sound. **No `sorryAx`, no custom axioms.** This
is the evidence that the type-check in §6.3 is not hiding an admitted
proof. It does not change the boundary in §6: upstream Mathlib proofs
were still not recompiled from source — the .olean cache was trusted for
the upstream proofs, and the axiom audit only shows the declarations used
carry no hidden axioms.

**Sources that informed the theorem choices:** none from arXiv, AI papers
or external docs. Every declaration name was found by direct `grep` of the
Mathlib source files on disk in `.lake/packages/mathlib/` and confirmed by
the live compile runs above. Gemini's independent draft
(`workspace/browser_downloads/sess-2269241812/browser-download-20261205T174409.990964225Z-0-gemini-code-1796492650852.txt`)
supplied the Geometry iff form and the `Finset.sum_range_id` form used in
the revised file — both were compiled live by Muse in this job (exit 0),
not taken on trust. No paper claim is presented as a verified result; the
only evidence claimed is the two exit-0 runs in §6.3–§6.4.

**Attempts that did NOT succeed (recorded honestly):**

1. First run used `import Mathlib` (whole library). It was killed after
   >14 minutes still loading oleans — the VM is CPU-throttled (the `lean`
   process accrued only ~48 s CPU in ~12 min wall time). The file was then
   changed to the four narrow imports in §6.2; the verification is
   identical in strength (same four declarations, same kernel checks).
2. First narrow-import run exited 1 with a single error:
   `Leantest/VerifyClassics.lean:44:19: error: expected token` — the
   `⟪x, y⟫` notation is scoped (`scoped[RealInnerProductSpace]` /
   `scoped[ComplexInnerProductSpace]`, `Mathlib/Analysis/InnerProductSpace/Defs.lean:94,97`)
   and not active for general `𝕜`. Fixed by writing the hypothesis as
   `inner 𝕜 x y = 0` (same term; `inner` is root-exported,
   `Defs.lean:84-86`). The first three examples already elaborated
   without error in that run; the rerun in §6.3 passed cleanly.
3. Full `lake build` (default targets, including the `leantest` exe) was
   started and killed at 18,270/27,379 jobs: it was compiling C object
   files for all of Mathlib/Batteries to link the executable, which is not
   needed to verify the file. The targeted `lake build
   Leantest.VerifyClassics` in §6.4 was used instead (exit 0).

**Overall verdict (restated, 5 Dec 2026): ✅ DIMENSION 3 (Lean
verification) IS PRESENT for all four classical theorems — within the
boundary stated at the top of §6:** "Type-checked locally against Mathlib
v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom
closure; upstream proofs not recompiled from source." No downgrade is
needed — the fallback in the task brief (downgrade Dimension 3 from
present to unverified in the prototype) does **not** apply. The prototype
copy was corrected to state the same boundary (see audit §18).

**Files:**
- Verification file: `~/workspace/commercial/mathnet/lean-test/leantest/Leantest/VerifyClassics.lean` (SHA-256 `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`)
- Library root importing it: `~/workspace/commercial/mathnet/lean-test/leantest/Leantest.lean`
- This record: `~/workspace/commercial/mathnet/03-lean-test.md` (§6)

**Reproducibility:** from a fresh shell in the leantest project, run
`export PATH="$HOME/.elan/bin:$PATH"` then `lake env lean
Leantest/VerifyClassics.lean` — expect exit code 0 and the five
`#print axioms` lines above (the Mathlib cache must already be fetched; if
not, run `lake exe cache get` first).

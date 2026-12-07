"""NQE 8.5 sharpened constant — INDEPENDENT exact recomputation (7 Dec 2026).

Fresh implementation (does not reuse sharpen_cd.py). Exact arithmetic throughout
(sympy radicals + Fractions):
  C1. M'_d = max_j (-j + (d-1) sqrt(N j (N+1-j)))/(N+1), N = d^2-1, d = 2..8:
      exact j-maximum determined by exact comparisons (squaring, no floats);
      argmax recorded; manuscript's stated exact values checked
      (d=2: 1/2 j=1; d=3: (8 sqrt10 - 4)/9 j=4; d=4: ~5.3264 j=7).
  C2. Clean form M'_clean = (d-1) sqrt(N)/2 >= M'_exact (exact inequality).
  C3. tau_d exact Fractions (d=2..8) vs manuscript (2, 29/9, 4, 118/25, 47/9, 279/49, 6).
  C4. Table 2: exact C_d (clean and exact-j forms) as radical expressions;
      decimal values to 6dp; manuscript's printed 2dp values checked for
      rounding direction: a printed "C_d <= x.xx" is valid only if x.xx >= exact.
      Any printed value below the exact value is logged as a discrepancy.
  C5. Part IV (8.1) values: (1+M) + (1+2M) ceil(2 log2 d), M = (d^2-1)(d-1):
      18, 149, 410, 1062, 2282, 3751, 5740 for d=2..8.
  C6. Random ball sampling (fresh seed): S_- vs M'_d bound, d=2..5, 20000 pts each;
      worst sampled S_- recorded (manuscript reported d=3 worst 2.3336, d=2 0.4985).
  C7. Symbolic re-derivation: S_- = (-j - (N/r)<x-c,U>)/(N+1) from the barycentric
      formula; ||U||^2 = j(N+1-j)/N; (N/r)R = N(d-1); clean-form step
      sqrt(j(N+1-j)) <= (N+1)/2 (AM-GM, exact).
Exit code 0 iff all exact checks pass (rounding discrepancies are reported, and
count as failures of the printed table, not of the theorem).
"""
import math
import sys
from fractions import Fraction

import numpy as np
import sympy as sp

SEED = 20261209
rng = np.random.default_rng(SEED)
FAIL = []
DISCREPANCIES = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def tau(n):
    if n <= 1:
        return Fraction(0)
    L = n.bit_length() - 1
    return Fraction(L) + Fraction(2 * n - 2 ** (L + 1), n)


def mprime_j(d, j):
    """Exact sympy value of (-j + (d-1) sqrt(N j (N+1-j)))/(N+1)."""
    N = d * d - 1
    return (-j + (d - 1) * sp.sqrt(N * j * (N + 1 - j))) / (N + 1)


print("== C7: symbolic re-derivation ==")
# S_- formula: alpha_k = (1 + (N/r) g_k)/(N+1), g_k = <x-c, u_k>;
# sum over Neg: sum alpha_k = (j + (N/r) <x-c, U>)/(N+1); S_- = -that.
N, r, j, gU = sp.symbols("N r j gU", real=True)
Sminus = -(j + (N / r) * gU) / (N + 1)
check("C7 S_- = (-j - (N/r)<x-c,U>)/(N+1)", sp.simplify(Sminus - (-j - (N / r) * gU) / (N + 1)) == 0)
# ||U||^2: j diagonal 1s + j(j-1) off-diag (-1/N)
check("C7 ||U||^2 = j(N+1-j)/N",
      sp.simplify(j + j * (j - 1) * (-1 / N) - j * (N + 1 - j) / N) == 0)
# (N/r) R = N (d-1) given R/r = d-1: R = (d-1) r
d = sp.symbols("d", positive=True)
check("C7 (N/r)R = N(d-1)", sp.simplify((N / r) * ((d - 1) * r) - N * (d - 1)) == 0)
# clean-form step: sqrt(j(N+1-j)) <= (N+1)/2  <=>  4j(N+1-j) <= (N+1)^2  <=>  (2j-N-1)^2 >= 0
check("C7 AM-GM step (2j-N-1)^2 >= 0 identity",
      sp.expand((N + 1) ** 2 - 4 * j * (N + 1 - j) - (2 * j - N - 1) ** 2) == 0)
# bound chain: S_- <= (-j + (d-1) sqrt(N j (N+1-j)))/(N+1):
# (N/r) R ||U|| = N(d-1) sqrt(j(N+1-j)/N) = (d-1) sqrt(N j (N+1-j))
Np, jp = sp.symbols("N j", positive=True)
lhs = Np * (d - 1) * sp.sqrt(jp * (Np + 1 - jp) / Np)
rhs = (d - 1) * sp.sqrt(Np * jp * (Np + 1 - jp))
check("C7 (N/r)R||U|| = (d-1)sqrt(Nj(N+1-j))",
      sp.simplify(sp.powdenest(lhs - rhs, force=True)) == 0
      and sp.simplify(lhs**2 - rhs**2) == 0)

print("== C1: exact j-maxima ==")
manuscript_exact = {2: (sp.Rational(1, 2), 1), 3: ((8 * sp.sqrt(10) - 4) / 9, 4), 4: (None, 7)}
exact_Mp = {}
for d in range(2, 9):
    N = d * d - 1
    vals = [(j, mprime_j(d, j)) for j in range(N + 1)]
    # exact max: compare pairwise via sympy (exact sign determination)
    best_j, best_v = 0, vals[0][1]
    for j, v in vals[1:]:
        if sp.simplify(v - best_v) > 0:
            best_j, best_v = j, v
    exact_Mp[d] = (best_v, best_j)
    detail = f"M'_{d} = {sp.simplify(best_v)} ≈ {float(best_v):.6f} at j={best_j}"
    if d in manuscript_exact and manuscript_exact[d][0] is not None:
        mv, mj = manuscript_exact[d]
        ok = sp.simplify(best_v - mv) == 0 and best_j == mj
        check(f"C1 d={d} matches manuscript exact value", ok, detail)
    elif d == 4:
        ok = best_j == 7 and abs(float(best_v) - 5.3264) < 5e-5
        check("C1 d=4 matches manuscript (~5.3264, j=7)", ok, detail)
    else:
        check(f"C1 d={d} exact maximum computed", True, detail)

print("== C2: clean form >= exact form ==")
for d in range(2, 9):
    N = d * d - 1
    clean = (d - 1) * sp.sqrt(N) / 2
    diff = sp.simplify(clean - exact_Mp[d][0])
    check(f"C2 d={d}", diff >= 0, f"clean {float(clean):.6f} >= exact {float(exact_Mp[d][0]):.6f}")

print("== C3: tau_d ==")
manuscript_tau = {2: Fraction(2), 3: Fraction(29, 9), 4: Fraction(4), 5: Fraction(118, 25),
                  6: Fraction(47, 9), 7: Fraction(279, 49), 8: Fraction(6)}
check("C3 tau_d d=2..8", all(tau(d * d) == manuscript_tau[d] for d in range(2, 9)),
      ", ".join(f"tau_{d}={tau(d*d)}" for d in range(2, 9)))

print("== C4: Table 2 exact recomputation + rounding direction ==")
# manuscript printed values: (clean, exact-j, part IV)
printed = {
    2: (7.33, 5.50, 18), 3: (25.28, 21.84, 149), 4: (57.29, 52.94, 410),
    5: (108.01, 102.92, 1062), 6: (175.49, 169.82, 2282), 7: (264.17, 258.05, 3751),
    8: (368.15, 361.67, 5740),
}
for d in range(2, 9):
    N = d * d - 1
    t = tau(N + 1)
    Mp_clean = (d - 1) * sp.sqrt(N) / 2
    Mp_exact = exact_Mp[d][0]
    C_clean = (1 + Mp_clean) + (1 + 2 * Mp_clean) * sp.Rational(t.numerator, t.denominator)
    C_exact = (1 + Mp_exact) + (1 + 2 * Mp_exact) * sp.Rational(t.numerator, t.denominator)
    M_old = N * (d - 1)
    C_old = (1 + M_old) + (1 + 2 * M_old) * math.ceil(2 * math.log2(d))
    pc, pe, po = printed[d]
    print(f"  d={d}: C_clean exact {sp.simplify(C_clean)} = {float(C_clean):.6f} (printed {pc}); "
          f"C_exactj = {float(C_exact):.6f} (printed {pe}); Part IV = {C_old} (printed {po})")
    check(f"C4 d={d} Part IV value", C_old == po)
    for label, exact_val, printed_val in [("clean", C_clean, pc), ("exact-j", C_exact, pe)]:
        ev = float(exact_val)
        if printed_val + 1e-12 >= ev:
            check(f"C4 d={d} {label} printed {printed_val} is a valid upper bound", True,
                  f"exact {ev:.6f}")
        else:
            DISCREPANCIES.append(
                f"d={d} {label}: printed C_d <= {printed_val} but exact value is {ev:.6f} "
                f"(printed value is {ev - printed_val:.6f} BELOW the true constant — rounding down)"
            )
            check(f"C4 d={d} {label} printed {printed_val} is a valid upper bound", False,
                  f"exact {ev:.6f} EXCEEDS printed value")

print("== C6: random ball sampling vs M'_d (fresh seed) ==")
for d in [2, 3, 4, 5]:
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    R = math.sqrt((d - 1) / d)
    # simplex coords in R^N
    W = np.eye(N + 1) - np.ones((N + 1, N + 1)) / (N + 1)
    W = W * math.sqrt((N + 1) / N)
    _, _, Vt = np.linalg.svd(W)
    coords = W @ Vt[:N].T
    Mp = float(exact_Mp[d][0])
    worst = 0.0
    for _ in range(20000):
        z = rng.normal(size=N)
        z *= R * rng.uniform(0, 1) ** (1 / N) / np.linalg.norm(z)
        alpha = (1 + (N / r) * (coords @ z)) / (N + 1)
        worst = max(worst, float(np.sum(np.abs(alpha[alpha < 0]))))
    check(f"C6 ball sampling d={d}", worst <= Mp + 1e-9, f"worst S_- {worst:.4f} vs M' {Mp:.4f}")

print()
print("DISCREPANCIES (printed-table rounding):")
for s in DISCREPANCIES:
    print("  -", s)
if not DISCREPANCIES:
    print("  none")
print(f"seed={SEED}; failures: {FAIL if FAIL else 'none'}")
sys.exit(1 if FAIL else 0)

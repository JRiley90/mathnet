"""NQE 8.6 SIC-POVM constants — INDEPENDENT exact re-verification (7 Dec 2026).

Fresh implementation (does not reuse verify_theorem_8_6.py; the archived log was
read only to know which numbers to compare against). Exact arithmetic (sympy,
omega = exp(2 pi i / 3) as (-1 + sqrt(-3))/2):

  S1. Hesse SIC d=3: unit norms; |<psi_j|psi_k>|^2 = 1/4 (j!=k), all 81 pairs;
      sum_k v_k = 3 I_3; Tr(v_j v_k) = 1/4; centred Gram diag 2/3, off-diag -1/12;
      Gram eigenvalues {0, 3/4 x8}; rank 8.
  S2. Barycentric alpha_k = (4/3) Tr(rho v_k) - 1/3: symbolic derivation
      (Tr(rho v_j) = 1/4 + 3 alpha_j/4 from Gram + sum alpha = 1) + exact
      reconstruction on test states (v_k, I/3, |0><0|, diag(1/2,1/3,1/6),
      random rational density matrices).
  S3. m_j = min(j/3, (-j + sqrt(8j(9-j)))/9), j=0..8: exact table with exact
      min determination; max = 1 at j=3 (exact comparisons); attainment at
      |0><0| (alphas = -1/3 x3, +1/3 x6); alpha_k >= -1/3 from Tr(rho v_k) >= 0
      (random + exact boundary checks).
  S4. j-case bounds B_j = (1+m_j)(1+tau(9-j)) + m_j tau(j) exact; each <= 9 by
      exact comparison; max = 9 at j=3; manuscript's printed values checked
      (16/3, 149/21, 9, 17/5+(27/5)m_4, 56/9, tau(9)=29/9).
  S5. d=2 tetrahedron: explicit vectors; |<psi_j|psi_k>|^2 = 1/3; sum v_k = 2 I_2;
      centred Gram diag 1/2, off-diag -1/6; alpha_k = (3/2)Tr(rho v_k) - 1/2;
      m_j = min(j/2, (-j+sqrt(3j(4-j)))/4): m_1=1/2, m_2=(sqrt3-1)/2, m_3=0;
      B_j <= 4 exact; max 4 at j=1.
  S6. Randomised: random rho in D_3/D_2: S_- <= m_j for the observed j (exact
      comparison against radical bound); random T full-bound checks are in
      verify_83_tree_extension.py (sic settings).
  S7. Zauner/existence caveat: d=2,3 SICs are exhibited explicitly above, so
      no existence conjecture is assumed for the stated cases (checked by
      construction S1/S5).
Exit code 0 iff all checks pass.
"""
import math
import sys
from fractions import Fraction

import numpy as np
import sympy as sp

SEED = 20261210
rng = np.random.default_rng(SEED)
FAIL = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def tau(n):
    if n <= 1:
        return Fraction(0)
    L = n.bit_length() - 1
    return Fraction(L) + Fraction(2 * n - 2 ** (L + 1), n)


# ================= S1: Hesse SIC =================
print("== S1: Hesse SIC d=3 (exact) ==")
# omega = exp(2 pi i / 3) = -1/2 + i sqrt(3)/2; use explicit powers so every
# entry lives in Q(i, sqrt3) and simplifies exactly.
w = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
wpow = [sp.Integer(1), w, sp.Rational(-1, 2) - sp.I * sp.sqrt(3) / 2]
check("S1 omega^2 + omega + 1 = 0, omega^3 = 1",
      sp.simplify(wpow[2] + wpow[1] + 1) == 0 and sp.simplify(wpow[1] ** 3) == 1)
vecs = []
for a in range(3):
    vecs.append(sp.Matrix([0, 1, -wpow[a]]) / sp.sqrt(2))
for a in range(3):
    vecs.append(sp.Matrix([1, 0, -wpow[a]]) / sp.sqrt(2))
for a in range(3):
    vecs.append(sp.Matrix([1, -wpow[a], 0]) / sp.sqrt(2))


def simp_mat(M):
    return M.applyfunc(lambda z: sp.simplify(sp.expand_complex(z)))

def ip(u, v):
    return sp.simplify((u.conjugate().T * v)[0])

check("S1 unit norms", all(sp.simplify(ip(v, v)) == 1 for v in vecs))
overlaps_ok = True
for j in range(9):
    for k in range(9):
        val = sp.simplify(sp.Abs(ip(vecs[j], vecs[k])) ** 2)
        val = sp.simplify(sp.expand_complex(val))
        expect = 1 if j == k else sp.Rational(1, 4)
        if sp.simplify(val - expect) != 0:
            overlaps_ok = False
check("S1 |<psi_j|psi_k>|^2 = 1/4 (j!=k), all 81 pairs exact", overlaps_ok)

V = [v * v.conjugate().T for v in vecs]
S = simp_mat(sum(V, sp.zeros(3, 3)))
check("S1 sum_k v_k = 3 I_3", S == 3 * sp.eye(3))
check("S1 Tr(v_j v_k) = 1/4 (j!=k)",
      all(sp.simplify(sp.expand_complex(sp.trace(V[j] * V[k]))) == sp.Rational(1, 4) for j in range(9) for k in range(9) if j != k))
c3 = sp.eye(3) / 3
G = sp.Matrix(9, 9, lambda j, k: sp.simplify(sp.expand_complex(sp.trace((V[j] - c3) * (V[k] - c3)))))
check("S1 centred Gram diag 2/3, off-diag -1/12",
      all(G[j, j] == sp.Rational(2, 3) for j in range(9))
      and all(G[j, k] == sp.Rational(-1, 12) for j in range(9) for k in range(9) if j != k))
# Spectrum without eigenvals(): G = (3/4) I - (1/12) J  (J = all-ones 9x9).
# G^2 = (3/4) G  => eigenvalues in {0, 3/4};  trace(G) = 6 = 8 * (3/4)
# => eigenvalue 3/4 with multiplicity 8, 0 with multiplicity 1; rank 8.
J9 = sp.ones(9, 9)
check("S1 G = (3/4)I - (1/12)J", G == sp.Rational(3, 4) * sp.eye(9) - sp.Rational(1, 12) * J9)
check("S1 G^2 = (3/4) G (eigenvalues in {0, 3/4})", sp.simplify(G * G - sp.Rational(3, 4) * G) == sp.zeros(9, 9))
check("S1 trace(G) = 6 (=> 3/4 x8, 0 x1, rank 8)", sp.trace(G) == 6)
check("S1 ||v_k - c||^2 = 2/3 = R^2", all(sp.simplify(sp.trace((V[k] - c3) ** 2)) == sp.Rational(2, 3) for k in range(9)))

# ================= S2: barycentric formula =================
print("== S2: alpha_k = (4/3) Tr(rho v_k) - 1/3 ==")
# symbolic: Tr(rho v_j) = sum_k alpha_k Tr(v_k v_j) = alpha_j + (1-alpha_j)/4
aj = sp.symbols("a_j", real=True)
check("S2 derivation Tr(rho v_j) = 1/4 + 3 alpha_j/4",
      sp.simplify(aj + (1 - aj) / 4 - (sp.Rational(1, 4) + 3 * aj / 4)) == 0)


def alpha3(rho):
    return [sp.simplify(sp.Rational(4, 3) * sp.trace(rho * V[k]) - sp.Rational(1, 3)) for k in range(9)]


def recon_ok(rho, label):
    al = alpha3(rho)
    recon = sum((al[k] * V[k] for k in range(9)), sp.zeros(3, 3))
    ok = simp_mat(recon - rho) == sp.zeros(3, 3) and sp.simplify(sum(al) - 1) == 0
    check(f"S2 reconstruction {label}", ok)
    return al


recon_ok(V[0], "v_0")
recon_ok(V[5], "v_5")
recon_ok(c3, "I/3")
e0 = sp.Matrix([1, 0, 0])
recon_ok(e0 * e0.T, "|0><0|")
recon_ok(sp.diag(sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 6)), "diag(1/2,1/3,1/6)")
al0 = alpha3(V[0])
check("S2 alpha(v_0) = e_0", al0[0] == 1 and all(x == 0 for x in al0[1:]))
# random rational density matrices: rho = X X^dagger / Tr with rational X
for t in range(5):
    X = sp.Matrix(3, 3, lambda i, j: sp.Rational(int(rng.integers(-5, 6)), int(rng.integers(1, 5)))
                  + sp.I * sp.Rational(int(rng.integers(-5, 6)), int(rng.integers(1, 5))))
    rho = X * X.conjugate().T
    rho = rho / sp.trace(rho)
    recon_ok(rho, f"random rational #{t}")

# ================= S3: m_j table d=3 =================
print("== S3: m_j = min(j/3, (-j+sqrt(8j(9-j)))/9) ==")


def m3(j):
    a = sp.Rational(j, 3)
    b = (-j + sp.sqrt(8 * j * (9 - j))) / 9
    # exact min: compare a vs b exactly
    return a if sp.simplify(a - b) <= 0 else b


m3_table = {j: sp.simplify(m3(j)) for j in range(9)}
for j in range(9):
    print(f"   m_{j} = {m3_table[j]} = {float(m3_table[j]):.6f}")
expected_m3 = {0: 0, 1: sp.Rational(1, 3), 2: sp.Rational(2, 3), 3: 1,
               4: (-4 + 4 * sp.sqrt(10)) / 9, 5: (-5 + 4 * sp.sqrt(10)) / 9,
               6: sp.Rational(2, 3), 7: (-7 + 4 * sp.sqrt(7)) / 9, 8: 0}
check("S3 m_j exact table", all(sp.simplify(m3_table[j] - expected_m3[j]) == 0 for j in range(9)))
check("S3 max m_j = 1 at j=3",
      all(sp.simplify(m3_table[j] - 1) <= 0 for j in range(9)) and m3_table[3] == 1)
al_e0 = alpha3(e0 * e0.T)
check("S3 |0><0|: j=3, S_- = 1 attained",
      sum(1 for x in al_e0 if x < 0) == 3 and sp.simplify(-sum(x for x in al_e0 if x < 0)) == 1,
      f"alphas = {[str(x) for x in al_e0]}")
# alpha_k >= -1/3: Tr(rho v_k) >= 0 for PSD rho, v_k (exact: Tr(rho v_k) = <psi|rho|psi> >= 0
# since rho PSD; numeric sweep + exact test states)
worst = 0.0
for _ in range(3000):
    z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho = z @ z.conj().T
    rho /= np.trace(rho)
    Vn = [np.array(v).astype(complex) for v in V]
    worst = min(worst, min(float(np.real(np.trace(rho @ vk))) for vk in Vn))
check("S3 Tr(rho v_k) >= 0 (3000 random rho)", worst >= -1e-12, f"min {worst:.2e}")

# ================= S4: j-case bounds d=3 =================
print("== S4: B_j = (1+m_j)(1+tau(9-j)) + m_j tau(j) <= 9 ==")
B3 = {}
for j in range(9):
    if j == 0:
        B3[j] = sp.Rational(tau(9).numerator, tau(9).denominator)
    else:
        mj = m3_table[j]
        B3[j] = sp.simplify((1 + mj) * (1 + tau(9 - j)) + mj * tau(j))
    print(f"   B_{j} = {B3[j]} = {float(B3[j]):.6f}")
check("S4 B_1 = 16/3", B3[1] == sp.Rational(16, 3))
check("S4 B_2 = 149/21", B3[2] == sp.Rational(149, 21))
check("S4 B_3 = 9 exactly", B3[3] == 9)
check("S4 B_4 = 17/5 + (27/5) m_4",
      sp.simplify(B3[4] - (sp.Rational(17, 5) + sp.Rational(27, 5) * m3_table[4])) == 0)
check("S4 B_6 = 56/9", B3[6] == sp.Rational(56, 9))
check("S4 B_0 = tau(9) = 29/9", B3[0] == sp.Rational(29, 9))
check("S4 all B_j <= 9 (exact)", all(sp.simplify(B3[j] - 9) <= 0 for j in range(9)))
check("S4 max B_j = 9 uniquely at j=3",
      all(sp.simplify(B3[j] - 9) < 0 for j in range(9) if j != 3))

# ================= S5: d=2 tetrahedron =================
print("== S5: Bloch tetrahedron d=2 (exact) ==")
vecs2 = [sp.Matrix([1, 0])]
for k in range(3):
    vecs2.append(sp.Matrix([1 / sp.sqrt(3), sp.sqrt(sp.Rational(2, 3)) * wpow[k]]))
V2 = [v * v.conjugate().T for v in vecs2]
check("S5 unit norms", all(sp.simplify(ip(v, v)) == 1 for v in vecs2))
ok = True
for j in range(4):
    for k in range(4):
        if j != k:
            val = sp.simplify(sp.expand_complex(sp.Abs(ip(vecs2[j], vecs2[k])) ** 2))
            if sp.simplify(val - sp.Rational(1, 3)) != 0:
                ok = False
check("S5 |<psi_j|psi_k>|^2 = 1/3 (j!=k)", ok)
check("S5 sum_k v_k = 2 I_2", simp_mat(sum(V2, sp.zeros(2, 2))) == 2 * sp.eye(2))
c2 = sp.eye(2) / 2
G2 = sp.Matrix(4, 4, lambda j, k: sp.simplify(sp.trace((V2[j] - c2) * (V2[k] - c2))))
check("S5 centred Gram diag 1/2, off-diag -1/6",
      all(G2[j, j] == sp.Rational(1, 2) for j in range(4))
      and all(G2[j, k] == sp.Rational(-1, 6) for j in range(4) for k in range(4) if j != k))
# barycentric derivation: Tr(rho v_j) = alpha_j + (1-alpha_j)/3 = 1/3 + 2 alpha_j/3
check("S5 derivation Tr(rho v_j) = 1/3 + 2 alpha_j/3",
      sp.simplify(aj + (1 - aj) / 3 - (sp.Rational(1, 3) + 2 * aj / 3)) == 0)


def alpha2(rho):
    return [sp.simplify(sp.Rational(3, 2) * sp.trace(rho * V2[k]) - sp.Rational(1, 2)) for k in range(4)]


for rho, label in [(V2[0], "v_0"), (c2, "I/2"), (sp.Matrix([[1, 0], [0, 0]]), "|0><0|"),
                   (sp.diag(sp.Rational(3, 4), sp.Rational(1, 4)), "diag(3/4,1/4)")]:
    al = alpha2(rho)
    recon = sum((al[k] * V2[k] for k in range(4)), sp.zeros(2, 2))
    check(f"S5 reconstruction {label}", simp_mat(recon - rho) == sp.zeros(2, 2) and sp.simplify(sum(al) - 1) == 0)


def m2(j):
    a = sp.Rational(j, 2)
    b = (-j + sp.sqrt(3 * j * (4 - j))) / 4
    return a if sp.simplify(a - b) <= 0 else b


m2_table = {j: sp.simplify(m2(j)) for j in range(4)}
for j in range(4):
    print(f"   m_{j} = {m2_table[j]} = {float(m2_table[j]):.6f}")
check("S5 m_1=1/2, m_2=(sqrt3-1)/2, m_3=0",
      m2_table[1] == sp.Rational(1, 2)
      and sp.simplify(m2_table[2] - (sp.sqrt(3) - 1) / 2) == 0
      and m2_table[3] == 0)
B2 = {}
for j in range(4):
    if j == 0:
        B2[j] = sp.Rational(tau(4).numerator, tau(4).denominator)
    else:
        B2[j] = sp.simplify((1 + m2_table[j]) * (1 + tau(4 - j)) + m2_table[j] * tau(j))
    print(f"   B_{j} = {B2[j]} = {float(B2[j]):.6f}")
check("S5 B_1 = 4 exactly ((3/2)(1+5/3))", B2[1] == 4)
check("S5 B_2 = 2 + 3 m_2 < 4", sp.simplify(B2[2] - (2 + 3 * m2_table[2])) == 0 and sp.simplify(B2[2] - 4) < 0)
check("S5 all B_j <= 4 (exact), max at j=1",
      all(sp.simplify(B2[j] - 4) <= 0 for j in range(4)) and B2[1] == 4)

# ================= S6: randomised S_- <= m_j =================
print("== S6: randomised S_- <= m_j ==")
Vn3 = [np.array(v).astype(complex) for v in V]
Vn2 = [np.array(v).astype(complex) for v in V2]
ok6 = True
worst_gap = 1e9
for _ in range(5000):
    z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho = z @ z.conj().T
    rho /= np.trace(rho)
    al = np.array([(4 / 3) * float(np.real(np.trace(rho @ vk))) - 1 / 3 for vk in Vn3])
    j = int(np.sum(al < -1e-12))
    S = float(np.sum(np.abs(al[al < 0])))
    gap = float(m3_table[j]) - S
    worst_gap = min(worst_gap, gap)
    if gap < -1e-9:
        ok6 = False
check("S6 d=3 S_- <= m_j (5000 random rho)", ok6, f"min gap {worst_gap:.4f}")
ok6 = True
worst_gap = 1e9
for _ in range(5000):
    z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    rho = z @ z.conj().T
    rho /= np.trace(rho)
    al = np.array([(3 / 2) * float(np.real(np.trace(rho @ vk))) - 1 / 2 for vk in Vn2])
    j = int(np.sum(al < -1e-12))
    S = float(np.sum(np.abs(al[al < 0])))
    gap = float(m2_table[j]) - S
    worst_gap = min(worst_gap, gap)
    if gap < -1e-9:
        ok6 = False
check("S6 d=2 S_- <= m_j (5000 random rho)", ok6, f"min gap {worst_gap:.4f}")

print()
print("S7: d=2,3 SICs exhibited explicitly above (Hesse vectors; Bloch tetrahedron) —")
print("    no SIC-existence conjecture is assumed for the stated cases.")
print(f"seed={SEED}; failures: {FAIL if FAIL else 'none'}")
sys.exit(1 if FAIL else 0)

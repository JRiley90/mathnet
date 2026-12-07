"""NQE 8.2 geometry — INDEPENDENT re-verification (7 Dec 2026).

Fresh implementation; does not reuse verify_geometry.py / verify_simplex.py.
Checks, for d = 2..5 unless stated:
  G1. ||rho - c||_2^2 = Tr(rho^2) - 1/d  (exact eigenvalue identity + numeric matrices)
  G2. inradius: min Tr(rho^2) over rank <= d-1 states = 1/(d-1) (exact CS identity
      + numeric optimisation over rank-(d-1) states); R/r = d-1 exact.
  G3. B(c, r) subset D_d: random points in the HS ball have min eigenvalue >= 0.
  G4. Regular simplex Gram exact (rational, in R^{N+1} model): <u_i,u_j> = -1/N.
  G5. Barycentric formula: symbolic algebra + numeric reconstruction in D_d with an
      explicit orthonormal traceless-Hermitian basis (d = 2,3,4); vertices v_i are
      density matrices at distance r from c.
  G6. Negative mass: S_- <= M = (d^2-1)(d-1) and S_- <= M'_d (8.5 bound) on random
      and adversarially-searched points of D_d and of the ball B(c,R) in coordinates;
      ||U||^2 = j(N+1-j)/N exact.
Seeds recorded in output. Exit code 0 iff every check passes.
"""
import math
import sys
from fractions import Fraction

import numpy as np
import sympy as sp

SEED = 20261207
rng = np.random.default_rng(SEED)
FAIL = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


# ---------- helpers ----------
def random_density(d, rng, kind="mixed"):
    if kind == "pure":
        z = rng.normal(size=d) + 1j * rng.normal(size=d)
        z /= np.linalg.norm(z)
        return np.outer(z, z.conj())
    if kind == "rank_dm1":
        lam = rng.dirichlet(np.ones(d - 1))
        lam = np.concatenate([lam, [0.0]])
    else:
        lam = rng.dirichlet(np.ones(d) * rng.uniform(0.3, 3.0))
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, _ = np.linalg.qr(z)
    return (q * lam) @ q.conj().T


def hs_norm_sq(a):
    return float(np.real(np.trace(a.conj().T @ a)))


def traceless_basis(d):
    """Orthonormal basis of traceless Hermitian d x d matrices (HS inner product)."""
    basis = []
    for i in range(d):
        for j in range(i + 1, d):
            m = np.zeros((d, d), dtype=complex)
            m[i, j] = m[j, i] = 1 / math.sqrt(2)
            basis.append(m)
            m = np.zeros((d, d), dtype=complex)
            m[i, j] = -1j / math.sqrt(2)
            m[j, i] = 1j / math.sqrt(2)
            basis.append(m)
    for k in range(1, d):
        m = np.zeros((d, d), dtype=complex)
        for i in range(k):
            m[i, i] = 1 / math.sqrt(k * (k + 1))
        m[k, k] = -k / math.sqrt(k * (k + 1))
        basis.append(m)
    return basis


def simplex_u(N):
    """Regular simplex unit vectors u_0..u_N in R^{N+1} coordinates (rows), exact Gram."""
    W = np.eye(N + 1) - np.ones((N + 1, N + 1)) / (N + 1)
    W = W * math.sqrt((N + 1) / N)
    return W  # rows are u_i in R^{N+1}, lying in the sum-zero hyperplane


# ---------- G1: radius identity ----------
print("== G1: ||rho-c||^2 = Tr(rho^2) - 1/d ==")
# exact eigenvalue identity: sum (lam_i - 1/d)^2 = sum lam_i^2 - 1/d when sum lam_i = 1
for d in range(2, 7):
    lam = sp.symbols(f"l0:{d}", real=True)
    expr = sum((lam[i] - sp.Rational(1, d)) ** 2 for i in range(d)) - (
        sum(lam[i] ** 2 for i in range(d)) - sp.Rational(1, d)
    )
    expr = sp.expand(expr.subs(lam[d - 1], 1 - sum(lam[: d - 1])))
    check(f"G1 symbolic d={d}", sp.simplify(expr) == 0)
# numeric matrices
worst = 0.0
for d in range(2, 6):
    c = np.eye(d) / d
    for _ in range(300):
        rho = random_density(d, rng)
        lhs = hs_norm_sq(rho - c)
        rhs = float(np.real(np.trace(rho @ rho))) - 1 / d
        worst = max(worst, abs(lhs - rhs))
check("G1 numeric (1200 matrices)", worst < 1e-12, f"max err {worst:.2e}")

# ---------- G2: inradius / circumradius ----------
print("== G2: inradius r = 1/sqrt(d(d-1)), R = sqrt((d-1)/d), R/r = d-1 ==")
# exact CS identity: sum_{i<m} lam_i^2 = 1/m + sum (lam_i - 1/m)^2 when sum lam_i = 1
for m in range(1, 7):
    lam = sp.symbols(f"m0:{m}", real=True)
    expr = sum(lam[i] ** 2 for i in range(m)) - sp.Rational(1, m) - sum(
        (lam[i] - sp.Rational(1, m)) ** 2 for i in range(m)
    )
    expr = sp.expand(expr.subs(lam[m - 1], 1 - sum(lam[: m - 1]))) if m > 1 else sp.expand(expr.subs(lam[0], 1))
    check(f"G2 CS identity m={m}", sp.simplify(expr) == 0)
for d in range(2, 6):
    R = math.sqrt((d - 1) / d)
    r = 1 / math.sqrt(d * (d - 1))
    check(f"G2 R/r = d-1 exact (d={d})", abs(R / r - (d - 1)) < 1e-15)
    # numeric: min Tr(rho^2) over rank-(d-1) states approaches 1/(d-1) from above;
    # the uniform rank-(d-1) state attains it.
    vals = []
    for _ in range(2000):
        rho = random_density(d, rng, "rank_dm1")
        vals.append(float(np.real(np.trace(rho @ rho))))
    uni = np.diag([1 / (d - 1)] * (d - 1) + [0.0]).astype(complex)
    uni_val = float(np.real(np.trace(uni @ uni)))
    check(
        f"G2 min Tr(rho^2) rank<={d-1} (d={d})",
        min(vals) >= 1 / (d - 1) - 1e-12 and abs(uni_val - 1 / (d - 1)) < 1e-15,
        f"sampled min {min(vals):.6f} >= {1/(d-1):.6f}; uniform attains {uni_val:.6f}",
    )
    # pure states attain R
    rho = random_density(d, rng, "pure")
    check(f"G2 pure state at R (d={d})", abs(hs_norm_sq(rho - np.eye(d) / d) - R * R) < 1e-12)

# ---------- G3: B(c, r) subset D_d ----------
print("== G3: ball B(c,r) contained in D_d ==")
for d in range(2, 6):
    basis = traceless_basis(d)
    r = 1 / math.sqrt(d * (d - 1))
    worst_min_eig = 1.0
    for _ in range(3000):
        coef = rng.normal(size=d * d - 1)
        coef *= rng.uniform(0, 1) ** (1 / (d * d - 1)) / np.linalg.norm(coef)
        y = np.eye(d) / d + r * sum(coef[k] * basis[k] for k in range(d * d - 1))
        worst_min_eig = min(worst_min_eig, float(np.min(np.linalg.eigvalsh(y))))
    check(f"G3 ball in D_d (d={d})", worst_min_eig >= -1e-12, f"min eigenvalue seen {worst_min_eig:.2e}")

# ---------- G4: simplex Gram exact ----------
print("== G4: regular simplex Gram (exact rational) ==")
for N in [3, 8, 15, 24]:
    # exact Gram of u_i = sqrt((N+1)/N) (e_i - 1/(N+1)) in Q(sqrt) -- verify Gram entries
    # via Fractions on the unnormalised vectors w_i, then scale.
    G = []
    for i in range(N + 1):
        row = []
        for j in range(N + 1):
            # <w_i, w_j> with w_i = e_i - (1/(N+1)) * 1  (exact rational)
            val = Fraction(1 if i == j else 0) - Fraction(1, N + 1) - Fraction(1, N + 1) + Fraction(N + 1, (N + 1) ** 2)
            row.append(val * Fraction(N + 1, N))
        G.append(row)
    ok = all(
        (G[i][j] == 1 if i == j else G[i][j] == Fraction(-1, N))
        for i in range(N + 1)
        for j in range(N + 1)
    )
    check(f"G4 Gram N={N}", ok, "diag 1, off-diag -1/N exact")
    check(f"G4 sum u_i = 0 (N={N})", all(sum(G[i][j] for i in range(N + 1)) == 0 for j in range(N + 1)))

# ---------- G5: barycentric formula ----------
print("== G5: barycentric coordinates alpha_k = (1 + (N/r)<x-c,u_k>)/(N+1) ==")
# symbolic: given sum alpha = 1 and x-c = r * sum alpha_i u_i with Gram relations,
# <x-c, u_k> = r * ((N+1) alpha_k - 1)/N  (pure algebra)
N = sp.symbols("N", positive=True)
ak = sp.symbols("a_k", real=True)
# <sum_i alpha_i u_i, u_k> = alpha_k * 1 + (sum_{i != k} alpha_i)(-1/N)
#                          = alpha_k - (1 - alpha_k)/N = ((N+1) alpha_k - 1)/N
expr = ak - (1 - ak) / N - ((N + 1) * ak - 1) / N
check("G5 symbolic inner-product identity", sp.simplify(expr) == 0)
for d in [2, 3, 4]:
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    basis = traceless_basis(d)
    U = simplex_u(N)  # (N+1) x (N+1); rows in sum-zero hyperplane of R^{N+1}
    # orthonormal basis of sum-zero hyperplane via QR of first N columns trick:
    # use SVD to get coordinates: u_i in R^N coords = U @ Q where Q spans hyperplane
    _, _, Vt = np.linalg.svd(U)
    Q = Vt[:N].T  # (N+1) x N
    coords = U @ Q  # (N+1) x N
    gram = coords @ coords.T
    check(
        f"G5 coords Gram (d={d})",
        np.max(np.abs(gram - (np.eye(N + 1) * (1 + 1 / N) - 1 / N))) < 1e-12,
    )
    verts = []
    for i in range(N + 1):
        v = np.eye(d) / d + r * sum(coords[i, k] * basis[k] for k in range(N))
        verts.append(v)
    ok_psd = all(np.min(np.linalg.eigvalsh(v)) >= -1e-12 and abs(np.trace(v) - 1) < 1e-12 for v in verts)
    ok_dist = all(abs(math.sqrt(hs_norm_sq(v - np.eye(d) / d)) - r) < 1e-12 for v in verts)
    check(f"G5 vertices in D_d at distance r (d={d})", ok_psd and ok_dist)
    worst_recon, worst_sum = 0.0, 0.0
    for _ in range(500):
        rho = random_density(d, rng)
        # <x-c, u_k> = <x-c, (v_k-c)/r>
        cmat = np.eye(d) / d

        def ip(a, b):
            return float(np.real(np.trace(a @ b)))

        alpha = np.array(
            [(1 + (N / r) * ip(rho - cmat, (verts[k] - cmat) / r)) / (N + 1) for k in range(N + 1)]
        )
        recon = sum(alpha[k] * verts[k] for k in range(N + 1))
        worst_recon = max(worst_recon, float(np.max(np.abs(recon - rho))))
        worst_sum = max(worst_sum, abs(alpha.sum() - 1))
    check(f"G5 reconstruction (d={d})", worst_recon < 1e-11 and worst_sum < 1e-12,
          f"max recon err {worst_recon:.2e}, max |sum-1| {worst_sum:.2e}")

# ---------- G6: negative mass bounds ----------
print("== G6: S_- <= M and S_- <= M'_d; ||U||^2 identity ==")
# ||U||^2 = j(N+1-j)/N exact: j*1 + j(j-1)(-1/N)
for N in [3, 8, 15, 24, 35]:
    ok = all(
        Fraction(j) + Fraction(j * (j - 1), 1) * Fraction(-1, N) == Fraction(j * (N + 1 - j), N)
        for j in range(N + 1)
    )
    check(f"G6 ||U||^2 identity N={N}", ok)


def Mprime(d):
    N = d * d - 1
    return max((-j + (d - 1) * math.sqrt(N * j * (N + 1 - j))) / (N + 1) for j in range(N + 1))


def coords_of(rho, verts, d):
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    c = np.eye(d) / d

    def ip(a, b):
        return float(np.real(np.trace(a @ b)))

    return np.array([(1 + (N / r) * ip(rho - c, (verts[k] - c) / r)) / (N + 1) for k in range(N + 1)])


for d in [2, 3, 4]:
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    R = math.sqrt((d - 1) / d)
    basis = traceless_basis(d)
    U = simplex_u(N)
    _, _, Vt = np.linalg.svd(U)
    coords = U @ Vt[:N].T
    verts = [np.eye(d) / d + r * sum(coords[i, k] * basis[k] for k in range(N)) for i in range(N + 1)]
    M = N * (d - 1)
    Mp = Mprime(d)
    worst = 0.0
    # random points of D_d (mixed, pure, rank d-1) + adversarial: pure states are
    # extremal candidates; also local search from the best random point.
    best_rho, best_S = None, -1.0
    for trial in range(4000):
        kind = ["mixed", "pure", "rank_dm1"][trial % 3]
        rho = random_density(d, rng, kind)
        alpha = coords_of(rho, verts, d)
        S = float(np.sum(np.abs(alpha[alpha < 0])))
        worst = max(worst, S)
        if S > best_S:
            best_S, best_rho = S, rho
    # local adversarial refinement: move along random traceless directions, project to D_d
    rho = best_rho.copy()
    cur = best_S
    for it in range(3000):
        step = sum(rng.normal() * b for b in basis)
        step /= math.sqrt(hs_norm_sq(step))
        cand = rho + (0.02 * (0.999 ** it)) * step
        # project: clip eigenvalues, renormalise trace
        w, V = np.linalg.eigh(cand)
        w = np.clip(w, 0, None)
        if w.sum() <= 0:
            continue
        w /= w.sum()
        cand = (V * w) @ V.conj().T
        alpha = coords_of(cand, verts, d)
        S = float(np.sum(np.abs(alpha[alpha < 0])))
        if S > cur:
            rho, cur = cand, S
            worst = max(worst, S)
    check(f"G6 S_- <= M'_d on D_d (d={d})", worst <= Mp + 1e-9,
          f"worst S_- {worst:.4f} vs M' {Mp:.4f} (M = {M})")
    # ball B(c,R) in coordinates: S_- bound must hold there too (proof uses only ||x-c||<=R)
    worst_ball = 0.0
    for _ in range(20000):
        z = rng.normal(size=N)
        z *= R * rng.uniform(0, 1) ** (1 / N) / np.linalg.norm(z)
        # alpha_k = (1 + (N/r) <z, u_k>)/(N+1); u_k coords rows
        alpha = (1 + (N / r) * (coords @ z)) / (N + 1)
        worst_ball = max(worst_ball, float(np.sum(np.abs(alpha[alpha < 0]))))
    check(f"G6 S_- <= M'_d on ball (d={d})", worst_ball <= Mp + 1e-9,
          f"worst sampled {worst_ball:.4f} vs M' {Mp:.4f}")

print()
print(f"seed={SEED}; failures: {FAIL if FAIL else 'none'}")
sys.exit(1 if FAIL else 0)

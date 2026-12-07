"""NQE 8.3 tree bound + signed extension + 8.1/8.5/8.6 randomised checks.

INDEPENDENT re-verification (7 Dec 2026). Fresh implementation; does not reuse
verify_tree_extension.py. Differences from the archived script: works in the
actual D_d geometry (explicit traceless-Hermitian basis, density matrices),
uses genuine functions T on D_d (smooth + discontinuous) as well as the
independent-values hardest case, fresh seeds, d = 2,3,4, and tests the 8.5
sharpened constants and the 8.6 SIC constants in addition to 8.1.

Exact (Fraction) tests:
  T1. D(n) recursion identity on random trees/weights (vector values in Q^3).
  T2. sum_{internal} w_n = sum_i p_i * depth_i (exact).
  T3. Kraft counts: L leaves, k = ceil(log2 L): n_{k-1} = 2^k - L, n_k = 2L - 2^k.
  T4. tau(n) = floor(log2 n) + (2n - 2^{floor(log2 n)+1})/n equals the minimum
      possible maximum-weight-average bound: for random weights, Huffman-tree
      weighted average depth <= tau(n); tau values n=1..16 exact.

Randomised tests (float, genuine T on D_d + independent-values mode):
  For each trial: random x in D_d; barycentric coords wrt inscribed simplex
  (8.1/8.5) or SIC simplex (8.6, d=2,3); y+, y-; Huffman trees; Delta_used =
  max genuine Jensen defect over the triples the proof invokes (all tree
  merges for y+, y- plus the signed-extension triple). Assert:
    ||e(y)|| <= tau * Delta_used            (tree lemma, sharp form)
    ||e(x)|| <= S_+ Delta + S_+||e(y+)|| + S_-||e(y-)||   (signed extension)
    ||e(x)|| <= C * Delta_used              (C = 8.1 / 8.5-exact / 8.6 constant)
  Settings: d in {2,3,4}; T in {scalar-smooth, scalar-discontinuous,
  vector-smooth R^4, vector-discontinuous R^4, independent-values};
  >= 400 trials per setting. Worst ratios recorded. Any failure exits 1.
"""
import math
import sys
from fractions import Fraction

import numpy as np

SEED = 20261208
rng = np.random.default_rng(SEED)
FAIL = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


# ================= exact tests =================
print("== T1-T4: exact algebra ==")


class Node:
    __slots__ = ("pt", "w", "ch", "depth")

    def __init__(self, pt, w, ch=()):
        self.pt = pt
        self.w = w
        self.ch = ch
        self.depth = 0


def build_huffman(points, weights):
    """Huffman-style full binary tree: repeatedly merge two lightest nodes.
    Returns root; sets .depth (root depth 0)."""
    nodes = [Node(p, w) for p, w in zip(points, weights)]
    if len(nodes) == 1:
        return nodes[0]
    pool = list(nodes)
    while len(pool) > 1:
        pool.sort(key=lambda n: n.w)
        a, b = pool.pop(0), pool.pop(0)
        w = a.w + b.w
        pt = (a.w * a.pt + b.w * b.pt) / w
        pool.append(Node(pt, w, (a, b)))
    root = pool[0]

    def setd(n, dpt):
        n.depth = dpt
        for c in n.ch:
            setd(c, dpt + 1)

    setd(root, 0)
    return root


def internal_weight_sum(root):
    if not root.ch:
        return Fraction(0)
    return root.w + sum(internal_weight_sum(c) for c in root.ch)


def leaf_depth_sum(root):
    if not root.ch:
        return root.w * root.depth
    return sum(leaf_depth_sum(c) for c in root.ch)


# T2 + T1 on random trees with Fraction weights and Q^3 values
ok_t1, ok_t2 = True, True
for trial in range(300):
    L = int(rng.integers(2, 17))
    wts = [Fraction(int(rng.integers(1, 50)), int(rng.integers(1, 50))) for _ in range(L)]
    tot = sum(wts)
    wts = [w / tot for w in wts]
    pts = [np.array([Fraction(int(rng.integers(-5, 6))) for _ in range(3)], dtype=object) for _ in range(L)]
    # points as Fractions in Q^3 (weighted averages stay rational)
    root = build_huffman(pts, wts)
    if internal_weight_sum(root) != leaf_depth_sum(root):
        ok_t2 = False
    # T1: assign random values at all nodes; D(n) identity + bound with Delta_used
    vals = {}

    def assign(n):
        vals[id(n)] = np.array([Fraction(int(rng.integers(-9, 10))) for _ in range(3)], dtype=object)
        for c in n.ch:
            assign(c)

    assign(root)
    leaves = []

    def collect(n):
        if not n.ch:
            leaves.append(n)
        for c in n.ch:
            collect(c)

    collect(root)
    # D(n) computed two ways: direct definition vs recursion
    def D_direct(n):
        sub = []

        def col(m):
            if not m.ch:
                sub.append(m)
            for c in m.ch:
                col(c)

        col(n)
        return vals[id(n)] - sum((lf.w / n.w) * vals[id(lf)] for lf in sub)

    def D_rec(n):
        if not n.ch:
            return np.zeros(3, dtype=object)
        a, b = n.ch
        defect = vals[id(n)] - (a.w * vals[id(a)] + b.w * vals[id(b)]) / n.w
        return defect + (a.w / n.w) * D_rec(a) + (b.w / n.w) * D_rec(b)

    if not np.array_equal(D_direct(root), D_rec(root)):
        ok_t1 = False
check("T1 D(n) recursion identity (300 random trees, exact Q)", ok_t1)
check("T2 sum_internal w_n = sum p_i depth_i (exact)", ok_t2)

# T3 Kraft counts
ok_t3 = True
for L in range(2, 65):
    k = math.ceil(math.log2(L))
    n_km1, n_k = 2**k - L, 2 * L - 2**k
    if n_km1 + n_k != L:
        ok_t3 = False
    if Fraction(n_km1, 2 ** (k - 1)) + Fraction(n_k, 2**k) != 1:
        ok_t3 = False
    # a balanced tree with these counts exists: build level tree and count depths
    pts = [Fraction(i) for i in range(L)]
    wts = [Fraction(1, L)] * L
    # level-by-level pairing gives depths in {k-1, k} or shallower for small L;
    # just verify avg depth with equal weights = (n_km1*(k-1)+n_k*k)/L <= k
    avg = Fraction(n_km1 * (k - 1) + n_k * k, L)
    if avg > k:
        ok_t3 = False
check("T3 Kraft counts + avg depth <= ceil(log2 L), L=2..64", ok_t3)

# T4 tau(n)
def tau(n):
    if n <= 1:
        return Fraction(0)
    L = n.bit_length() - 1
    b = 2 * n - 2 ** (L + 1)
    return Fraction(L) + Fraction(b, n)


expected_tau = {1: 0, 2: 1, 3: Fraction(5, 3), 4: 2, 5: Fraction(12, 5), 6: Fraction(8, 3),
                7: Fraction(20, 7), 8: 3, 9: Fraction(29, 9), 15: Fraction(59, 15), 16: 4}
check("T4 tau values", all(tau(n) == v for n, v in expected_tau.items()),
      ", ".join(f"tau({n})={tau(n)}" for n in sorted(expected_tau)))
# Huffman weighted avg depth <= tau(n) for random weights (exact)
ok_t4 = True
for trial in range(500):
    n = int(rng.integers(2, 33))
    wts = [Fraction(int(rng.integers(1, 100)), int(rng.integers(1, 100))) for _ in range(n)]
    tot = sum(wts)
    wts = [w / tot for w in wts]
    root = build_huffman([Fraction(i) for i in range(n)], wts)
    if leaf_depth_sum(root) > tau(n):
        ok_t4 = False
check("T4 Huffman avg depth <= tau(n) (500 random weightings, exact)", ok_t4)
# tau_d values from 8.5
tau_d_expected = {2: Fraction(2), 3: Fraction(29, 9), 4: Fraction(4), 5: Fraction(118, 25),
                  6: Fraction(47, 9), 7: Fraction(279, 49), 8: Fraction(6)}
check("T4 tau_d (8.5) values", all(tau(d * d) == v for d, v in tau_d_expected.items()))

# ================= randomised D_d tests =================
print("== R: randomised theorem checks in D_d ==")


def traceless_basis(d):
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


def simplex_coords(N):
    W = np.eye(N + 1) - np.ones((N + 1, N + 1)) / (N + 1)
    W = W * math.sqrt((N + 1) / N)
    _, _, Vt = np.linalg.svd(W)
    return W @ Vt[:N].T


def inscribed_simplex(d, basis):
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    coords = simplex_coords(N)
    verts = [np.eye(d) / d + r * sum(coords[i, k] * basis[k] for k in range(N)) for i in range(N + 1)]
    return verts


def sic_simplex(d):
    if d == 3:
        w = np.exp(2j * np.pi / 3)
        vecs = []
        for a in range(3):
            vecs.append(np.array([0, 1, -w**a], dtype=complex) / math.sqrt(2))
        for a in range(3):
            vecs.append(np.array([1, 0, -w**a], dtype=complex) / math.sqrt(2))
        for a in range(3):
            vecs.append(np.array([1, -w**a, 0], dtype=complex) / math.sqrt(2))
    else:  # d = 2 tetrahedron
        vecs = [np.array([1, 0], dtype=complex)]
        for k in range(3):
            vecs.append(np.array([1 / math.sqrt(3), math.sqrt(2 / 3) * np.exp(2j * np.pi * k / 3)]))
    return [np.outer(v, v.conj()) for v in vecs]


def barycentric(rho, verts, d, kind):
    if kind == "sic":
        if d == 3:
            return np.array([(4 / 3) * float(np.real(np.trace(rho @ v))) - 1 / 3 for v in verts])
        return np.array([(3 / 2) * float(np.real(np.trace(rho @ v))) - 1 / 2 for v in verts])
    N = d * d - 1
    r = 1 / math.sqrt(d * (d - 1))
    c = np.eye(d) / d

    def ip(a, b):
        return float(np.real(np.trace(a @ b)))

    return np.array([(1 + (N / r) * ip(rho - c, (verts[k] - c) / r)) / (N + 1) for k in range(N + 1)])


def random_density(d, kind="mixed"):
    if kind == "pure":
        z = rng.normal(size=d) + 1j * rng.normal(size=d)
        z /= np.linalg.norm(z)
        return np.outer(z, z.conj())
    if kind == "rank_dm1":
        lam = np.concatenate([rng.dirichlet(np.ones(d - 1)), [0.0]])
    else:
        lam = rng.dirichlet(np.ones(d) * rng.uniform(0.2, 3.0))
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, _ = np.linalg.qr(z)
    return (q * lam) @ q.conj().T


def make_T(d, basis, mode, outdim):
    """Return a genuine function T: D_d -> R^outdim (or scalar if outdim==1)."""
    N = d * d - 1
    K = 12
    H = [sum(rng.normal() * b for b in basis) for _ in range(K)]
    coef = rng.normal(size=(K, outdim))
    phase = rng.uniform(0, 2 * np.pi, size=K)
    freq = rng.uniform(1, 6, size=K)
    # discontinuous variant: quantise the argument
    if "discontinuous" in mode:
        def T(rho):
            s = np.array([np.floor(3 * float(np.real(np.trace(rho @ H[k])))) / 3 for k in range(K)])
            return np.sum(coef * np.sin(freq * s + phase)[:, None], axis=0) + np.sum(
                coef * (s > 0)[:, None], axis=0
            )
    else:
        def T(rho):
            s = np.array([float(np.real(np.trace(rho @ H[k]))) for k in range(K)])
            return np.sum(coef * np.sin(freq * s + phase)[:, None], axis=0)

    return T


def run_setting(d, mode, simplex_kind, C_bound, trials=400):
    basis = traceless_basis(d)
    verts = sic_simplex(d) if simplex_kind == "sic" else inscribed_simplex(d, basis)
    outdim = 1 if mode.startswith("scalar") else 4
    worst_ratio = 0.0
    worst_tree_margin = 1e18
    worst_ext_margin = 1e18
    fails = 0
    for t in range(trials):
        x = random_density(d, ["mixed", "pure", "rank_dm1"][t % 3])
        alpha = barycentric(x, verts, d, simplex_kind)
        neg = alpha < -1e-12
        pos = alpha > 1e-12
        S_minus = float(np.sum(np.abs(alpha[neg])))
        S_plus = 1.0 + S_minus
        # function values
        if mode == "independent":
            cache = {}

            def Tval(rho):
                key = rho.tobytes()
                if key not in cache:
                    cache[key] = rng.normal(size=outdim)
                return cache[key]
        else:
            Tf = make_T(d, basis, mode, outdim)

            def Tval(rho):
                return Tf(rho)

        Aval = {i: Tval(verts[i]) for i in range(len(verts))}

        def Aval_at(rho):
            a = barycentric(rho, verts, d, simplex_kind)
            return sum(a[i] * Aval[i] for i in range(len(verts)))

        def e(rho):
            return Tval(rho) - Aval_at(rho)

        def tree_check(weights_idx):
            """Return (||D(root)||, Delta_used_tree, avg_depth, root_point, root_Tvalue).
            D(root) = T(y) - sum_i w_i T(v_i) = e(y) by the T1 identity; computed
            from the same node values as the defects, so independent-values mode
            is consistent by construction."""
            idx = [i for i in weights_idx]
            wts = np.array([abs(alpha[i]) for i in idx])
            wts = wts / wts.sum()
            pts = [verts[i] for i in idx]
            # nodes: (point, weight, Tvalue, Dvalue) with D(leaf)=0
            pool = [(pts[k], float(wts[k]), Tval(pts[k]), np.zeros(outdim)) for k in range(len(idx))]
            delta_used = 0.0
            while len(pool) > 1:
                pool.sort(key=lambda z: z[1])
                a, b = pool.pop(0), pool.pop(0)
                w = a[1] + b[1]
                pt = (a[1] * a[0] + b[1] * b[0]) / w
                tv = Tval(pt)
                defect_vec = tv - (a[1] * a[2] + b[1] * b[2]) / w
                delta_used = max(delta_used, float(np.linalg.norm(defect_vec)))
                dval = defect_vec + (a[1] / w) * a[3] + (b[1] / w) * b[3]
                pool.append((pt, w, tv, dval))
            root = pool[0]
            fr = [Fraction(float(w)).limit_denominator(10**9) for w in wts]
            tot = sum(fr)
            fr = [f / tot for f in fr]
            troot = build_huffman([Fraction(i) for i in range(len(fr))], fr)
            avgd = float(leaf_depth_sum(troot))
            return float(np.linalg.norm(root[3])), delta_used, avgd, root[0], root[2]

        def tol(bound):
            return 1e-9 * max(1.0, abs(bound))

        if S_minus < 1e-12:
            lhs, du, avgd, ypt, ytv = tree_check([i for i in range(len(verts)) if pos[i]])
            bound_tree = avgd * du
            worst_tree_margin = min(worst_tree_margin, bound_tree - lhs)
            if lhs > bound_tree + tol(bound_tree):
                fails += 1
            ratio = lhs / du if du > 0 else 0.0
            worst_ratio = max(worst_ratio, ratio)
            if lhs > C_bound * du + tol(C_bound * du):
                fails += 1
        else:
            eyp, dup, avgdp, yp, typ = tree_check([i for i in range(len(verts)) if pos[i]])
            eym, dum, avgdm, ym, tym = tree_check([i for i in range(len(verts)) if neg[i]])
            # signed-extension triple defect, using the trees' own root values
            defect_ext = float(np.linalg.norm(typ - (Tval(x) + S_minus * tym) / S_plus))
            delta_all = max(dup, dum, defect_ext)
            lhs = float(np.linalg.norm(e(x)))
            worst_tree_margin = min(worst_tree_margin, avgdp * delta_all - eyp, avgdm * delta_all - eym)
            ext_bound = S_plus * delta_all + S_plus * eyp + S_minus * eym
            worst_ext_margin = min(worst_ext_margin, ext_bound - lhs)
            if eyp > avgdp * delta_all + tol(avgdp * delta_all) or eym > avgdm * delta_all + tol(avgdm * delta_all):
                fails += 1
            if lhs > ext_bound + tol(ext_bound):
                fails += 1
            ratio = lhs / delta_all if delta_all > 0 else 0.0
            worst_ratio = max(worst_ratio, ratio)
            if lhs > C_bound * delta_all + tol(C_bound * delta_all):
                fails += 1
    return worst_ratio, worst_tree_margin, worst_ext_margin, fails


def C81(d):
    M = (d * d - 1) * (d - 1)
    return (1 + M) + (1 + 2 * M) * math.ceil(2 * math.log2(d))


def C85(d):
    N = d * d - 1
    Mp = max((-j + (d - 1) * math.sqrt(N * j * (N + 1 - j))) / (N + 1) for j in range(N + 1))
    return (1 + Mp) + (1 + 2 * Mp) * float(tau(N + 1))


settings = []
for d in [2, 3, 4]:
    for mode in ["scalar-smooth", "scalar-discontinuous", "vector-smooth", "vector-discontinuous", "independent"]:
        settings.append((d, mode, "inscribed", C85(d), f"8.5 C={C85(d):.2f} (8.1 C={C81(d)})"))
for d, C in [(2, 4.0), (3, 9.0)]:
    for mode in ["scalar-smooth", "scalar-discontinuous", "vector-smooth", "vector-discontinuous", "independent"]:
        settings.append((d, mode, "sic", C, f"8.6 C={C}"))

for d, mode, sk, C, label in settings:
    wr, tm, em, fails = run_setting(d, mode, sk, C, trials=400)
    check(
        f"R d={d} {mode} {sk} [{label}]",
        fails == 0,
        f"worst ratio {wr:.3f} (bound {C:.2f}); tree margin {tm:.4f}; ext margin {em:.4f}; fails {fails}",
    )

print()
print(f"seed={SEED}; failures: {FAIL if FAIL else 'none'}")
sys.exit(1 if FAIL else 0)

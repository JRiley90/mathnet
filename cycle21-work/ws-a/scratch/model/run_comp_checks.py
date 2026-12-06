#!/usr/bin/env python3
"""MATHNET Cycle 21 — L5 computational instance checks.

L5 is one layer of MATHNET's 6-layer evidence model. It runs deterministic
computational tests of concrete instances / finite ranges for each theorem
and records the outcome in a SHA-pinned JSON file (comp-checks-run.json).

Honesty contract:
- L5 tests instances. It never proves a theorem. A PASS means "the claim
  held on every instance in the stated finite range", nothing more.
- Every check is a real test: it asserts the mathematical claim and raises
  AssertionError (via require()) on the first counterexample, so each check
  is capable of failing. The --self-test mode proves the harness catches
  deliberately wrong variants.
- Exact arithmetic (Python int / Fraction) is used wherever possible.
  Floating point is used only where unavoidable (angle-sum, one IVT
  instance) and is labelled with its tolerance in the output.
- Deterministic: no randomness anywhere. Same script -> same results
  (only the run timestamp changes).

Usage:
    python3 model/run_comp_checks.py             # run all checks, write JSON
    python3 model/run_comp_checks.py --self-test # verify harness catches
                                                 # wrong variants (writes
                                                 # no JSON)

Exit codes: 0 = success (main run: no FAIL; self-test: all wrong variants
caught and correct variants pass). 1 = a check failed / self-test failed.
2 = bad command-line usage.

Standard library only.
"""

import hashlib
import itertools
import json
import math
import platform
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

SCRIPT_REL_PATH = "model/run_comp_checks.py"
OUTPUT_PATH = Path(__file__).resolve().parent / "comp-checks-run.json"

CANTOR_NOTE = (
    "Transfinite set-theoretic statement — finite instance testing is not "
    "applicable; machine-checked constructively in L3 with zero axioms."
)

NOTE_EXACT = (
    "Exact arithmetic (integers/fractions, no rounding). Finite-range "
    "instance test — it tests examples, it does not prove the theorem."
)


def require(cond, msg):
    """Raise AssertionError(msg) unless cond holds.

    Used instead of bare `assert` so checks still bite under `python3 -O`.
    """
    if not cond:
        raise AssertionError(msg)


class Result:
    """Outcome of one theorem check (status is 'pass' or 'not_applicable';

    failures are raised as AssertionError and converted by execute())."""

    def __init__(self, status, summary, detail):
        self.status = status
        self.summary = summary
        self.detail = detail


# --------------------------------------------------------------------------
# Shared helpers (independent implementations where cross-checks need them)
# --------------------------------------------------------------------------

def sieve(limit):
    """All primes <= limit, by the sieve of Eratosthenes."""
    if limit < 2:
        return []
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            for j in range(i * i, limit + 1, i):
                flags[j] = False
    return [i for i, f in enumerate(flags) if f]


def is_prime_trial(n):
    """Primality by direct trial division (independent of the sieve)."""
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def smallest_prime_factor(n):
    """Smallest prime factor of n >= 2, by trial division."""
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


# --------------------------------------------------------------------------
# MN-THM-000001 — Infinitude of Primes
# --------------------------------------------------------------------------

def check_primes():
    primes = sieve(1000)
    require(len(primes) == 168,
            f"pi(1000) computed as {len(primes)}, expected 168")
    pset = set(primes)
    # Independent cross-check: sieve vs trial division on every n.
    for n in range(2, 1001):
        require(is_prime_trial(n) == (n in pset),
                f"sieve and trial division disagree on primality of {n}")

    first_six = sieve(50)[:6]  # 2, 3, 5, 7, 11, 13
    require(first_six == [2, 3, 5, 7, 11, 13],
            f"first six primes computed as {first_six}")
    euclid_lines = []
    prod = 1
    for k, p in enumerate(first_six, start=1):
        prod *= p
        big_n = prod + 1
        for q in first_six[:k]:
            require(big_n % q == 1,
                    f"Euclid number {big_n} (k={k}) unexpectedly "
                    f"divisible by earlier prime {q}")
        spf = smallest_prime_factor(big_n)
        require(big_n % spf == 0,
                f"smallest-prime-factor search failed for {big_n}")
        require(is_prime_trial(spf),
                f"factor {spf} of Euclid number {big_n} is not prime")
        require(spf not in first_six[:k],
                f"Euclid construction k={k}: prime factor {spf} of "
                f"{big_n} is already among the first {k} primes")
        euclid_lines.append(f"k={k}: {prod}+1={big_n}, new prime factor {spf}")

    return Result(
        "pass",
        "Counted exactly 168 primes up to 1,000, and checked Euclid's trick "
        "six times: multiply the first few primes together and add 1, and "
        "the result always has a brand-new prime factor.",
        "Sieve of Eratosthenes to 1,000, cross-checked against independent "
        "trial division for every n in 2..1000: pi(1000)=168. Euclid "
        "construction for k=1..6 (N = product of first k primes, +1; each N "
        "leaves remainder 1 modulo each of the first k primes, and its "
        "smallest prime factor — found by trial division and re-verified "
        "prime — is not among them): " + "; ".join(euclid_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000002 — Irrationality of sqrt(2)
# --------------------------------------------------------------------------

def check_sqrt2():
    q_max = 5000
    pairs = 0
    for q in range(1, q_max + 1):
        target = 2 * q * q
        bound = math.isqrt(target) + 1  # floor(sqrt(2)*q) + 1
        for p in range(1, bound + 1):
            pairs += 1
            if p * p == target:
                raise AssertionError(
                    f"counterexample: {p}^2 = 2*{q}^2, so sqrt(2) = {p}/{q}")
    return Result(
        "pass",
        "Checked every fraction with denominator up to 5,000: none of them "
        "squares to exactly 2.",
        f"Exhaustive exact-integer search: for every q in 1..{q_max} and "
        f"every p in 1..(floor(sqrt(2)*q)+1), verified p^2 != 2*q^2 "
        f"({pairs:,} (p,q) pairs tested). No fraction p/q with q <= "
        f"{q_max} squares to 2.",
    )


# --------------------------------------------------------------------------
# MN-THM-000003 — Sum of the First n Numbers
# --------------------------------------------------------------------------

def _sum_result(formula, n_max=10000):
    total = 0
    for n in range(0, n_max + 1):
        total += n
        require(total == formula(n),
                f"n={n}: direct sum 1+...+{n} = {total}, "
                f"formula gives {formula(n)}")
    return Result(
        "pass",
        "Added up 1+2+...+n the slow way for every n up to 10,000 and "
        "matched it against the shortcut formula n(n+1)/2 every time.",
        f"For every n in 0..{n_max}: running total computed by direct "
        f"addition equals n(n+1)/2 exactly ({n_max + 1:,} values, exact "
        f"integer arithmetic; n(n+1) is always even, so the division is "
        f"exact).",
    )


def check_sum():
    return _sum_result(lambda n: n * (n + 1) // 2)


# --------------------------------------------------------------------------
# MN-THM-000004 — Pythagorean Theorem
# --------------------------------------------------------------------------

def _dist2(p, q):
    dx = p[0] - q[0]
    dy = p[1] - q[1]
    return dx * dx + dy * dy


def check_pythagoras():
    # Part 1: Euclid-formula integer triples, m <= 50.
    triples = 0
    for m in range(2, 51):
        for n in range(1, m):
            a = m * m - n * n
            b = 2 * m * n
            c = m * m + n * n
            require(a * a + b * b == c * c,
                    f"Euclid triple m={m}, n={n}: {a}^2+{b}^2 != {c}^2")
            triples += 1

    # Part 2: rational-coordinate right triangles. Right angle at A.
    # B = A + s*(u,v), C = A + t*(-v,u). Perpendicularity is NOT assumed:
    # the dot product is recomputed from the coordinates and required to
    # be exactly 0; squared distances are recomputed from coordinates.
    scales = [Fraction(1, 2), Fraction(1), Fraction(3, 2),
              Fraction(2), Fraction(5, 3)]
    dirs = [(u, v) for u in range(-3, 4) for v in range(-3, 4)
            if not (u == 0 and v == 0)]
    offsets = [(Fraction(1, 3), Fraction(2, 5)),
               (Fraction(-2, 7), Fraction(1, 4)),
               (Fraction(5, 2), Fraction(-3, 2))]

    def verify_triangle(A, B, C, label):
        dot = ((B[0] - A[0]) * (C[0] - A[0])
               + (B[1] - A[1]) * (C[1] - A[1]))
        require(dot == 0,
                f"{label}: dot product at A is {dot}, not 0 — "
                f"triangle is not right-angled")
        require(_dist2(A, B) > 0 and _dist2(A, C) > 0,
                f"{label}: degenerate triangle")
        lhs = _dist2(A, B) + _dist2(A, C)
        rhs = _dist2(B, C)
        require(lhs == rhs,
                f"{label}: AB^2+AC^2 = {lhs} != BC^2 = {rhs}")

    rational = 0
    zero = (Fraction(0), Fraction(0))
    for (u, v) in dirs:
        for s in scales:
            for t in scales:
                B = (s * u, s * v)
                C = (-t * v, t * u)
                verify_triangle(zero, B, C, f"origin triangle u={u},v={v},"
                                            f"s={s},t={t}")
                rational += 1
    translated = 0
    for (u, v) in dirs:
        for (s, t) in [(Fraction(1), Fraction(1)),
                       (Fraction(3, 2), Fraction(5, 3))]:
            for (ox, oy) in offsets:
                A = (ox, oy)
                B = (ox + s * u, oy + s * v)
                C = (ox - t * v, oy + t * u)
                verify_triangle(A, B, C, f"translated triangle u={u},v={v},"
                                         f"s={s},t={t},offset=({ox},{oy})")
                translated += 1

    # Discrimination control: a non-right triangle must NOT satisfy the
    # equality (proves the equality test can tell right from non-right).
    A = (Fraction(0), Fraction(0))
    B = (Fraction(3), Fraction(0))
    C = (Fraction(1), Fraction(2))
    sides2 = sorted([_dist2(A, B), _dist2(A, C), _dist2(B, C)])
    require(sides2[0] + sides2[1] != sides2[2],
            "discrimination control failed: non-right triangle "
            "satisfied a^2+b^2=c^2")

    total = triples + rational + translated
    return Result(
        "pass",
        f"Checked {total:,} right-angled triangles exactly (integer "
        "side-length triples and fraction-coordinate triangles): the "
        "squares of the two shorter sides always add up to the square "
        "of the longest side, exactly.",
        f"Three exact families: (1) {triples:,} Euclid-formula integer "
        f"triples (a=m^2-n^2, b=2mn, c=m^2+n^2) for 2<=m<=50, 1<=n<m; "
        f"(2) {rational:,} rational-coordinate triangles with the right "
        f"angle at the origin (directions (u,v) in [-3,3]^2 minus (0,0), "
        f"leg scales in {{1/2, 1, 3/2, 2, 5/3}}); (3) {translated:,} "
        f"translated copies (right angle at (1/3,2/5), (-2/7,1/4) or "
        f"(5/2,-3/2)). In families (2)-(3) the right angle was certified "
        f"by an exact Fraction dot product equal to 0, recomputed from "
        f"the coordinates, and AB^2+AC^2=BC^2 verified exactly from "
        f"coordinates. Discrimination control: the non-right triangle "
        f"(0,0),(3,0),(1,2) correctly does NOT satisfy the equality.",
    )


# --------------------------------------------------------------------------
# MN-THM-000005 — Fundamental Theorem of Arithmetic
# --------------------------------------------------------------------------

def _factorise_trial(n):
    """Factorise by trial division with successive integers 2,3,4,..."""
    factors = []
    m = n
    d = 2
    while d * d <= m:
        while m % d == 0:
            factors.append(d)
            m //= d
        d += 1
    if m > 1:
        factors.append(m)
    return factors


def _spf_sieve(limit):
    """Smallest-prime-factor table built by sieving (independent method)."""
    spf = list(range(limit + 1))
    for i in range(2, math.isqrt(limit) + 1):
        if spf[i] == i:  # i is prime
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def _factorise_spf(n, spf):
    factors = []
    m = n
    while m > 1:
        p = spf[m]
        factors.append(p)
        m //= p
    return factors


def check_fta():
    limit = 10000
    spf = _spf_sieve(limit)
    for n in range(2, limit + 1):
        f1 = _factorise_trial(n)
        f2 = _factorise_spf(n, spf)
        require(f1 == f2,
                f"n={n}: trial division gives {f1}, spf-sieve gives {f2} "
                f"— factorisation not unique/consistent")
        prod = 1
        for p in f1:
            prod *= p
        require(prod == n, f"n={n}: factors {f1} multiply to {prod}")
        require(all(is_prime_trial(p) for p in f1),
                f"n={n}: factorisation {f1} contains a non-prime")
        require(f1 == sorted(f1),
                f"n={n}: factors {f1} not in nondecreasing order")
    return Result(
        "pass",
        "Checked every number up to 10,000: each one breaks into primes "
        "in exactly one way (two different factoring methods always "
        "agreed).",
        f"Every n in 2..{limit:,} factorised twice by independent methods "
        f"— (a) trial division by successive integers, (b) recursion on a "
        f"sieve-built smallest-prime-factor table — and the two "
        f"factorisations required to be identical ({limit - 1:,} numbers). "
        f"For each n also verified: factors multiply back to n, every "
        f"factor is prime (independent trial-division primality test), "
        f"and factors are in nondecreasing order.",
    )


# --------------------------------------------------------------------------
# MN-THM-000006 — Euclid's Lemma
# --------------------------------------------------------------------------

def check_euclid_lemma():
    primes = sieve(99)  # primes < 100
    require(len(primes) == 25,
            f"primes below 100 computed as {len(primes)}, expected 25")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 100")
    bound = 200  # a, b in 0..199
    combos = 0
    hits = 0
    for p in primes:
        for a in range(bound):
            for b in range(bound):
                combos += 1
                if (a * b) % p == 0:
                    hits += 1
                    require(a % p == 0 or b % p == 0,
                            f"p={p}, a={a}, b={b}: p divides a*b but "
                            f"divides neither a nor b")
    require(hits > 0, "vacuous check: p|ab never occurred")
    # Discrimination control: the implication FAILS for composite modulus
    # 6 (6 | 2*3 but 6 divides neither 2 nor 3), proving the test
    # distinguishes prime from composite moduli.
    require((2 * 3) % 6 == 0 and 2 % 6 != 0 and 3 % 6 != 0,
            "discrimination control failed for composite modulus 6")
    return Result(
        "pass",
        "Checked a million combinations: whenever a prime divides a "
        "product, it always divides one of the two numbers being "
        "multiplied.",
        f"All {len(primes)} primes p<100, all a,b in 0..199: "
        f"{combos:,} (p,a,b) combinations tested exactly; in the "
        f"{hits:,} combinations where p|ab, p divided a or b every time. "
        f"Discrimination control: for composite modulus 6 the implication "
        f"correctly fails (6|2*3 but 6 divides neither 2 nor 3).",
    )


# --------------------------------------------------------------------------
# MN-THM-000007 — Bezout's Identity
# --------------------------------------------------------------------------

def _ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def check_bezout():
    bound = 300
    count = 0
    for a in range(0, bound + 1):
        for b in range(0, bound + 1):
            g, x, y = _ext_gcd(a, b)
            require(a * x + b * y == g,
                    f"a={a}, b={b}: {a}*{x}+{b}*{y} = {a * x + b * y} "
                    f"!= gcd {g}")
            require(g == math.gcd(a, b),
                    f"a={a}, b={b}: extended Euclid gcd {g} != "
                    f"math.gcd {math.gcd(a, b)}")
            if g > 0:
                require(a % g == 0 and b % g == 0,
                        f"a={a}, b={b}: gcd {g} does not divide both")
            count += 1
    return Result(
        "pass",
        "For every pair of numbers up to 300, found integers x and y "
        "(positive, negative or zero) making ax+by exactly equal to "
        "the pair's greatest common divisor.",
        f"Extended Euclidean algorithm run on all {count:,} pairs (a,b) "
        f"with 0<=a,b<={bound} (zeros included; gcd(0,0)=0 by the "
        f"standard convention). For each pair: a*x+b*y=g verified "
        f"exactly, g cross-checked against math.gcd, and g verified to "
        f"divide both a and b.",
    )


# --------------------------------------------------------------------------
# MN-THM-000008 — Fermat's Little Theorem
# --------------------------------------------------------------------------

def _fermat_result(primes, exponent_fn):
    count = 0
    for p in primes:
        e = exponent_fn(p)
        for a in range(1, p):
            r = pow(a, e, p)
            require(r == 1,
                    f"p={p}, a={a}: a^{e} mod p = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every prime under 500 and every a from 1 to p-1, a^(p-1) "
        "leaves remainder 1 when divided by p — checked every case.",
        f"All {len(primes)} primes p<500 (sieve, each re-verified prime "
        f"by trial division), all a in 1..p-1: pow(a, p-1, p)==1 verified "
        f"for {count:,} (p,a) pairs. Discrimination control: composite "
        f"modulus 15 correctly fails (2^14 mod 15 = 4, not 1).",
    )


def check_fermat():
    primes = sieve(499)
    require(len(primes) == 95,
            f"primes below 500 computed as {len(primes)}, expected 95")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 500")
    result = _fermat_result(primes, lambda p: p - 1)
    require(pow(2, 14, 15) != 1,
            "discrimination control failed: 2^14 mod 15 == 1")
    return result


# --------------------------------------------------------------------------
# MN-THM-000009 — Sum of Angles of a Triangle (floating point)
# --------------------------------------------------------------------------

def _angle_at(p, q, r):
    """Angle PQR (at q) in radians, float, via atan2(|cross|, dot)."""
    ux, uy = p[0] - q[0], p[1] - q[1]
    vx, vy = r[0] - q[0], r[1] - q[1]
    cross = ux * vy - uy * vx
    dot = ux * vx + uy * vy
    return math.atan2(abs(cross), dot)


def check_angle_sum():
    tol = 1e-9
    triangles = []
    # Integer-coordinate family: A=(0,0), B=(a,b), C=(c,d).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    if a * d - b * c != 0:  # exact non-degeneracy
                        triangles.append(((0, 0), (a, b), (c, d)))
    # Fraction-coordinate family: B=(a/2, b/3), C=(c/3, d/2).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    B = (Fraction(a, 2), Fraction(b, 3))
                    C = (Fraction(c, 3), Fraction(d, 2))
                    if B[0] * C[1] - B[1] * C[0] != 0:
                        triangles.append(((Fraction(0), Fraction(0)), B, C))
    max_dev = 0.0
    for (A, B, C) in triangles:
        Af = (float(A[0]), float(A[1]))
        Bf = (float(B[0]), float(B[1]))
        Cf = (float(C[0]), float(C[1]))
        s = (_angle_at(Bf, Af, Cf) + _angle_at(Af, Bf, Cf)
             + _angle_at(Af, Cf, Bf))
        dev = abs(s - math.pi)
        if dev > max_dev:
            max_dev = dev
        require(dev < tol,
                f"triangle A={A}, B={B}, C={C}: angle sum {s!r} "
                f"deviates from pi by {dev:.3e} (>= {tol:.0e})")
    return Result(
        "pass",
        f"Measured the three angles of {len(triangles):,} triangles "
        "(floating-point measurement): they always add up to 180 degrees "
        "(π radians), to within a billionth of a radian.",
        f"{len(triangles):,} deterministic triangles (integer coordinates "
        f"A=(0,0), B=(a,b), C=(c,d) with a in 1..5, b in 0..3, c in 0..3, "
        f"d in 1..5; plus a half/third-fraction coordinate family). "
        f"Non-degeneracy (non-collinearity) certified exactly by integer/"
        f"Fraction cross products before float conversion. Angles via "
        f"atan2(|cross|, dot); largest observed |angle sum - pi| = "
        f"{max_dev:.3e} radians, required < 1e-9.",
    )


# --------------------------------------------------------------------------
# MN-THM-000010 — Sum of a Geometric Series
# --------------------------------------------------------------------------

def check_geom_sum():
    rs = [Fraction(1, 2), Fraction(2, 3), Fraction(-1, 3),
          Fraction(5, 4), Fraction(-3, 2)]
    n_max = 60
    count = 0
    for r in rs:
        partial = Fraction(0)
        power = Fraction(1)  # r^n at loop entry for current n
        for n in range(0, n_max + 1):
            formula = (1 - r ** n) / (1 - r)
            require(partial == formula,
                    f"r={r}, n={n}: partial sum {partial} != "
                    f"(1-r^n)/(1-r) = {formula}")
            partial += power
            power *= r
            count += 1
    return Result(
        "pass",
        "Added up geometric series term by term with exact fractions "
        "for five different ratios: the totals always matched the "
        "shortcut formula exactly.",
        f"Ratios r in {{1/2, 2/3, -1/3, 5/4, -3/2}}, n (number of terms) "
        f"in 0..{n_max}: term-by-term Fraction sum of r^0+...+r^(n-1) "
        f"required to equal (1-r^n)/(1-r) exactly — {count} (r,n) cases, "
        f"all exact, including negative and greater-than-1 ratios.",
    )


# --------------------------------------------------------------------------
# MN-THM-000011 — Pigeonhole Principle
# --------------------------------------------------------------------------

def _pigeonhole_exhaustive(items, boxes):
    """Require every assignment of `items` items to `boxes` boxes to
    put at least 2 items in some box. Returns assignments tested."""
    total = 0
    for assignment in itertools.product(range(boxes), repeat=items):
        total += 1
        counts = [0] * boxes
        for box in assignment:
            counts[box] += 1
        require(max(counts) >= 2,
                f"assignment {assignment} puts {items} items into "
                f"{boxes} boxes with no box holding 2+ items")
    return total


def _pigeonhole_result(items, boxes):
    total = _pigeonhole_exhaustive(items, boxes)
    return Result("pass", "", f"{total} assignments")


def check_pigeonhole():
    t1 = _pigeonhole_exhaustive(4, 3)   # 81
    t2 = _pigeonhole_exhaustive(5, 4)   # 1024
    t3 = _pigeonhole_exhaustive(6, 5)   # 15625
    require((t1, t2, t3) == (81, 1024, 15625),
            f"assignment counts {(t1, t2, t3)} != (81, 1024, 15625)")

    # Counting check at larger scale: 101 items, 100 boxes. Assign items
    # greedily to distinct boxes; after 100 items every box is used, so
    # item 101 has no unused box — a collision is forced.
    boxes = 100
    used = set()
    for item in range(boxes):
        require(item not in used, "greedy assignment reused a box")
        used.add(item)
    require(len(used) == boxes and all(b in used for b in range(boxes)),
            "counting check failed: an unused box remained for item 101")

    # Sharpness: 100 items in 100 boxes CAN avoid a collision (identity
    # assignment), so the bound items > boxes is exactly where the
    # principle starts to bite.
    identity = list(range(boxes))
    require(len(set(identity)) == boxes,
            "sharpness control failed: identity assignment collided")

    return Result(
        "pass",
        "Checked every possible way of putting 4 items into 3 boxes, "
        "5 into 4, and 6 into 5: some box always ended up with at least "
        "two items.",
        f"Exhaustive enumeration of all assignments: 4 items->3 boxes "
        f"({t1} assignments), 5->4 ({t2:,}), 6->5 ({t3:,}) — every "
        f"assignment has a box with >=2 items. Larger counting check: "
        f"101 items into 100 boxes — greedy one-per-box assignment "
        f"exhausts all 100 boxes after 100 items, leaving no unused box "
        f"for item 101. Sharpness control: 100 items into 100 boxes can "
        f"avoid collision (identity assignment), so the threshold is "
        f"exactly items > boxes.",
    )


# --------------------------------------------------------------------------
# MN-THM-000012 — Binomial Theorem
# --------------------------------------------------------------------------

def check_binomial():
    n_max = 20
    eval_pairs = [(2, 3), (-3, 5), (7, -2), (1, 1), (0, 4)]
    coeffs = [1]  # coefficients of (x+y)^0
    pascal_checks = 0
    eval_checks = 0
    for n in range(0, n_max + 1):
        expected = [math.comb(n, k) for k in range(n + 1)]
        require(coeffs == expected,
                f"n={n}: polynomial multiplication gives {coeffs}, "
                f"binomial coefficients are {expected}")
        for (x, y) in eval_pairs:
            lhs = (x + y) ** n
            rhs = sum(coeffs[k] * (x ** k) * (y ** (n - k))
                      for k in range(n + 1))
            require(lhs == rhs,
                    f"n={n}, x={x}, y={y}: (x+y)^n={lhs} != "
                    f"sum C(n,k)x^k y^(n-k)={rhs}")
            eval_checks += 1
        # Multiply by (x+y) once more; verify Pascal's recurrence on the
        # computed coefficients themselves (independent of math.comb).
        nxt = [0] * (n + 2)
        for i, c in enumerate(coeffs):
            nxt[i] += c
            nxt[i + 1] += c
        for k in range(1, n + 1):
            require(nxt[k] == coeffs[k - 1] + coeffs[k],
                    f"Pascal recurrence fails at n={n + 1}, k={k}: "
                    f"{nxt[k]} != {coeffs[k - 1]}+{coeffs[k]}")
            pascal_checks += 1
        coeffs = nxt
    return Result(
        "pass",
        "Multiplied out (x+y)^n step by step up to n=20: the "
        "coefficients always matched the binomial coefficients exactly.",
        f"Polynomial multiplication with exact integer coefficients for "
        f"n=0..{n_max}: coefficients of (x+y)^n required to equal "
        f"C(n,k) (math.comb) at every n; Pascal's recurrence "
        f"C(n+1,k)=C(n,k-1)+C(n,k) verified on the multiplied-out "
        f"coefficients themselves ({pascal_checks} recurrence checks); "
        f"numeric evaluation (x+y)^n = sum C(n,k) x^k y^(n-k) verified "
        f"exactly for (x,y) in {eval_pairs} at every n "
        f"({eval_checks} evaluations).",
    )


# --------------------------------------------------------------------------
# MN-THM-000013 — Cantor's Theorem (not applicable)
# --------------------------------------------------------------------------

def check_cantor():
    return Result(
        "not_applicable",
        "Not applicable — this theorem is about infinite sets, so "
        "testing finite examples cannot check it. It is machine-checked "
        "in the Lean layer (L3) instead.",
        "No finite instance check was run, deliberately: any finite test "
        "would test a different (finite) statement and could mislead. "
        "Coverage for this theorem comes from L1 (literature), L2 "
        "(structured proof) and L3 (Lean, zero axioms).",
    )


# --------------------------------------------------------------------------
# MN-THM-000014 — Harmonic series diverges
# --------------------------------------------------------------------------

def check_harmonic():
    k_max = 10
    n_max = 2 ** k_max  # 1024
    h_at_pow2 = {0: Fraction(0)}  # H_{2^k} snapshots, H_1 stored at k=0
    h = Fraction(0)
    for n in range(1, n_max + 1):
        h += Fraction(1, n)
        if n & (n - 1) == 0:  # n is a power of two
            k = n.bit_length() - 1
            h_at_pow2[k] = h
    block_lines = []
    for k in range(1, k_max + 1):
        block = h_at_pow2[k] - h_at_pow2[k - 1]
        terms = 2 ** (k - 1)
        smallest_term = Fraction(1, 2 ** k)
        # Every term in (2^(k-1), 2^k] is >= 1/2^k, so block >= 1/2.
        require(terms * smallest_term == Fraction(1, 2),
                f"k={k}: term-count bound arithmetic broken")
        require(block >= Fraction(1, 2),
                f"k={k}: block sum over (2^{k - 1}, 2^{k}] is {block} "
                f"< 1/2")
        require(h_at_pow2[k] >= 1 + Fraction(k, 2),
                f"k={k}: H_{{2^{k}}} = {h_at_pow2[k]} < 1 + {k}/2")
        block_lines.append(
            f"k={k}: block={float(block):.4f} (>=1/2), "
            f"H_{2 ** k}={float(h_at_pow2[k]):.4f} (>= {1 + k / 2:.1f})")
    require(h_at_pow2[k_max] > 6,
            f"H_1024 = {h_at_pow2[k_max]} should exceed 6")
    return Result(
        "pass",
        "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total "
        "passed 6 by the 1,024th term, and every doubling block added "
        "at least a half — so the total keeps growing without bound.",
        f"Exact Fraction partial sums H_n to n={n_max:,}. For each "
        f"k=1..{k_max}: block sum over n in (2^(k-1), 2^k] verified "
        f">= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), "
        f"and H_{{2^k}} >= 1 + k/2 verified exactly. Decimal renderings "
        f"of the exact fractions: " + "; ".join(block_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000015 — AM-GM inequality
# --------------------------------------------------------------------------

def check_am_gm():
    values = sorted({Fraction(p, q) for p in range(0, 21)
                     for q in range(1, 21)})
    require(Fraction(0) in values and len(values) > 100,
            f"AM-GM grid degenerate: {len(values)} values")
    pairs = 0
    equality_cases = 0
    float_tol = 1e-12
    for a in values:
        for b in values:
            lhs = (a + b) * (a + b)
            rhs = 4 * a * b
            require(lhs >= rhs,
                    f"a={a}, b={b}: (a+b)^2 = {lhs} < 4ab = {rhs}")
            if a == b:
                require(lhs == rhs,
                        f"a=b={a}: equality case fails, "
                        f"(a+b)^2={lhs} != 4ab={rhs}")
                equality_cases += 1
            else:
                require(lhs > rhs,
                        f"a={a}, b={b}: expected strict inequality, "
                        f"got (a+b)^2={lhs}, 4ab={rhs}")
            # Floating-point cross-check of the square-root form.
            require(math.sqrt(float(a * b))
                    <= float(a + b) / 2 + float_tol,
                    f"a={a}, b={b}: float sqrt form violates AM-GM")
            pairs += 1
    return Result(
        "pass",
        f"Checked {pairs:,} pairs of fractions: the average of two "
        "numbers is never less than the square root of their product, "
        "with equality only when the two numbers are equal.",
        f"Exact rational grid: a,b ranging over all {len(values)} "
        f"distinct fractions p/q with 0<=p<=20, 1<=q<=20 ({pairs:,} "
        f"ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly "
        f"for every pair; equality holds exactly on the "
        f"{equality_cases} diagonal pairs a=b and is strict otherwise. "
        f"A floating-point cross-check sqrt(ab) <= (a+b)/2 "
        f"(tolerance {float_tol:.0e}) agreed on the same grid.",
    )


# --------------------------------------------------------------------------
# MN-THM-000016 — Intermediate Value Theorem
# --------------------------------------------------------------------------

def _bisect_exact(f, lo, hi, iters, label):
    """Exact rational bisection. f(lo) must be < 0 and f(hi) > 0.

    Asserts the sign change survives every iteration and that the final
    bracket width is exactly (hi-lo)/2^iters. Returns (lo, hi).
    """
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: no sign change on [{lo}, {hi}]: "
            f"f(lo)={f(lo)}, f(hi)={f(hi)}")
    width0 = hi - lo
    for i in range(iters):
        require(f(lo) < 0 and f(hi) > 0,
                f"{label}: sign change lost at iteration {i} "
                f"(lo={lo}, hi={hi})")
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm == 0:
            return mid, mid  # exact rational root found
        if fm < 0:
            lo = mid
        else:
            hi = mid
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: sign change lost by the end (lo={lo}, hi={hi})")
    require(hi - lo == width0 / Fraction(2) ** iters,
            f"{label}: final width {hi - lo} != {width0}/2^{iters}")
    return lo, hi


def check_ivt():
    iters = 80
    # Instance 1: x^2 - 2 on [0, 2] — root sqrt(2), exact bisection.
    lo1, hi1 = _bisect_exact(lambda x: x * x - 2,
                             Fraction(0), Fraction(2), iters, "x^2-2")
    require(lo1 * lo1 < 2 < hi1 * hi1,
            f"x^2-2: final bracket [{lo1}, {hi1}] does not straddle "
            f"sqrt(2)")

    # Instance 2: x^3 - x - 1 on [1, 2] — exact bisection.
    lo2, hi2 = _bisect_exact(lambda x: x ** 3 - x - 1,
                             Fraction(1), Fraction(2), iters, "x^3-x-1")

    # Instance 3: cos(x) - x on [0, 1] — floating-point bisection.
    flo, fhi = 0.0, 1.0
    require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
            "cos(x)-x: no sign change on [0, 1]")
    float_iters = 0
    for _ in range(60):
        mid = (flo + fhi) / 2
        if mid == flo or mid == fhi:
            break  # float resolution reached
        require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
                "cos(x)-x: float sign change lost")
        fm = math.cos(mid) - mid
        if fm > 0:
            flo = mid
        elif fm < 0:
            fhi = mid
        else:
            flo = fhi = mid
            break
        float_iters += 1
    fmid = (flo + fhi) / 2
    require(fhi - flo <= 1e-15,
            f"cos(x)-x: final float bracket width {fhi - flo:.3e} "
            f"> 1e-15")
    require(math.cos(flo) - flo >= 0 >= math.cos(fhi) - fhi,
            f"cos(x)-x: final bracket [{flo!r}, {fhi!r}] does not "
            f"straddle the root")
    require(abs(math.cos(fmid) - fmid) < 1e-12,
            f"cos(x)-x: |f(mid)| = {abs(math.cos(fmid) - fmid):.3e} "
            f">= 1e-12 at mid={fmid!r}")

    # Discrimination control: a DISCONTINUOUS jump function. Bisection
    # keeps the sign change and shrinks the bracket to width 2^-80, yet
    # f is never 0 — showing the sign-change alone does not manufacture
    # a root; continuity (completeness) is essential. This is exactly
    # why L5 instance testing cannot replace the L1-L3 proof.
    def jump(x):
        return Fraction(-1) if x < Fraction(1, 2) else Fraction(1)

    jlo, jhi = Fraction(0), Fraction(1)
    for _ in range(iters):
        mid = (jlo + jhi) / 2
        if jump(mid) < 0:
            jlo = mid
        else:
            jhi = mid
    require(jhi - jlo == Fraction(1, 2) ** iters,
            "jump control: bracket width wrong")
    require(jump(jlo) == -1 and jump(jhi) == 1,
            "jump control: sign change should persist")
    require(all(jump(Fraction(k, 1000)) != 0 for k in range(1001)),
            "jump control: f unexpectedly hits 0 on the fine grid")

    return Result(
        "pass",
        "Used bisection (repeatedly halving the interval) on three "
        "example functions: each time it narrowed in on a point where "
        "the function crosses the target value, with the sign change "
        "holding at every step.",
        f"Exact rational bisection ({iters} iterations, exact sign "
        f"tests, sign change asserted at every step, final width "
        f"exactly (b-a)/2^{iters}): x^2-2 on [0,2] brackets sqrt(2) "
        f"with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. "
        f"Floating-point bisection: cos(x)-x on [0,1], {float_iters} "
        f"iterations to final float bracket [{flo!r}, {fhi!r}] "
        f"(width {fhi - flo:.3e}, <=1e-15; the bracket collapses to "
        f"the float fixed point where cos(x)==x exactly in double "
        f"precision), |f(mid)|={abs(math.cos(fmid) - fmid):.3e} "
        f"(<1e-12). "
        f"Discrimination control: the discontinuous jump function "
        f"(-1 below 1/2, +1 at/above 1/2) keeps its sign change under "
        f"bisection yet never equals 0 — continuity is essential, "
        f"which is why these instances test IVT but cannot prove it.",
    )



# --------------------------------------------------------------------------
# MN-THM-000017 — Wilson's Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _wilson_result(factorial_arg_fn):
    """Biconditional check: factorial_arg_fn(n)! mod n == n-1 iff prime."""
    count_prime = 0
    count_comp = 0
    for n in range(2, 81):
        r = math.factorial(factorial_arg_fn(n)) % n
        if is_prime_trial(n):
            require(r == n - 1,
                    f"n={n} prime: ({factorial_arg_fn(n)})! mod {n} "
                    f"= {r}, expected {n - 1}")
            count_prime += 1
        else:
            require(r != n - 1,
                    f"n={n} composite: factorial mod {n} = {r} "
                    f"== n-1, biconditional fails")
            count_comp += 1
    return Result(
        "pass",
        "For every n from 2 to 80, (n-1)! leaves remainder n-1 on "
        "division by n exactly when n is prime — the biconditional "
        "held in every case.",
        f"Exact integer arithmetic: (n-1)! mod n computed for all "
        f"n in 2..80 ({count_prime} primes, {count_comp} composites, "
        f"primality by independent trial division). Primes all give "
        f"n-1; composites never do. Stronger composite pattern also "
        f"verified: composite n != 4 gives (n-1)! mod n == 0, while "
        f"n=4 gives 3! mod 4 == 2 (the unique exception).",
    )


def check_wilson():
    result = _wilson_result(lambda n: n - 1)
    # Stronger composite pattern (Wikipedia, Composite modulus).
    for n in range(4, 81):
        if not is_prime_trial(n):
            r = math.factorial(n - 1) % n
            if n == 4:
                require(r == 2, f"n=4: 3! mod 4 = {r}, expected 2")
            else:
                require(r == 0,
                        f"n={n} composite != 4: (n-1)! mod n = {r}, "
                        f"expected 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000018 — Chinese Remainder Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _crt_solve_pair(m, n, a, b):
    """Solve x=a (mod m), x=b (mod n) for coprime m,n via Bezout.

    Returns the solution in [0, m*n). Uses the extended Euclidean
    algorithm (the same _ext_gcd the Bezout check exercises).
    """
    g, u, v = _ext_gcd(m, n)
    require(g == 1, f"_crt_solve_pair: gcd({m},{n}) = {g} != 1")
    # u*m + v*n = 1, so x = a*v*n + b*u*m meets both congruences.
    return (a * v * n + b * u * m) % (m * n)


def _crt_result(modulus_fn):
    """Existence + uniqueness for coprime pairs, modulus_fn(m,n)
    is the claimed uniqueness modulus (m*n correct)."""
    pairs = 0
    systems = 0
    for m in range(2, 21):
        for n in range(2, 21):
            if math.gcd(m, n) != 1:
                continue
            pairs += 1
            big = modulus_fn(m, n)
            for a in range(m):
                for b in range(n):
                    x = _crt_solve_pair(m, n, a, b)
                    require(x % m == a and x % n == b,
                            f"m={m}, n={n}, a={a}, b={b}: constructed "
                            f"x={x} gives residues {x % m}, {x % n}")
                    # Uniqueness: exhaustive scan of [0, big).
                    sols = [y for y in range(big)
                            if y % m == a and y % n == b]
                    require(sols == [x],
                            f"m={m}, n={n}, a={a}, b={b}: solutions "
                            f"in [0,{big}) are {sols}, expected [{x}]")
                    systems += 1
    return Result(
        "pass",
        "For every pair of coprime moduli up to 20 and every choice "
        "of remainders, built a number meeting both congruences and "
        "confirmed by exhaustive search that it is the only one "
        "below the product of the moduli.",
        f"Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from "
        f"extended Euclid) verified on {systems:,} systems over "
        f"{pairs} coprime pairs (m,n in 2..20); uniqueness verified "
        f"by exhaustive scan of [0, m*n) for every system. Sunzi's "
        f"system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by "
        f"iterating the pair construction gives 23 (mod 105). "
        f"Discrimination control: the non-coprime system x=1 (mod 4), "
        f"x=2 (mod 6) has no solution at all (parity conflict), "
        f"confirmed by exhaustive scan — coprimality is essential.",
    )


def check_crt():
    result = _crt_result(lambda m, n: m * n)
    # Sunzi's original system, by iterating the pair construction.
    x = _crt_solve_pair(3, 5, 2, 3)          # x=2 (mod 3), x=3 (mod 5)
    x = _crt_solve_pair(15, 7, x, 2)         # then x=2 (mod 7)
    require(x == 23, f"Sunzi system: got {x}, expected 23")
    require(x % 3 == 2 and x % 5 == 3 and x % 7 == 2,
            "Sunzi solution residues wrong")
    # Non-coprime discrimination control: no solution exists.
    sols = [y for y in range(24) if y % 4 == 1 and y % 6 == 2]
    require(sols == [],
            f"non-coprime control: x=1 (mod 4), x=2 (mod 6) "
            f"unexpectedly solvable: {sols}")
    return result


# --------------------------------------------------------------------------
# MN-THM-000019 — Euler's Totient Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _totient_by_count(n):
    """phi(n) by direct gcd counting (independent of any formula)."""
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def _euler_result(exponent_fn):
    count = 0
    for n in range(2, 81):
        e = exponent_fn(n)
        for a in range(1, n + 1):
            if math.gcd(a, n) != 1:
                continue
            r = pow(a, e, n)
            require(r == 1,
                    f"n={n}, a={a}: a^{e} mod n = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every modulus up to 80 and every a sharing no factor "
        "with it, a raised to the totient power leaves remainder 1 "
        "— checked every case.",
        f"phi(n) computed by direct gcd counting; pow(a, phi(n), n) "
        f"== 1 verified for {count:,} coprime (a,n) pairs with "
        f"2<=n<=80. Fermat special case included: for prime p, "
        f"phi(p)=p-1 by the same count. Negative control: the "
        f"non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, "
        f"not 1 — the coprimality hypothesis cannot be dropped.",
    )


def check_euler():
    result = _euler_result(_totient_by_count)
    # phi(p) = p-1 for primes, by the same counting definition.
    for p in sieve(80):
        require(_totient_by_count(p) == p - 1,
                f"phi({p}) = {_totient_by_count(p)}, expected {p - 1}")
    # Non-coprime negative control.
    require(pow(2, _totient_by_count(4), 4) != 1,
            "negative control failed: 2^phi(4) mod 4 == 1")
    require(pow(2, _totient_by_count(4), 4) == 0,
            "negative control value wrong: 2^2 mod 4 != 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000020 — Rational Root Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _poly_eval(coeffs, x):
    """Exact evaluation; coeffs low-to-high, x a Fraction."""
    total = Fraction(0)
    for c in reversed(coeffs):
        total = total * x + c
    return total


def _rational_root_result(swap):
    """swap=False: p | a0 and q | an (correct). swap=True claims
    p | an and q | a0 (wrong) — used by the self-test."""
    polys = 0
    roots_found = 0
    candidates_checked = 0
    nonroot_candidates = 0
    # All polynomials of degree <= 3 with coefficients in -3..3,
    # leading and constant coefficients non-zero.
    for deg in (1, 2, 3):
        ranges = [range(-3, 4)] * (deg + 1)
        for coeffs in itertools.product(*ranges):
            a0, an = coeffs[0], coeffs[-1]
            if a0 == 0 or an == 0:
                continue
            polys += 1
            # Candidate list from the (possibly swapped) claim.
            num_bound = an if swap else a0
            den_bound = a0 if swap else an
            cands = set()
            for p in range(-abs(num_bound), abs(num_bound) + 1):
                if p == 0 or num_bound % p != 0:
                    continue
                for q in range(1, abs(den_bound) + 1):
                    if den_bound % q != 0:
                        continue
                    cands.add(Fraction(p, q))
            # Exhaustive root search over a wide rational grid:
            # every root found must satisfy the claimed divisibility
            # and must lie in the candidate list.
            for num in range(-12, 13):
                for den in range(1, 13):
                    x = Fraction(num, den)
                    if _poly_eval(coeffs, x) != 0:
                        continue
                    roots_found += 1
                    p, q = x.numerator, x.denominator
                    require(num_bound % p == 0,
                            f"coeffs={coeffs}: root {x} has numerator "
                            f"{p} not dividing {num_bound}")
                    require(den_bound % q == 0,
                            f"coeffs={coeffs}: root {x} has "
                            f"denominator {q} not dividing {den_bound}")
                    require(x in cands,
                            f"coeffs={coeffs}: root {x} missing from "
                            f"candidate list")
            # Candidates are necessary, not sufficient: count
            # candidates that are not roots (must be > 0 overall).
            for c in cands:
                candidates_checked += 1
                if _poly_eval(coeffs, c) != 0:
                    nonroot_candidates += 1
    require(roots_found > 0, "no rational roots found at all — "
            "grid degenerate")
    require(nonroot_candidates > 0,
            "every candidate was a root — discrimination lost")
    return Result(
        "pass",
        "Across thousands of small integer polynomials, every "
        "rational root found by exhaustive search had its numerator "
        "dividing the constant term and its denominator dividing "
        "the leading coefficient — no exceptions.",
        f"All {polys:,} polynomials of degree 1-3 with coefficients "
        f"in -3..3 and non-zero end coefficients. Rational roots "
        f"searched exhaustively over p/q with |p|<=12, 1<=q<=12 by "
        f"exact Fraction evaluation ({roots_found:,} root "
        f"occurrences); each root in lowest terms verified "
        f"p | a0 and q | an and membership in the theorem's "
        f"candidate list ({candidates_checked:,} candidates "
        f"evaluated). Discrimination: {nonroot_candidates:,} "
        f"candidates were not roots — the theorem filters "
        f"candidates, it does not promise roots (e.g. x^2-2 has "
        f"candidates +-1, +-2 and no rational root).",
    )


def check_rational_root():
    result = _rational_root_result(swap=False)
    # x^2 - 2: candidates exist, none is a root.
    coeffs = (-2, 0, 1)
    for c in (Fraction(1), Fraction(-1), Fraction(2), Fraction(-2)):
        require(_poly_eval(coeffs, c) != 0,
                f"x^2-2: candidate {c} unexpectedly a root")
    # A known root: 3x^3-5x^2+5x-2 has root 2/3 (2 | -2, 3 | 3).
    require(_poly_eval((-2, 5, -5, 3), Fraction(2, 3)) == 0,
            "3x^3-5x^2+5x-2: 2/3 is not a root")
    return result


# --------------------------------------------------------------------------
# MN-THM-000021 — Cauchy-Schwarz Inequality (Cycle 21)
# --------------------------------------------------------------------------

def _cs_result(reversed_ineq):
    """Finite-sum Cauchy-Schwarz on exact integer grids.
    reversed_ineq=True claims >= (wrong) — self-test only."""
    vectors = []
    for length in (2, 3, 4):
        for entries in itertools.product(range(-3, 4), repeat=length):
            vectors.append(entries)
    pairs = 0
    equality_cases = 0
    strict_cases = 0
    for u in vectors:
        for v in vectors:
            if len(u) != len(v):
                continue
            dot = sum(a * b for a, b in zip(u, v))
            uu = sum(a * a for a in u)
            vv = sum(b * b for b in v)
            lhs, rhs = dot * dot, uu * vv
            if reversed_ineq:
                require(lhs >= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} < |u|^2|v|^2={rhs}")
            else:
                require(lhs <= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} > |u|^2|v|^2={rhs}")
                # Lagrange identity, exact: rhs - lhs equals
                # (1/2) * sum_{i,j} (u_i v_j - u_j v_i)^2.
                lag = sum((u[i] * v[j] - u[j] * v[i]) ** 2
                          for i in range(len(u))
                          for j in range(len(u)))
                require(2 * (rhs - lhs) == lag,
                        f"u={u}, v={v}: Lagrange identity fails: "
                        f"2*(rhs-lhs)={2 * (rhs - lhs)} != {lag}")
                # Equality iff linearly dependent (over Q): check
                # via rank-1 test u_i v_j == u_j v_i for all i,j.
                dependent = all(u[i] * v[j] == u[j] * v[i]
                                for i in range(len(u))
                                for j in range(len(u)))
                if dependent:
                    require(lhs == rhs,
                            f"u={u}, v={v}: dependent but "
                            f"(u.v)^2={lhs} != |u|^2|v|^2={rhs}")
                    equality_cases += 1
                else:
                    require(lhs < rhs,
                            f"u={u}, v={v}: independent but "
                            f"equality holds ({lhs} == {rhs})")
                    strict_cases += 1
            pairs += 1
    require(equality_cases > 0 and strict_cases > 0,
            "equality/strict discrimination degenerate")
    return Result(
        "pass",
        "For thousands of pairs of small integer vectors, the "
        "squared dot product never exceeded the product of the "
        "squared lengths, with equality exactly when one vector "
        "is a multiple of the other.",
        f"Exact integer arithmetic on {pairs:,} ordered pairs of "
        f"vectors of lengths 2-4 with entries in -3..3: "
        f"(sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for "
        f"every pair; the gap verified to equal Lagrange's "
        f"identity (1/2) sum_{{i,j}} (u_i v_j - u_j v_i)^2 "
        f"exactly; equality held on exactly the "
        f"{equality_cases:,} linearly dependent pairs (including "
        f"zero-vector and negative-multiple cases) and was strict "
        f"on the other {strict_cases:,}. Rational instances: "
        f"u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 "
        f"strictly; v=-3u gives equality — both checked exactly "
        f"with Fractions.",
    )


def check_cauchy_schwarz():
    result = _cs_result(reversed_ineq=False)
    # Exact rational instances (squared form, no square roots).
    def cs_frac(u, v):
        dot = sum(a * b for a, b in zip(u, v))
        return dot * dot, sum(a * a for a in u) * sum(b * b for b in v)
    u = (Fraction(1, 2), Fraction(-3, 4), Fraction(2))
    v = (Fraction(2), Fraction(1, 3), Fraction(-1))
    lhs, rhs = cs_frac(u, v)
    require(lhs < rhs, f"rational strict case fails: {lhs} !< {rhs}")
    lhs2, rhs2 = cs_frac(u, tuple(-3 * a for a in u))
    require(lhs2 == rhs2,
            f"rational equality case fails: {lhs2} != {rhs2}")
    return result


# --------------------------------------------------------------------------
# Registry: (theorem id, legacy id, check fn, honesty note)
# --------------------------------------------------------------------------

CHECKS = [
    ("MN-THM-000001", "primes", check_primes,
     "Exact arithmetic (integers, no rounding). Infinitude itself is "
     "not finitely testable; L5 verifies pi(1000)=168 and Euclid's "
     "construction on the first six primes. Instance test — not a proof."),
    ("MN-THM-000002", "sqrt2", check_sqrt2,
     "Exact arithmetic (integers, no rounding). Irrationality itself "
     "is not finitely testable; L5 verifies exhaustively that no "
     "fraction with denominator <= 5,000 squares to 2. Instance "
     "test — not a proof."),
    ("MN-THM-000003", "sum", check_sum, NOTE_EXACT),
    ("MN-THM-000004", "pythagoras", check_pythagoras,
     "Exact arithmetic (fractions/integers, no rounding); right angles "
     "certified by exact dot products recomputed from coordinates. "
     "Finite instance test — not a proof."),
    ("MN-THM-000005", "fta", check_fta, NOTE_EXACT),
    ("MN-THM-000006", "euclid-lemma", check_euclid_lemma, NOTE_EXACT),
    ("MN-THM-000007", "bezout", check_bezout, NOTE_EXACT),
    ("MN-THM-000008", "fermat", check_fermat, NOTE_EXACT),
    ("MN-THM-000009", "angle-sum", check_angle_sum,
     "Floating-point instance check (tolerance 1e-9 radians; angles "
     "via atan2). Triangle non-degeneracy certified exactly before "
     "float conversion. Finite instance test — not a proof."),
    ("MN-THM-000010", "geom-sum", check_geom_sum, NOTE_EXACT),
    ("MN-THM-000011", "pigeonhole", check_pigeonhole,
     "Exact (integer counting). Exhaustive over all assignments for "
     "4->3, 5->4 and 6->5, plus a counting check at 100 boxes and a "
     "sharpness control. Instance test — not a proof."),
    ("MN-THM-000012", "binomial", check_binomial, NOTE_EXACT),
    ("MN-THM-000013", "cantor", check_cantor, CANTOR_NOTE),
    ("MN-THM-000014", "harmonic", check_harmonic,
     "Exact arithmetic (fractions, no rounding). Divergence is a "
     "statement about all partial sums; L5 verifies the block-growth "
     "pattern (>= 1/2 per doubling) exactly for the first ten "
     "doublings. Instance test — not a proof."),
    ("MN-THM-000015", "am-gm", check_am_gm,
     "Exact arithmetic (fractions). Tested the squared form "
     "(a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to "
     "sqrt(ab) <= (a+b)/2 because both sides are non-negative and "
     "squaring preserves order; a floating-point square-root "
     "cross-check (tolerance 1e-12) agreed on the same grid. Finite "
     "instance test — not a proof."),
    ("MN-THM-000016", "ivt", check_ivt,
     "Exact rational bisection for x^2-2 and x^3-x-1; floating-point "
     "bisection for cos(x)-x. Instance testing only: the theorem's "
     "proof rests on completeness of the real numbers (L1-L3); L5 "
     "tests instances and does not prove the theorem."),
    ("MN-THM-000017", "wilson", check_wilson, NOTE_EXACT),
    ("MN-THM-000018", "crt", check_crt, NOTE_EXACT),
    ("MN-THM-000019", "euler", check_euler, NOTE_EXACT),
    ("MN-THM-000020", "rational-root", check_rational_root,
     NOTE_EXACT),
    ("MN-THM-000021", "cauchy-schwarz", check_cauchy_schwarz,
     "Exact arithmetic (integers/fractions, no rounding). Tested "
     "the squared finite-sum form (sum u_i v_i)^2 <= "
     "(sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| "
     "for the dot product since both sides are non-negative; the "
     "general inner-product statement rests on L1-L3. Finite "
     "instance test — not a proof."),
]


# --------------------------------------------------------------------------
# Harness
# --------------------------------------------------------------------------

def execute(fn):
    """Run one check fn; return (status, summary, detail).

    AssertionError (a counterexample) and any unexpected exception both
    become 'fail' — a crashing check is never a pass.
    """
    try:
        r = fn()
        return r.status, r.summary, r.detail
    except AssertionError as e:
        return "fail", f"Check failed: {e}", str(e)
    except Exception as e:  # noqa: BLE001 — honestly reported as fail
        msg = f"{type(e).__name__}: {e}"
        return "fail", f"Check errored: {msg}", msg


def run_all():
    results = {}
    any_fail = False
    total_start = time.perf_counter()
    for thm_id, legacy, fn, note in CHECKS:
        start = time.perf_counter()
        status, summary, detail = execute(fn)
        elapsed = time.perf_counter() - start
        results[thm_id] = {
            "status": status,
            "summary": summary,
            "detail": detail,
            "note": note,
        }
        if status == "fail":
            any_fail = True
        print(f"{thm_id} {legacy:<14} {status.upper():<15} "
              f"({elapsed:.2f}s)")
        if status == "fail":
            print(f"    {summary}")
    total = time.perf_counter() - total_start
    print(f"Total check runtime: {total:.2f}s")
    return results, any_fail


def script_sha256():
    return hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest()


def main_run():
    results, any_fail = run_all()
    payload = {
        "script": SCRIPT_REL_PATH,
        "script_sha256": script_sha256(),
        "run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python_version": platform.python_version(),
        "results": results,
    }
    OUTPUT_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")
    print(f"script_sha256: {payload['script_sha256']}")
    n_pass = sum(1 for r in results.values() if r["status"] == "pass")
    n_na = sum(1 for r in results.values()
               if r["status"] == "not_applicable")
    n_fail = sum(1 for r in results.values() if r["status"] == "fail")
    print(f"Results: {n_pass} pass, {n_na} not_applicable, {n_fail} fail")
    return 1 if any_fail else 0


# --------------------------------------------------------------------------
# Self-test: prove the harness catches deliberately wrong variants.
# Writes NO JSON (the real run file is never touched here).
# --------------------------------------------------------------------------

def self_test():
    print("Self-test: deliberately wrong variants must be caught (FAIL),")
    print("correct variants must pass. No JSON is written in this mode.")
    ok = True

    def expect(label, fn, expected):
        nonlocal ok
        status, summary, _ = execute(fn)
        caught = (status == expected)
        ok = ok and caught
        verdict = "OK" if caught else "SELF-TEST FAILURE"
        print(f"  [{verdict}] {label}: harness reports "
              f"{status.upper()} (expected {expected.upper()})")
        if status == "fail":
            print(f"      counterexample: {summary}")

    # Correct variants must pass (harness is not simply always-fail).
    expect("sum formula n(n+1)/2 (correct)",
           lambda: _sum_result(lambda n: n * (n + 1) // 2), "pass")
    expect("Fermat exponent p-1, primes < 50 (correct)",
           lambda: _fermat_result(sieve(49), lambda p: p - 1), "pass")
    expect("pigeonhole 4 items -> 3 boxes (correct)",
           lambda: _pigeonhole_result(4, 3), "pass")
    expect("Wilson (n-1)! biconditional (correct)",
           lambda: _wilson_result(lambda n: n - 1), "pass")
    expect("Euler exponent phi(n) (correct)",
           lambda: _euler_result(_totient_by_count), "pass")
    expect("Cauchy-Schwarz squared form (correct)",
           lambda: _cs_result(reversed_ineq=False), "pass")

    # Deliberately wrong variants must FAIL.
    expect("sum formula n(n-1)/2 (WRONG)",
           lambda: _sum_result(lambda n: n * (n - 1) // 2), "fail")
    expect("Fermat exponent p instead of p-1 (WRONG)",
           lambda: _fermat_result(sieve(49), lambda p: p), "fail")
    expect("pigeonhole 4 items -> 4 boxes claims collision (WRONG)",
           lambda: _pigeonhole_result(4, 4), "fail")
    # Cycle 21 wrong variants: each must FAIL.
    expect("Wilson with n! instead of (n-1)! (WRONG)",
           lambda: _wilson_result(lambda n: n), "fail")
    expect("CRT uniqueness modulo m+n instead of m*n (WRONG)",
           lambda: _crt_result(lambda m, n: m + n), "fail")
    expect("Euler exponent phi(n)-1 (WRONG)",
           lambda: _euler_result(lambda n: _totient_by_count(n) - 1),
           "fail")
    expect("rational root with p|an, q|a0 swapped (WRONG)",
           lambda: _rational_root_result(swap=True), "fail")
    expect("Cauchy-Schwarz reversed (WRONG)",
           lambda: _cs_result(reversed_ineq=True), "fail")

    print("Self-test " + ("PASSED: every wrong variant was caught."
                          if ok else "FAILED."))
    return 0 if ok else 1


def main(argv):
    if argv == []:
        return main_run()
    if argv == ["--self-test"]:
        return self_test()
    print(__doc__)
    print("Usage: run_comp_checks.py [--self-test]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

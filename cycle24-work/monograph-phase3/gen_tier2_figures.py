#!/usr/bin/env python3
"""Tier 2 exact SVG figures (Phase 3, v32). Every plotted
coordinate is computed here from the stated function/values;
captions carry the exact numbers. Appends to model/figures.json
(registry 9 -> 20). Idempotent: refuses if a Tier 2 id exists."""
import json, math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "model" / "figures.json"

def pts(fn, xs, X, Y):
    return " ".join(f"{X(x):.1f},{Y(fn(x)):.1f}" for x in xs)

def svg(body, label, w=460, vb="0 0 340 200"):
    return (f'<svg viewBox="{vb}" width="{w}" role="img" '
            f'aria-label="{label}"><g fill="none" '
            f'stroke="currentColor" stroke-width="1.5">{body}</g></svg>')

def txt(x, y, s, size=12, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}"{a} font-family="Georgia,serif" '
            f'font-size="{size}" fill="currentColor" stroke="none">{s}</text>')

def axes(X, Y, x0, x1, y0, y1):
    return (f'<path d="M{X(x0):.0f} {Y(0):.0f} H{X(x1):.0f} '
            f'M{X(0) if x0<=0<=x1 else X(x0):.0f} {Y(y0):.0f} '
            f'V{Y(y1):.0f}" stroke-width="1"/>')

F = []
def add(tid, caption, alt, body, label, verified, w=460, vb="0 0 340 200"):
    F.append({"theorem_legacy_id": tid, "caption": caption,
              "alt_text": alt, "provenance_type": "deterministic-svg",
              "svg": svg(body, label, w, vb), "verified_by": verified})

# --- IVT: f(x)=x^2-2 on [0,2], root sqrt2 ---
X = lambda x: 50 + 130 * x; Y = lambda y: 100 - 38 * y
c = math.sqrt(2)
body = axes(X, Y, 0, 2.15, -2.4, 2.4)
body += f'<polyline points="{pts(lambda x: x*x-2, [i/20 for i in range(41)], X, Y)}" stroke-width="2"/>'
body += f'<path d="M{X(c):.1f} {Y(0):.0f} V{Y(-2.2):.0f}" stroke-dasharray="4 3"/>'
body += f'<circle cx="{X(c):.1f}" cy="{Y(0):.0f}" r="4" fill="currentColor"/>'
body += txt(X(0)-4, Y(-2)+4, "f(0) = −2"); body += txt(X(2)-52, Y(2)-8, "f(2) = 2")
body += txt(X(c)-16, Y(-2.2)+16, "c = √2"); body += txt(X(2.15)-14, Y(0)+16, "x")
add("ivt",
 "Figure 1. f(x) = x² − 2 on [0, 2]: f(0) = −2 < 0 < 2 = f(2), so the "
 "Intermediate Value Theorem gives a point c with f(c) = 0 — here "
 "c = √2 ≈ 1.414. A continuous graph cannot jump over a value.",
 "Parabola x squared minus 2 crossing zero at root 2 between f of 0 equals minus 2 and f of 2 equals 2.",
 body, "Intermediate value theorem example",
 "Muse (f(x)=x^2-2 plotted exactly; f(0)=-2, f(2)=2, root sqrt(2)=1.41421)")

# --- Rolle: f(x)=x^2-2x on [0,2] ---
X = lambda x: 60 + 110 * x; Y = lambda y: 70 - 55 * y
body = axes(X, Y, 0, 2.2, -1.3, 0.6)
body += f'<polyline points="{pts(lambda x: x*x-2*x, [i/20 for i in range(41)], X, Y)}" stroke-width="2"/>'
body += f'<path d="M{X(0.45):.0f} {Y(-1):.0f} H{X(1.55):.0f}" stroke-dasharray="5 3"/>'
body += f'<circle cx="{X(1):.0f}" cy="{Y(-1):.0f}" r="4" fill="currentColor"/>'
body += txt(X(0)-34, Y(0)-8, "f(0) = 0"); body += txt(X(2)-6, Y(0)-8, "f(2) = 0")
body += txt(X(1)+10, Y(-1)+16, "c = 1, f′(c) = 0")
add("rolle",
 "Figure 1. f(x) = x² − 2x on [0, 2] with f(0) = f(2) = 0. Rolle's "
 "Theorem gives an interior point with horizontal tangent — here "
 "c = 1, where f′(x) = 2x − 2 vanishes and f(1) = −1.",
 "Parabola returning to zero at both ends with horizontal tangent at its minimum x equals 1.",
 body, "Rolle theorem example",
 "Muse (f(x)=x^2-2x exact; f(0)=f(2)=0, f'(1)=0, f(1)=-1)")

# --- MVT: f(x)=x^2 on [0,2], secant slope 2, tangent at c=1 ---
X = lambda x: 50 + 120 * x; Y = lambda y: 175 - 38 * y
body = axes(X, Y, 0, 2.2, 0, 4.4)
body += f'<polyline points="{pts(lambda x: x*x, [i/20 for i in range(41)], X, Y)}" stroke-width="2"/>'
body += f'<path d="M{X(0):.0f} {Y(0):.0f} L{X(2):.0f} {Y(4):.0f}" stroke-dasharray="6 4"/>'
body += f'<path d="M{X(0.35):.0f} {Y(2*0.35-1):.0f} L{X(1.65):.0f} {Y(2*1.65-1):.0f}"/>'
body += f'<circle cx="{X(1):.0f}" cy="{Y(1):.0f}" r="4" fill="currentColor"/>'
body += txt(X(1.55), Y(3.4), "secant slope 2"); body += txt(X(0.15), Y(0.9), "tangent at c = 1")
body += txt(X(2)-8, Y(0)+16, "2")
add("mvt",
 "Figure 1. f(x) = x² on [0, 2]: the secant slope is "
 "(f(2) − f(0))/(2 − 0) = 4/2 = 2. The Mean Value Theorem gives "
 "c with f′(c) = 2 — here c = 1, since f′(x) = 2x. The tangent "
 "there is parallel to the secant.",
 "Parabola x squared with dashed secant from origin to 2,4 and parallel tangent at x equals 1.",
 body, "Mean value theorem example",
 "Muse (secant slope (4-0)/2=2 exact; tangent y=2x-1 at c=1 parallel)")

# --- Squeeze: -x^2 <= x^2 sin(1/x) <= x^2 ---
X = lambda x: 170 + 140 * x; Y = lambda y: 105 - 75 * y
xs = [i/40 for i in range(-40, 41) if i != 0]
body = axes(X, Y, -1.1, 1.1, -1.15, 1.15)
body += f'<polyline points="{pts(lambda x: x*x, [i/20 for i in range(-20,21)], X, Y)}" stroke-dasharray="5 3"/>'
body += f'<polyline points="{pts(lambda x: -x*x, [i/20 for i in range(-20,21)], X, Y)}" stroke-dasharray="5 3"/>'
body += f'<polyline points="{pts(lambda x: x*x*math.sin(1/x), xs, X, Y)}" stroke-width="2"/>'
body += txt(X(0.55), Y(0.55), "x²"); body += txt(X(0.55), Y(-0.75), "−x²")
body += txt(X(-1.05), Y(0.95), "x² sin(1/x)")
add("squeeze",
 "Figure 1. −x² ≤ x² sin(1/x) ≤ x² for x ≠ 0, since |sin(1/x)| ≤ 1. "
 "Both bounds tend to 0 as x → 0, so by the Squeeze Theorem "
 "x² sin(1/x) → 0 too — trapped between two curves that meet.",
 "Oscillating curve x squared sine of 1 over x trapped between dashed parabolas x squared and minus x squared.",
 body, "Squeeze theorem example",
 "Muse (bound |x^2 sin(1/x)| <= x^2 exact; curves computed pointwise)")

# --- EVT: f(x)=x^3-3x on [-2,2], max 2 min -2 ---
X = lambda x: 170 + 68 * x; Y = lambda y: 100 - 34 * y
body = axes(X, Y, -2.2, 2.2, -2.5, 2.5)
body += f'<polyline points="{pts(lambda x: x**3-3*x, [i/20 for i in range(-40,41)], X, Y)}" stroke-width="2"/>'
for px, py in ((-1, 2), (1, -2), (2, 2), (-2, -2)):
    body += f'<circle cx="{X(px):.0f}" cy="{Y(py):.0f}" r="4" fill="currentColor"/>'
body += f'<path d="M{X(-2.2):.0f} {Y(2):.0f} H{X(2.2):.0f}" stroke-dasharray="4 3" stroke-width="1"/>'
body += f'<path d="M{X(-2.2):.0f} {Y(-2):.0f} H{X(2.2):.0f}" stroke-dasharray="4 3" stroke-width="1"/>'
body += txt(X(-2.15), Y(2)-8, "max M = 2"); body += txt(X(1.15), Y(-2)+16, "min m = −2")
body += txt(X(-2)-6, Y(0)+16, "−2"); body += txt(X(2)-4, Y(0)+16, "2")
add("evt",
 "Figure 1. f(x) = x³ − 3x on the closed interval [−2, 2] attains a "
 "maximum M = 2 (at x = −1 and x = 2) and a minimum m = −2 (at "
 "x = 1 and x = −2), as the Extreme Value Theorem guarantees for "
 "every continuous function on a closed bounded interval.",
 "Cubic on minus 2 to 2 reaching maximum 2 and minimum minus 2, dashed lines at both extremes.",
 body, "Extreme value theorem example",
 "Muse (f(-1)=f(2)=2, f(1)=f(-2)=-2 exact; f'=3x^2-3)")

# --- FTC: integral of 2x on [0,2] = 4 ---
X = lambda x: 60 + 115 * x; Y = lambda y: 170 - 34 * y
body = axes(X, Y, 0, 2.3, 0, 4.6)
body += (f'<path d="M{X(0):.0f} {Y(0):.0f} L{X(2):.0f} {Y(4):.0f} '
         f'L{X(2):.0f} {Y(0):.0f} Z" fill="currentColor" fill-opacity="0.14"/>')
body += f'<path d="M{X(0):.0f} {Y(0):.0f} L{X(2.15):.0f} {Y(4.3):.0f}" stroke-width="2"/>'
body += txt(X(1.55), Y(4.15), "f(x) = 2x"); body += txt(X(0.75), Y(0.7), "area = 4")
body += txt(X(2)-6, Y(0)+16, "2"); body += txt(X(0)-22, Y(4)+4, "4")
add("fundamental-theorem-of-calculus",
 "Figure 1. ∫₀² 2x dx is the shaded triangle's area, "
 "½ × 2 × 4 = 4. With antiderivative F(x) = x², the Fundamental "
 "Theorem of Calculus gives the same number: F(2) − F(0) = 4 − 0 = 4. "
 "Accumulation and antidifferentiation are inverse operations.",
 "Line 2x from origin to 2,4 with shaded triangle beneath, area 4.",
 body, "Fundamental theorem of calculus example",
 "Muse (triangle area 1/2*2*4=4 exact; F(2)-F(0)=4-0=4)")

# --- Bolzano-Weierstrass: x_n = (-1)^n (1 - 1/(n+1)) ---
X = lambda n: 45 + 23 * n; Y = lambda y: 100 - 68 * y
seq = [((-1) ** n) * (1 - 1 / (n + 1)) for n in range(1, 13)]
body = axes(X, Y, 0, 12.6, -1.25, 1.25)
body += f'<path d="M{X(0):.0f} {Y(1):.0f} H{X(12.6):.0f} M{X(0):.0f} {Y(-1):.0f} H{X(12.6):.0f}" stroke-dasharray="4 3" stroke-width="1"/>'
for n, v in enumerate(seq, 1):
    fill = ' fill="currentColor"' if n % 2 == 0 else ' fill="none"'
    body += f'<circle cx="{X(n):.0f}" cy="{Y(v):.1f}" r="4"{fill}/>'
body += txt(X(9.2), Y(1)-8, "even terms → 1"); body += txt(X(9.2), Y(-1)+18, "odd terms → −1")
body += txt(X(0)-30, Y(1)+4, "1"); body += txt(X(0)-34, Y(-1)+4, "−1")
add("bolzano-weierstrass",
 "Figure 1. The bounded sequence xₙ = (−1)ⁿ(1 − 1/(n+1)) never "
 "converges, but its even terms tend to 1 and its odd terms to −1. "
 "Bolzano–Weierstrass says this is general: every bounded sequence "
 "of real numbers has a convergent subsequence.",
 "Alternating sequence points approaching dashed lines at 1 and minus 1, even terms filled.",
 body, "Bolzano Weierstrass example",
 "Muse (x_n=(-1)^n(1-1/(n+1)) computed exactly for n=1..12; subsequences -> +/-1)")

# --- Completeness: sup{x : x^2<2} = sqrt2 ---
X = lambda x: 30 + 150 * x; Y0 = 95
body = f'<path d="M{X(0):.0f} {Y0} H{X(2.05):.0f}" stroke-width="1"/>'
body += (f'<path d="M{X(0):.0f} {Y0} H{X(math.sqrt(2)):.1f}" '
         f'stroke-width="7" stroke-opacity="0.35"/>')
for v, lab in ((0, "0"), (1, "1"), (1.4, "1.4"), (1.5, "1.5"), (2, "2")):
    body += f'<path d="M{X(v):.1f} {Y0-7} V{Y0+7}"/>'
    body += txt(X(v)-8, Y0+24, lab)
body += f'<circle cx="{X(math.sqrt(2)):.1f}" cy="{Y0}" r="5" fill="currentColor"/>'
body += txt(X(math.sqrt(2))-58, Y0-22, "sup S = √2 ≈ 1.414")
body += txt(X(0.12), Y0-22, "S = {x : x² &lt; 2}")
add("completeness",
 "Figure 1. S = {x : x² < 2} is bounded above, and completeness of "
 "ℝ gives it a least upper bound: sup S = √2 ≈ 1.414. Over ℚ alone "
 "there is a gap — no rational number is the least upper bound. "
 "That gap-filling property is what makes ℝ complete.",
 "Number line with set of x where x squared less than 2 shaded up to supremum root 2.",
 body, "Completeness least upper bound example",
 "Muse (marks at exact linear scale; sqrt(2)=1.41421; sup of {x:x^2<2})",
 vb="0 0 340 150")

# --- Archimedean: multiples of 1/2 exceed 3 ---
X = lambda x: 30 + 82 * x; Y0 = 90
body = f'<path d="M{X(0):.0f} {Y0} H{X(3.75):.0f}" stroke-width="1"/>'
for n in range(0, 8):
    v = n / 2
    body += f'<path d="M{X(v):.0f} {Y0-7} V{Y0+7}"/>'
    body += txt(X(v)-14, Y0+24, f"{n} × ½" if n else "0", size=11)
body += f'<circle cx="{X(3.5):.0f}" cy="{Y0}" r="5" fill="currentColor"/>'
body += txt(X(2.55), Y0-24, "7 × ½ = 3.5 > 3")
add("archimedean",
 "Figure 1. Multiples of ½ march past any bound: 7 × ½ = 3.5 > 3. "
 "The Archimedean property says this always happens — for any "
 "positive step ε and any target y, some whole number n has "
 "nε > y. There are no infinitely large or infinitesimal reals.",
 "Number line with multiples of one half up to 7 halves equals 3.5 passing 3.",
 body, "Archimedean property example",
 "Muse (multiples n/2 exact for n=0..7; 7/2=3.5>3)",
 vb="0 0 340 140")

# --- Harmonic: partial sums + grouping ---
H = [sum(Fraction(1, k) for k in range(1, n + 1)) for n in range(1, 9)]
X = lambda n: 45 + 36 * n; Y = lambda y: 175 - 52 * y
body = axes(X, Y, 0, 8.6, 0, 3.1)
body += f'<polyline points="{pts(lambda n: float(H[int(n)-1]), range(1, 9), X, Y)}" stroke-width="2"/>'
for n, h in enumerate(H, 1):
    body += f'<circle cx="{X(n):.0f}" cy="{Y(float(h)):.1f}" r="3.5" fill="currentColor"/>'
body += txt(X(5.4), Y(2.95), "H₈ = 761/280 ≈ 2.72")
body += txt(X(0.6), Y(1.25), "H₁ = 1"); body += txt(X(8)-6, Y(0)+16, "8")
add("harmonic",
 "Figure 1. Partial sums Hₙ = 1 + ½ + ⅓ + … + 1/n keep growing: "
 "H₈ = 761/280 ≈ 2.72. Grouping terms in blocks "
 "(⅓+¼) > ½, (⅕+…+⅛) > ½, … shows Hₙ exceeds any bound — the "
 "harmonic series diverges, however slowly.",
 "Rising partial sums of harmonic series to H8 equals 761 over 280 about 2.72.",
 body, "Harmonic series partial sums",
 f"Muse (H_n exact fractions {[str(h) for h in H]}; grouping blocks each >1/2)")

# --- Basel: partial sums -> pi^2/6 ---
S = [sum(Fraction(1, k * k) for k in range(1, n + 1)) for n in range(1, 11)]
lim = math.pi ** 2 / 6
X = lambda n: 45 + 29 * n; Y = lambda y: 180 - 92 * y
body = axes(X, Y, 0, 10.6, 0, 1.85)
body += f'<path d="M{X(0):.0f} {Y(lim):.1f} H{X(10.6):.0f}" stroke-dasharray="5 3" stroke-width="1"/>'
body += f'<polyline points="{pts(lambda n: float(S[int(n)-1]), range(1, 11), X, Y)}" stroke-width="2"/>'
for n, s in enumerate(S, 1):
    body += f'<circle cx="{X(n):.0f}" cy="{Y(float(s)):.1f}" r="3.5" fill="currentColor"/>'
body += txt(X(4.6), Y(lim)-10, "π²/6 ≈ 1.6449")
body += txt(X(6.2), Y(1.28), f"S₁₀ ≈ {float(S[-1]):.4f}")
add("basel-problem",
 "Figure 1. Partial sums of 1 + ¼ + 1/9 + 1/16 + … climb toward "
 "π²/6 ≈ 1.6449: after ten terms S₁₀ ≈ 1.5498. Euler's Basel "
 "result says the infinite sum is exactly π²/6 — π appearing in a "
 "sum with no circles in sight.",
 "Partial sums of reciprocal squares approaching dashed asymptote pi squared over 6.",
 body, "Basel problem partial sums",
 f"Muse (S_10={S[-1]}={float(S[-1]):.6f} exact fraction; pi^2/6={lim:.6f})")

reg = json.loads(FIG.read_text(encoding="utf-8"))
have = {f["theorem_legacy_id"] for f in reg}
new = [f for f in F if f["theorem_legacy_id"] not in have]
assert len(new) == len(F) == 11, f"tier2 already present: {have & {f['theorem_legacy_id'] for f in F}}"
reg.extend(F)
FIG.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
for f in F:
    print(f["theorem_legacy_id"], len(json.dumps(f, ensure_ascii=False)))
print("registry", len(reg), "figures.json bytes", FIG.stat().st_size)

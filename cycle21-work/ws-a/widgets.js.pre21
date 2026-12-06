/* MATHNET interactive proof mini-widgets (Cycle 20).
 * Pure maths only — every number these widgets can display is
 * computed exactly (BigInt rational arithmetic / integer sieve /
 * bit construction), so a widget can never show a wrong number.
 * Decimals are produced by exact long division and labelled
 * rounded in the UI. Node tests: cycle20-work/test_widgets.js.
 */
"use strict";

/* ---------- exact rational arithmetic (BigInt) ---------- */
function bgcd(a, b) {
  a = a < 0n ? -a : a; b = b < 0n ? -b : b;
  while (b !== 0n) { var t = a % b; a = b; b = t; }
  return a;
}
function frac(num, den) {
  num = BigInt(num); den = BigInt(den);
  if (den === 0n) throw new Error("zero denominator");
  if (den < 0n) { num = -num; den = -den; }
  var g = bgcd(num, den);
  return { n: num / g, d: den / g };
}
function fracAdd(a, b) { return frac(a.n * b.d + b.n * a.d, a.d * b.d); }
function fracMul(a, b) { return frac(a.n * b.n, a.d * b.d); }
function fracPow(a, k) {
  var r = frac(1n, 1n);
  for (var i = 0; i < k; i++) r = fracMul(r, a);
  return r;
}
function fracStr(a) {
  return a.d === 1n ? String(a.n) : String(a.n) + "/" + String(a.d);
}
/* Exact decimal expansion to `places` digits after the point,
 * rounded half-up at the last shown digit (long division on the
 * exact fraction — never a float). */
function fracDecimal(a, places) {
  var neg = a.n < 0n;
  var n = neg ? -a.n : a.n, d = a.d;
  var intPart = n / d, rem = n % d;
  var digits = [];
  for (var i = 0; i < places; i++) {
    rem *= 10n;
    digits.push(Number(rem / d));
    rem = rem % d;
  }
  /* rounding: look at the next digit */
  var next = Number((rem * 10n) / d);
  if (next >= 5) {
    var j = places - 1;
    while (j >= 0 && digits[j] === 9) { digits[j] = 0; j--; }
    if (j < 0) intPart += 1n; else digits[j] += 1;
  }
  return (neg ? "-" : "") + String(intPart) + "." +
    digits.join("");
}

/* ---------- geometric series widget ---------- */
/* S_n = sum_{i=0}^{n-1} r^i, exactly; limit 1/(1-r) for |r|<1. */
function geomPartial(rNum, rDen, n) {
  var r = frac(rNum, rDen), s = frac(0n, 1n);
  for (var i = 0; i < n; i++) s = fracAdd(s, fracPow(r, i));
  return s;
}
function geomClosedForm(rNum, rDen, n) {
  /* (1 - r^n)/(1 - r), exactly — the theorem's formula. */
  var r = frac(rNum, rDen);
  var rn = fracPow(r, n);
  var oneMinusRn = fracAdd(frac(1n, 1n), frac(-rn.n, rn.d));
  var oneMinusR = fracAdd(frac(1n, 1n), frac(-r.n, r.d));
  return frac(oneMinusRn.n * oneMinusR.d,
              oneMinusRn.d * oneMinusR.n);
}
function geomLimit(rNum, rDen) {
  var r = frac(rNum, rDen);
  var d = fracAdd(frac(1n, 1n), frac(-r.n, r.d));
  return frac(d.d, d.n);
}

/* ---------- Cantor diagonal widget ---------- */
/* rows: array of equal-length "0"/"1" strings. The anti-diagonal
 * flips bit i of row i, so it differs from every row. */
function antiDiagonal(rows) {
  var out = "";
  for (var i = 0; i < rows.length; i++)
    out += rows[i][i] === "1" ? "0" : "1";
  return out;
}
function differsAt(row, anti, i) { return row[i] !== anti[i]; }

/* ---------- prime sieve widget ---------- */
function sieve(n) {
  var isPrime = new Array(n + 1).fill(true);
  if (n >= 0) isPrime[0] = false;
  if (n >= 1) isPrime[1] = false;
  for (var p = 2; p * p <= n; p++) {
    if (isPrime[p])
      for (var m = p * p; m <= n; m += p) isPrime[m] = false;
  }
  return isPrime;
}
function piCount(n) {
  return sieve(n).filter(Boolean).length;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    frac: frac, fracAdd: fracAdd, fracMul: fracMul,
    fracPow: fracPow, fracStr: fracStr, fracDecimal: fracDecimal,
    geomPartial: geomPartial, geomClosedForm: geomClosedForm,
    geomLimit: geomLimit, antiDiagonal: antiDiagonal,
    differsAt: differsAt, sieve: sieve, piCount: piCount
  };
}

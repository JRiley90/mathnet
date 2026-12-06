/* Node tests for model/widgets.js (Cycle 20). Every assertion is
 * an exact mathematical fact — the widgets must never display a
 * wrong number. Run: node cycle20-work/test_widgets.js */
"use strict";
const path = require("path");
const W = require(path.join(__dirname, "..", "model", "widgets.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function eqFrac(a, b) { return a.n === b.n && a.d === b.d; }

/* rational arithmetic */
check("frac reduces", W.fracStr(W.frac(6n, 8n)) === "3/4");
check("frac negative den", W.fracStr(W.frac(1n, -2n)) === "-1/2");
check("fracAdd", eqFrac(W.fracAdd(W.frac(1n, 3n), W.frac(1n, 6n)), W.frac(1n, 2n)));
check("fracPow", eqFrac(W.fracPow(W.frac(2n, 3n), 3), W.frac(8n, 27n)));

/* exact decimal by long division */
check("decimal 1/3", W.fracDecimal(W.frac(1n, 3n), 6) === "0.333333");
check("decimal 2/3 rounds", W.fracDecimal(W.frac(2n, 3n), 6) === "0.666667");
check("decimal 1/2 exact", W.fracDecimal(W.frac(1n, 2n), 4) === "0.5000");
check("decimal 22/7", W.fracDecimal(W.frac(22n, 7n), 5) === "3.14286");
check("decimal carry", W.fracDecimal(W.frac(999n, 1000n), 2) === "1.00");
check("decimal negative", W.fracDecimal(W.frac(-1n, 3n), 3) === "-0.333");

/* geometric series: partial sum == closed form, exactly, for
 * every slider-reachable (r, n) the UI offers */
const RS = [[1, 2], [1, 3], [2, 3], [-1, 2], [3, 4]];
let geomOK = true, geomDetail = "";
RS.forEach(([rn, rd]) => {
  for (let n = 1; n <= 20; n++) {
    const s = W.geomPartial(rn, rd, n);
    const c = W.geomClosedForm(rn, rd, n);
    if (!eqFrac(s, c)) { geomOK = false; geomDetail = `r=${rn}/${rd} n=${n}`; }
  }
});
check("geom partial == closed form (5 ratios x n=1..20)", geomOK, geomDetail);
check("geom S_5 r=1/2 = 31/16", W.fracStr(W.geomPartial(1, 2, 5)) === "31/16");
check("geom limit r=1/2 = 2", W.fracStr(W.geomLimit(1, 2)) === "2");
check("geom limit r=2/3 = 3", W.fracStr(W.geomLimit(2, 3)) === "3");
check("geom limit r=-1/2 = 2/3", W.fracStr(W.geomLimit(-1, 2)) === "2/3");
/* partial sums approach but never reach the limit for r=1/2 */
const s20 = W.geomPartial(1, 2, 20);
check("S_20 < 2 exactly", s20.n < 2n * s20.d && W.fracStr(s20) === "1048575/524288");

/* Cantor diagonal: anti-diagonal differs from every row at its
 * own index, for arbitrary rows (exhaustive small case + flips) */
function allBinary(len) {
  const out = [];
  for (let m = 0; m < (1 << len); m++)
    out.push(m.toString(2).padStart(len, "0"));
  return out;
}
let cantorOK = true;
const rows3 = allBinary(3);
for (let a = 0; a < 8 && cantorOK; a++)
  for (let b = 0; b < 8 && cantorOK; b++)
    for (let c = 0; c < 8 && cantorOK; c++) {
      const rows = [rows3[a], rows3[b], rows3[c]];
      const anti = W.antiDiagonal(rows);
      for (let i = 0; i < 3; i++)
        if (!W.differsAt(rows[i], anti, i)) cantorOK = false;
      if (rows.includes(anti)) cantorOK = false;
    }
check("cantor anti-diagonal differs (exhaustive 3x3)", cantorOK);
check("cantor example", W.antiDiagonal(["010", "111", "001"]) === "100");

/* sieve: pi values are known constants */
check("pi(10)=4", W.piCount(10) === 4);
check("pi(100)=25", W.piCount(100) === 25);
check("pi(200)=46", W.piCount(200) === 46);
const s30 = W.sieve(30);
check("sieve marks 29 prime, 27 not", s30[29] === true && s30[27] === false);
check("sieve 0,1 not prime", s30[0] === false && s30[1] === false);

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);

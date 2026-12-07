#!/usr/bin/env python3
"""EMO Verification Agent B — dynamic verification: 17-case positional invariant P
+ semantic invariants, checked at EVERY step, driven by the filed CSV table.

Fresh implementation (7 Dec 2026): own CSV parser, own encode (S1 s2), own
brute-force QBF evaluator, own P-checker transcribed from S1 s7 cases 1-17.

Batteries:
  B1 exhaustive 9,402 (n=1,2 m<=3; n=3 m<=2) — the Gemini positional battery.
  B2 package 13,402 (B1 + sampled seed 2026: (3,3,1500)(4,2,1500)(4,4,600)(5,5,300)(6,4,100)).
  B3 extended: random n in 1..8, m in 1..8 (seed 777, 3000) + targeted large instances.
Checks per step: definedness, head bounds, static layout (kind/f/q/c/k vs initial),
mark counts <=1 per kind (incremental + full recount at leaf boundaries),
per-case head ranges and mark placements (cases 1-15), lockstep, phase marks,
semantic invariants (s = partial row OR, v = running row AND, leaf value,
BTAT store/combine, (x,a) frozen during leaf, leaves in binary-counter order,
exactly 2^n leaves), boundary margins, halting + decision vs brute,
step counts vs explicit bound, exercised-transition census.
"""
import csv, itertools, random, re, sys
from collections import Counter

CSV_PATH = "/home/hatch/workspace/drive-cleanup/completion-programme-2026-11-25/emo/close-out/tqbf_machine_table_s1.csv"

def parse_state(s):
    m = re.fullmatch(r"([A-Z0-9]+)(?:\(([^)]*)\))?", s)
    return (m.group(1), tuple(int(x) for x in m.group(2).split(",")) if m.group(2) else ())
def parse_sym(s):
    m = re.fullmatch(r"V\[([EA])(f?)x([01])a([01])(\*?)\]", s)
    if m: return ("V", m.group(1), 1 if m.group(2) else 0, int(m.group(3)), int(m.group(4)), 1 if m.group(5) else 0)
    m = re.fullmatch(r"C\[([0PN])(\*?)\]", s)
    if m: return ("C", m.group(1), 1 if m.group(2) else 0)
    m = re.fullmatch(r"S\[([#|$])(\*?)\]", s)
    if m: return ("S", m.group(1), 1 if m.group(2) else 0)
    raise ValueError(s)
def mbit(sym): return sym[5] if sym[0] == "V" else sym[2]

T = {}
for r in csv.DictReader(open(CSV_PATH)):
    T[(parse_state(r["state"]), parse_sym(r["read"]))] = (parse_state(r["next_state"]), parse_sym(r["write"]), int(r["move"]))
assert len(T) == 1324

def encode(prefix, clauses):
    tape = [("V", q, 1 if i == 0 else 0, 0, 0, 0) for i, q in enumerate(prefix)]
    tape.append(("S", "#", 0))
    for j, cl in enumerate(clauses):
        tape += [("C", c, 0) for c in cl]
        tape.append(("S", "|" if j < len(clauses) - 1 else "$", 0))
    return tape

def brute(prefix, clauses):
    n = len(prefix)
    def sat(x): return all(any((c == "P" and x[i]) or (c == "N" and not x[i]) for i, c in enumerate(cl)) for cl in clauses)
    def rec(i, x):
        if i == n: return sat(x)
        r0, r1 = rec(i + 1, x + [False]), rec(i + 1, x + [True])
        return (r0 or r1) if prefix[i] == "E" else (r0 and r1)
    return rec(0, [])

def rowval(clauses, r, x):  # r 1-indexed
    return 1 if any((c == "P" and x[i]) or (c == "N" and not x[i]) for i, c in enumerate(clauses[r - 1])) else 0
def partial_or(clauses, r, k, x):  # OR over cols < k
    return 1 if any((clauses[r - 1][i] == "P" and x[i]) or (clauses[r - 1][i] == "N" and not x[i]) for i in range(k)) else 0

FAIL = []
def fail(tag, prefix, clauses, detail):
    FAIL.append((tag, prefix, clauses, detail))
    if len(FAIL) <= 10: print("FAIL", tag, prefix, clauses, detail, flush=True)

def run_checked(prefix, clauses, stats):
    n, m = len(prefix), len(clauses)
    tape = encode(prefix, clauses)
    L = len(tape)
    if L != (m + 1) * (n + 1): fail("layout-L", prefix, clauses, f"L={L}"); return None
    init_static = [(c[0], c[1], c[2]) if c[0] == "V" else (c[0], c[1]) for c in tape]  # kind + q/c/k (+f for V)
    # b0: zero marks, f unique at 0, kinds by region
    for i, c in enumerate(tape):
        if mbit(c) == 1: fail("b0-mark", prefix, clauses, i); return None
        if i < n and c[0] != "V": fail("b0-kind", prefix, clauses, i); return None
        if i == n and c != ("S", "#", 0): fail("b0-hash", prefix, clauses, i); return None
        if i > n:
            k = (i - (n + 1)) % (n + 1)
            if (k < n and c[0] != "C") or (k == n and c[0] != "S"): fail("b0-kind", prefix, clauses, i); return None
        if c[0] == "V" and c[2] == 1 and i != 0: fail("b0-f", prefix, clauses, i); return None
    s_of_r = lambda r: r * (n + 1) - 1
    smark = vmark = cmark = None
    st = ("START", ()); h = 0; steps = 0
    leaf_x = None; leaf_xa = None; leaves = []
    min_m1 = None; min_margin = None
    maxsteps = 50 * (2 ** n) * (m * m * n * n + L + 10) + 10000
    def full_recount():
        cnt = Counter()
        pos = {}
        for i, c in enumerate(tape):
            if mbit(c) == 1: cnt[c[0]] += 1; pos[c[0]] = i
        return cnt, pos
    while st[0] not in ("ACC", "REJ"):
        base, p = st
        sym = tape[h]
        # global
        if not (0 <= h < L): fail("P-bound", prefix, clauses, f"h={h} L={L} st={st}"); return None
        if (st, sym) not in T: fail("P-defined", prefix, clauses, f"undefined {st} on {sym} h={h}"); return None
        stats["used"].add((st, sym))
        # static layout at head cell (kind/q/c/k/f never change; full check at leaf boundaries)
        # mark trackers vs phase table
        present = frozenset((["S"] if smark is not None else []) + (["V"] if vmark is not None else []) + (["C"] if cmark is not None else []))
        PHASE = {"START": frozenset(), "BTLEFT": frozenset(), "BTAT": frozenset(), "RESET": frozenset(), "RETURN": frozenset(),
                 "ROWMARK": frozenset(), "FINDSEP": frozenset("S"), "ROWS": frozenset("S"), "FINDV0": frozenset("C"),
                 "READX": frozenset("VC"), "GOC": frozenset("VC"), "FINDVM": frozenset("VC"), "NEXTC": frozenset("V"),
                 "MARKNEXTV": frozenset("C"), "FINDVMEND": frozenset("VS")}
        if present != PHASE[base]:
            fail("P-phase", prefix, clauses, f"{base} marks={sorted(present)} want={sorted(PHASE[base])} step={steps}"); return None
        xvec = [tape[i][3] for i in range(n)]
        # per-case checks (S1 s7 cases 1-15)
        if base == "START":
            if leaf_x is None:
                leaf_x = list(xvec); leaf_xa = [(tape[i][3], tape[i][4]) for i in range(n)]
            if not (0 <= h <= n): fail("case1-range", prefix, clauses, h); return None
            if h < n and sym[0] != "V": fail("case1-sym", prefix, clauses, (h, sym)); return None
            if h == n and sym != ("S", "#", 0): fail("case1-hash", prefix, clauses, sym); return None
        elif base == "FINDSEP":
            r = (smark + 1) // (n + 1)
            if smark != s_of_r(r) or not (1 <= r <= m + 1): fail("case2-smark", prefix, clauses, smark); return None
            if not (0 <= h <= smark): fail("case2-range", prefix, clauses, (h, smark)); return None
            stats["findsep_min_h"] = min(stats["findsep_min_h"], h) if stats["findsep_min_h"] is not None else h
            if stats["findsep_min_h"] < n: stats["findsep_below_n"] += 1
        elif base == "ROWS":
            if h != smark or not (sym[0] == "S" and sym[2] == 1): fail("case3", prefix, clauses, (h, smark, sym)); return None
            r = (smark + 1) // (n + 1)
            want_v = 1
            for j in range(1, r): want_v &= rowval(clauses, j, leaf_x)
            if p[0] != want_v: fail("sem-v-rows", prefix, clauses, f"r={r} v={p[0]} want={want_v}"); return None
        elif base == "ROWMARK":
            if h % (n + 1) != 0 or not (n + 1 <= h <= m * (n + 1)): fail("case4-pos", prefix, clauses, h); return None
            if not (sym[0] == "C" and sym[2] == 0): fail("case4-sym", prefix, clauses, sym); return None
        elif base == "FINDV0":
            r = cmark // (n + 1)
            if cmark != r * (n + 1): fail("case5-cmark", prefix, clauses, cmark); return None
            if not (0 <= h <= r * (n + 1) - 1): fail("case5-range", prefix, clauses, (h, r)); return None
        elif base == "READX":
            i = vmark; r = cmark // (n + 1)
            if h != i or not (0 <= i <= n - 1): fail("case6-pos", prefix, clauses, (h, i)); return None
            if cmark != r * (n + 1) + i: fail("case6-lockstep", prefix, clauses, (cmark, r, i)); return None
            if p[1] != partial_or(clauses, r, i, leaf_x): fail("sem-s-readx", prefix, clauses, f"r={r} i={i} s={p[1]}"); return None
            if xvec != leaf_x: fail("sem-x-frozen", prefix, clauses, "x changed in leaf"); return None
        elif base == "GOC":
            i = vmark; r = cmark // (n + 1)
            if cmark != r * (n + 1) + i: fail("case7-lockstep", prefix, clauses, (cmark, r, i)); return None
            if not (i + 1 <= h <= r * (n + 1) + i): fail("case7-range", prefix, clauses, (h, i, r)); return None
            if p[2] != leaf_x[i]: fail("case7-xparam", prefix, clauses, (p, i)); return None
            if p[1] != partial_or(clauses, r, i, leaf_x): fail("sem-s-goc", prefix, clauses, (r, i, p)); return None
        elif base == "NEXTC":
            i = vmark; r = (h) // (n + 1) if h % (n + 1) != n else (h - n) // (n + 1)
            # derive r,i from h: h = r(n+1)+i+1
            r = (h - 1) // (n + 1); i2 = h - 1 - r * (n + 1)
            if i2 != i: fail("case8-pos", prefix, clauses, (h, i, i2)); return None
            if p[1] != partial_or(clauses, r, i + 1, leaf_x): fail("sem-s-nextc", prefix, clauses, (r, i, p)); return None
            if i < n - 1 and sym[0] != "C": fail("case8-symC", prefix, clauses, sym); return None
            if i == n - 1 and not (sym[0] == "S" and h == s_of_r(r + 1)): fail("case8-symS", prefix, clauses, (sym, h)); return None
        elif base == "FINDVM":
            i = vmark; r = cmark // (n + 1)
            if cmark != r * (n + 1) + i + 1: fail("case9-lockstep+1", prefix, clauses, (cmark, r, i)); return None
            if not (i <= h <= r * (n + 1) + i): fail("case9-range", prefix, clauses, (h, i, r)); return None
            if not (i < n - 1): fail("case9-i", prefix, clauses, i); return None
        elif base == "MARKNEXTV":
            r = cmark // (n + 1)
            if cmark != r * (n + 1) + h: fail("case10-lockstep", prefix, clauses, (cmark, r, h)); return None
            if not (1 <= h <= n - 1): fail("case10-range", prefix, clauses, h); return None
            if not (sym[0] == "V" and sym[5] == 0): fail("case10-sym", prefix, clauses, sym); return None
        elif base == "FINDVMEND":
            r = (smark + 1) // (n + 1) - 1
            if vmark != n - 1: fail("case11-vmark", prefix, clauses, vmark); return None
            if smark != s_of_r(r + 1): fail("case11-smark", prefix, clauses, smark); return None
            if not (n - 1 <= h <= r * (n + 1) + n - 1): fail("case11-range", prefix, clauses, (h, r)); return None
            want_v = 1
            for j in range(1, r + 1): want_v &= rowval(clauses, j, leaf_x)
            if p[0] != want_v: fail("sem-v-findvmend", prefix, clauses, f"r={r} v={p[0]} want={want_v}"); return None
        elif base == "BTLEFT":
            if not (n - 1 <= h <= L - 2): fail("case12-range", prefix, clauses, h); return None
            if leaf_x is not None:
                # leaf just finished: check (x,a) frozen, record leaf
                if [(tape[i][3], tape[i][4]) for i in range(n)] != leaf_xa:
                    fail("sem-xa-frozen", prefix, clauses, "x/a changed during leaf"); return None
                want_leaf = 1
                for j in range(1, m + 1): want_leaf &= rowval(clauses, j, leaf_x)
                if p[0] != want_leaf: fail("sem-leafval", prefix, clauses, f"v={p[0]} want={want_leaf} x={leaf_x}"); return None
                leaves.append(tuple(leaf_x)); leaf_x = None; leaf_xa = None
                cnt, pos = full_recount()
                if any(cnt[k] > 1 for k in cnt): fail("marks-count", prefix, clauses, dict(cnt)); return None
                # static layout full check
                now_static = [(c[0], c[1], c[2]) if c[0] == "V" else (c[0], c[1]) for c in tape]
                if now_static != init_static: fail("static-layout", prefix, clauses, "kind/q/c/k/f changed"); return None
        elif base == "BTAT":
            if not (0 <= h <= n - 1) or sym[0] != "V": fail("case13", prefix, clauses, (h, sym)); return None
        elif base == "RESET":
            if not (1 <= h <= n): fail("case14-range", prefix, clauses, h); return None
            if not (sym[0] == "V" or sym == ("S", "#", 0)): fail("case14-sym", prefix, clauses, sym); return None
        elif base == "RETURN":
            if not (0 <= h <= n - 1) or sym[0] != "V": fail("case15", prefix, clauses, (h, sym)); return None
        # step
        nst, wsym, mv = T[(st, sym)]
        if base == "BTAT" and sym[0] == "V":
            q, f, xx, a, mm = sym[1], sym[2], sym[3], sym[4], sym[5]
            if xx == 0:
                if not (nst[0] == "RESET" and wsym == ("V", q, f, 1, p[0], 0) and mv == 1):
                    fail("sem-btat-store", prefix, clauses, (sym, p, nst, wsym, mv)); return None
            else:
                v2 = (a or p[0]) if q == "E" else (a and p[0])
                if f == 1:
                    if not ((nst[0] == "ACC") == bool(v2) and mv == 0): fail("sem-btat-halt", prefix, clauses, (sym, p, nst)); return None
                else:
                    if not (nst == ("BTAT", (v2,)) and mv == -1): fail("sem-btat-combine", prefix, clauses, (sym, p, nst, mv)); return None
        if mv == -1:
            min_m1 = h if min_m1 is None else min(min_m1, h)
            if h < 1: fail("boundary--1", prefix, clauses, (st, h)); return None
        if mv == 1:
            min_margin = (L - 1 - h) if min_margin is None else min(min_margin, L - 1 - h)
            if h > L - 2: fail("boundary-+1", prefix, clauses, (st, h, L)); return None
        # mark tracker update with <=1 enforcement
        if mbit(sym) == 0 and mbit(wsym) == 1:
            cur = {"S": smark, "V": vmark, "C": cmark}[sym[0]]
            if cur is not None: fail("marks-second-set", prefix, clauses, (st, sym, cur, h)); return None
            if sym[0] == "S": smark = h
            elif sym[0] == "V": vmark = h
            else: cmark = h
        elif mbit(sym) == 1 and mbit(wsym) == 0:
            cur = {"S": smark, "V": vmark, "C": cmark}[sym[0]]
            if cur != h: fail("marks-clear-not-at-head", prefix, clauses, (st, sym, cur, h)); return None
            if sym[0] == "S": smark = None
            elif sym[0] == "V": vmark = None
            else: cmark = None
        tape[h] = wsym; st = nst; h += mv; steps += 1
        if steps > maxsteps: fail("timeout", prefix, clauses, steps); return None
    # halted
    out = "T" if st[0] == "ACC" else "F"
    want = brute(prefix, clauses)
    if (out == "T") != want: fail("decision", prefix, clauses, f"{out} vs brute {want}"); return None
    if len(leaves) != 2 ** n: fail("leaf-count", prefix, clauses, f"{len(leaves)} != {2**n}"); return None
    expect = [tuple((k >> (n - 1 - i)) & 1 for i in range(n)) for k in range(2 ** n)]
    if leaves != expect: fail("leaf-order", prefix, clauses, f"{leaves[:4]}..."); return None
    cnt, pos = full_recount()
    if any(cnt[k] > 0 for k in cnt): fail("marks-at-halt", prefix, clauses, dict(cnt)); return None
    stats["steps"] += steps; stats["instances"] += 1; stats["trues"] += want
    stats["min_m1"] = min_m1 if stats["min_m1"] is None else min(stats["min_m1"], min_m1)
    stats["min_margin"] = min_margin if stats["min_margin"] is None else min(stats["min_margin"], min_margin)
    ratio = steps / ((2 ** n) * m * m * n * n)
    stats["max_ratio"] = max(stats["max_ratio"], ratio)
    return out

def new_stats(): return {"used": set(), "steps": 0, "instances": 0, "trues": 0, "min_m1": None, "min_margin": None, "max_ratio": 0.0, "findsep_min_h": None, "findsep_below_n": 0}

def report(name, stats, expect_instances=None):
    print(f"[{name}] instances={stats['instances']}" + (f" (expect {expect_instances})" if expect_instances else "") +
          f" failures={len(FAIL)} steps={stats['steps']} trues={stats['trues']} falses={stats['instances']-stats['trues']} "
          f"exercised={len(stats['used'])}/1324 min(-1 pos)={stats['min_m1']} min(+1 margin)={stats['min_margin']} "
          f"max steps/(2^n m^2 n^2)={stats['max_ratio']:.3f} findsep_min_h={stats['findsep_min_h']}", flush=True)

rows_n = lambda n: list(itertools.product("0PN", repeat=n))

# B1 exhaustive 9,402
stats = new_stats(); FAIL.clear()
for n, mmax in ((1, 3), (2, 3), (3, 2)):
    for prefix in itertools.product("EA", repeat=n):
        for m in range(1, mmax + 1):
            for cls in itertools.product(rows_n(n), repeat=m):
                run_checked(list(prefix), [list(c) for c in cls], stats)
    print(f"  B1 exhaustive n={n} done: instances={stats['instances']} failures={len(FAIL)}", flush=True)
report("B1 exhaustive 9402", stats, 9402)
b1_used = set(stats["used"]); b1_steps = stats["steps"]

# B2 package 13,402 (continue same stats with sampled seed 2026)
rng = random.Random(2026)
for n, m, cnt in ((3, 3, 1500), (4, 2, 1500), (4, 4, 600), (5, 5, 300), (6, 4, 100)):
    for _ in range(cnt):
        prefix = [rng.choice("EA") for _ in range(n)]
        cls = [[rng.choice("0PN") for _ in range(n)] for _ in range(m)]
        run_checked(prefix, cls, stats)
    print(f"  B2 sampled n={n},m={m} done: instances={stats['instances']} failures={len(FAIL)}", flush=True)
report("B2 package 13402", stats, 13402)

# B3 extended
stats3 = new_stats(); FAIL.clear()
rng = random.Random(777)
for _ in range(1200):
    n = rng.randint(1, 7); m = rng.randint(1, 8)
    prefix = [rng.choice("EA") for _ in range(n)]
    cls = [[rng.choice("0PN") for _ in range(n)] for _ in range(m)]
    run_checked(prefix, cls, stats3)
print(f"  B3 random done: instances={stats3['instances']} failures={len(FAIL)}", flush=True)
targeted = []
for (n, m) in ((1, 20), (13, 1), (10, 3), (12, 2), (8, 8), (6, 12), (11, 4)):
    for trial in range(3):
        rng2 = random.Random(1000 + 100 * n + 10 * m + trial)
        prefix = [rng2.choice("EA") for _ in range(n)]
        cls = [[rng2.choice("0PN") for _ in range(n)] for _ in range(m)]
        targeted.append((prefix, cls))
# adversarial: all-A / all-E, empty clauses, single-literal clauses
for n in (4, 7):
    targeted.append((["A"] * n, [["0"] * n]))
    targeted.append((["E"] * n, [["0"] * n, ["P"] + ["0"] * (n - 1)]))
    targeted.append((["A"] * n, [["P"] * n, ["N"] * n]))
    targeted.append((["E", "A"] * (n // 2) + (["E"] if n % 2 else []), [["P" if i == j else "0" for i in range(n)] for j in range(n)]))
for prefix, cls in targeted: run_checked(prefix, cls, stats3)
report("B3 extended", stats3)
print(f"B1 exercised={len(b1_used)} B2 exercised={len(stats['used'])} B3 exercised={len(stats3['used'])} union={len(stats['used'] | stats3['used'])}")
print("SIM DONE. total failures B3:", len(FAIL))
sys.exit(1 if FAIL else 0)
